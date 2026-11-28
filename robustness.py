"""Supplementary assumption audit and same-sample sensitivity analysis.

Run with the pinned requirements: python robustness.py
All outputs are written beside this script. No original results are overwritten.
"""
from pathlib import Path
import hashlib
import json
import platform
import numpy as np
import pandas as pd
from scipy import stats, linalg
import statsmodels.api as sm
import statsmodels.formula.api as smf
from statsmodels.stats.diagnostic import het_breuschpagan
from statsmodels.stats.oneway import anova_oneway
from patsy import dmatrix
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parent
EXPECTED = 'addcc5390a8ebca83ff24f8b8de9341ca21ed8572931fd0a055b7c212d21e142'
assert hashlib.sha256((BASE/'movies.csv').read_bytes()).hexdigest() == EXPECTED
raw = pd.read_csv(BASE/'movies.csv')
for col in ['runtime', 'gross', 'budget']:
    raw[col] = pd.to_numeric(raw[col], errors='coerce')
d = raw.dropna(subset=['runtime','genre','gross']).copy()
d = d.loc[(d.runtime > 0) & (d.gross > 0)].copy()
labels = ['<=90','90-120','120-150','>150']
d['runtime_bin'] = pd.cut(d.runtime,[0,90,120,150,np.inf],labels=labels)
d['primary_genre'] = d.genre.astype(str)
valid = d.primary_genre.value_counts().loc[lambda s:s >= 50].index
d = d.loc[d.primary_genre.isin(valid)].copy()
d['log_gross'] = np.log10(d.gross)
b = d.loc[d.budget.notna() & (d.budget > 0)].copy()
b['log_budget'] = np.log10(b.budget)
assert (len(d),len(b)) == (7369,5352)

tests = []
for factor in ['runtime_bin','primary_genre']:
    groups = [g.log_gross.to_numpy() for _,g in d.groupby(factor,observed=True)]
    classical = stats.f_oneway(*groups)
    welch = stats.f_oneway(*groups,equal_var=False)
    independent = anova_oneway(groups,use_var='unequal',welch_correction=True)
    np.testing.assert_allclose([welch.statistic,welch.pvalue],
                               [independent.statistic,independent.pvalue],rtol=1e-9,atol=1e-12)
    lev = stats.levene(*groups,center='median')
    tests.append(dict(factor=factor,n=len(d),groups=len(groups),
                      classical_F=float(classical.statistic),classical_p=float(classical.pvalue),
                      welch_F=float(welch.statistic),welch_p=float(welch.pvalue),
                      welch_df_num=float(independent.df_num),welch_df_denom=float(independent.df_denom),
                      median_levene_stat=float(lev.statistic),median_levene_p=float(lev.pvalue)))
pd.DataFrame(tests).to_csv(BASE/'assumption_tests.csv',index=False)

# Full-rank observed-cell means: do not estimate empty cells.
cells = d.groupby(['runtime_bin','primary_genre'],observed=True).size().rename('n').reset_index()
cells['cell'] = cells.runtime_bin.astype(str) + ' | ' + cells.primary_genre
d['cell'] = d.runtime_bin.astype(str) + ' | ' + d.primary_genre
cell_fit = smf.ols('log_gross ~ 0 + C(cell)',d).fit()
# Each row of A maps additive coefficients to one observed cell mean.
order = [name.split('[',1)[1][:-1] for name in cell_fit.model.exog_names]
ordered_cells = cells.set_index('cell').loc[order].reset_index()
A = np.asarray(dmatrix('1 + C(runtime_bin) + C(primary_genre)',ordered_cells))
R = linalg.null_space(A.T).T
assert cell_fit.model.rank == len(cells) == 30
assert np.linalg.matrix_rank(A) == 11 and R.shape == (19,30)
np.testing.assert_allclose(R @ A,0,atol=1e-12)
classical_wald = cell_fit.wald_test(R,use_f=True,scalar=True)
hc3 = cell_fit.get_robustcov_results(cov_type='HC3',use_t=True)
robust_wald = hc3.wald_test(R,use_f=True,scalar=True)
additive = smf.ols('log_gross ~ C(runtime_bin) + C(primary_genre)',d).fit()
nested_F,nested_p,nested_df = cell_fit.compare_f_test(additive)
np.testing.assert_allclose(classical_wald.statistic,nested_F,rtol=1e-9)
assert np.linalg.matrix_rank(R @ hc3.cov_params() @ R.T) == 19
design = dmatrix('C(runtime_bin) * C(primary_genre)',d)
interaction = dict(observed_cells=len(cells),possible_cells=32,
    original_columns=design.shape[1],original_rank=int(np.linalg.matrix_rank(design)),
    additive_rank=int(np.linalg.matrix_rank(A)),constraints=R.shape[0],
    smallest_observed_cell=int(cells.n.min()),cells_below_10=int((cells.n < 10).sum()),
    classical_F=float(nested_F),classical_p=float(nested_p),
    hc3_F=float(robust_wald.statistic),hc3_p=float(robust_wald.pvalue),
    df_num=float(robust_wald.df_num),df_denom=float(robust_wald.df_denom),
    max_leverage=float(cell_fit.get_influence().hat_matrix_diag.max()))
cells.to_csv(BASE/'observed_cells.csv',index=False)

formula = 'log_gross ~ C(runtime_bin) + C(primary_genre)'
specs = [('A_all_genre',d,formula),('B_same_genre',b,formula),
         ('C_same_budget',b,formula+' + log_budget'),
         ('D_same_budget_year',b,formula+' + log_budget + C(year)')]
rows, diagnostics, fits = [], [], {}
for name,frame,formula_i in specs:
    fit = smf.ols(formula_i,frame).fit()
    assert fit.model.rank == fit.model.exog.shape[1]
    result = fit.get_robustcov_results(cov_type='HC3',use_t=True)
    ci = result.conf_int()
    fits[name] = fit
    for j,term in enumerate(fit.model.exog_names):
        if 'runtime_bin' in term:
            rows.append(dict(model=name,n=int(fit.nobs),term=term,coefficient=float(result.params[j]),
                HC3_SE=float(result.bse[j]),p_HC3=float(result.pvalues[j]),
                ratio=float(10**result.params[j]),CI_low=float(10**ci[j,0]),CI_high=float(10**ci[j,1]),R2=float(fit.rsquared)))
    bp = het_breuschpagan(fit.resid,fit.model.exog)
    influence = fit.get_influence()
    diagnostics.append(dict(model=name,n=int(fit.nobs),rank=int(fit.model.rank),
        BP_LM_p=float(bp[1]),JB_p=float(stats.jarque_bera(fit.resid).pvalue),
        max_leverage=float(influence.hat_matrix_diag.max()),max_Cooks_D=float(influence.cooks_distance[0].max())))
for key in ['C_same_budget','D_same_budget_year']:
    assert fits[key].model.data.row_labels.equals(fits['B_same_genre'].model.data.row_labels)
comparison = pd.DataFrame(rows)
comparison.to_csv(BASE/'sensitivity_comparison.csv',index=False)
pd.DataFrame(diagnostics).to_csv(BASE/'model_diagnostics.csv',index=False)

fig,ax = plt.subplots(figsize=(10,5.5))
colors = ['#7a7a7a','#226b92','#a84b20','#18754b']
legend = ['A: All films, genre (n=7,369)','B: Same sample, genre (n=5,352)',
          'C: Same sample, genre + budget','D: Same sample, genre + budget + year categories']
for i,(name,_,_) in enumerate(specs):
    sub = comparison.loc[comparison.model == name]
    y = np.arange(3)+(i-1.5)*.14
    ax.errorbar(sub.ratio,y,xerr=[sub.ratio-sub.CI_low,sub.CI_high-sub.ratio],
                fmt='o',capsize=3,color=colors[i],label=legend[i])
ax.axvline(1,color='#555',ls='--',lw=1)
ax.set(yticks=np.arange(3),yticklabels=['90-120 vs <=90','120-150 vs <=90','>150 vs <=90'],
       xlabel='10^coefficient (95% HC3 interval; not arithmetic-mean dollar ratios)',
       title='Runtime comparisons: separate sample selection from budget adjustment')
ax.legend(fontsize=9,loc='best')
ax.grid(axis='x',alpha=.2)
fig.tight_layout()
fig.savefig(BASE/'sensitivity_comparison.png',dpi=180)
plt.close(fig)
summary = dict(date='2026-11-28',python=platform.python_version(),csv_sha256=EXPECTED,
               one_way=tests,interaction=interaction,models=diagnostics,
               validation='Welch cross-checked with statsmodels; full-rank cell Wald matches nested classical F; B/C/D row identities verified.')
(BASE/'robustness_summary.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
print(json.dumps(summary,indent=2))
print(comparison.to_string(index=False))
print('PASS: independent Welch implementation, estimable interaction constraints, same-row comparison, full-rank models.')

# Publish the report from computed values, so it can be regenerated with the code.
from html import escape
focus = comparison.loc[comparison.term == 'C(runtime_bin)[T.120-150]']
table = '| Model | Films | 120–150 vs ≤90 ratio | 95% HC3 interval | R² |\n|---|---:|---:|---|---:|\n'
for row in focus.itertuples():
    table += f'| {row.model} | {row.n:,} | {row.ratio:.3f} | {row.CI_low:.3f}–{row.CI_high:.3f} | {row.R2:.3f} |\n'
report = f'''# Statistical reliability and same-sample sensitivity audit

28 November 2026. New, AI-assisted portfolio extension of the Team 02 analysis; not a claim that these checks were part of the original team report or oral presentation. It supplements the original notebook rather than replacing its historical outputs.

## What changed

The broad observational findings survive these checks, but the old equal-variance tests are no longer the only evidence. Runtime comparisons change substantially after budget adjustment on identical rows. Adding year categories leaves the 120–150-minute comparison close to the original adjusted estimate. These checks do not validate causality or guarantee a grade.

## 1. Assumptions and one-way comparisons

Median-centred Levene tests detect unequal spread: runtime p={tests[0]['median_levene_p']:.3g}; genre p={tests[1]['median_levene_p']:.3g}. Consequently, report Welch's unequal-variance ANOVA alongside the original classical ANOVA:

- Runtime: Welch F({tests[0]['welch_df_num']:.0f}, {tests[0]['welch_df_denom']:.2f})={tests[0]['welch_F']:.3f}, p={tests[0]['welch_p']:.3g}.
- Genre: Welch F({tests[1]['welch_df_num']:.0f}, {tests[1]['welch_df_denom']:.2f})={tests[1]['welch_F']:.3f}, p={tests[1]['welch_p']:.3g}.

Both support an omnibus difference in mean log10 revenue. Neither identifies which pairs differ or establishes practical importance. The old Tukey HSD table in the notebook assumes equal variance and should not be treated as robust pairwise confirmation. No new claim relies on that table. Classical eta-squared values remain descriptive variance shares, not causal effects.

## 2. Interaction without inventing empty cells

There are {interaction['observed_cells']} observed combinations out of 32: no >150-minute Animation or Horror films. The original 32-column interaction design has rank {interaction['original_rank']}; individual coefficients for missing combinations cannot all be uniquely interpreted.

The extension fits a full-rank model with one mean per observed cell. For the 30 cell means, the additive runtime-plus-genre space has rank 11. A null-space basis supplies 19 independent, estimable restrictions testing departures from that additive space. The classical Wald version reproduces the old nested F={interaction['classical_F']:.3f}, validating that it tests the same observed-cell hypothesis. The HC3 robust Wald F({interaction['df_num']:.0f}, {interaction['df_denom']:.0f})={interaction['hc3_F']:.3f}, p={interaction['hc3_p']:.3g}.

This supports some non-additivity among observed combinations. It does not establish every genre-specific pattern or predict empty cells. The smallest observed cell has only {interaction['smallest_observed_cell']} films; maximum cell-model leverage is {interaction['max_leverage']:.3f}. HC3 helps with unequal variance but does not eliminate sparse-cell uncertainty. This interaction check has no budget adjustment and remains exploratory.

## 3. Separate sample restriction from budget adjustment

Every model controls for genre. A uses all 7,369 analysis films. B uses only the 5,352 films with positive budgets, without adding budget to the formula. C adds log10(budget) to B. D adds categorical release year to C. B/C/D use exactly the same film rows; this was checked by row identity, not just counts.

{table}

![Same-sample sensitivity comparisons](sensitivity_comparison.png)

For 120–150 vs ≤90 minutes, A→B changes the estimate from 8.001 to 6.275 because the analysed sample changes. B→C changes it from 6.275 to 1.664 when budget is added on the same sample. C→D gives 1.638 after year categories are added. This pattern is consistent with budget accounting for much of the modelled association; it is not proof of mediation or a causal decomposition. Budget itself may be jointly determined with other film characteristics.

These ratios are 10 raised to log10 model coefficients, with transformed pointwise 95% HC3 t intervals. They compare fitted log-revenue levels; they are not arithmetic-mean dollar ratios. The full CSV and figure include all three runtime contrasts. Intervals are not adjusted for multiple comparisons. This is a post-hoc sensitivity exercise, not a pre-registered confirmatory test. Year categories absorb common release-year differences; they do not convert nominal revenues to inflation-adjusted dollars. R² changes between B/C/D are within-sample fit comparisons, not out-of-sample predictive performance.

## 4. Residual checks and remaining uncertainty

All four models show small Breusch–Pagan p-values; the budget model p={diagnostics[2]['BP_LM_p']:.3g}. Jarque–Bera p-values numerically underflow to zero in all models; this means extremely small computed probabilities, not literal zero probability. Residual normality is not supported. HC3 inference is an asymptotic approximation, not a repair of the outcome distribution or functional form. Diagnostic tables report leverage and Cook's distance; no films are deleted to obtain a desired result. The year-category model has maximum leverage {diagnostics[3]['max_leverage']:.3f}, so temporal adjustment is a sensitivity check rather than a new definitive model.

Independent film observations, no material unmeasured confounding, and adequate specification remain assumptions that these tests cannot establish. Film series, common studios or years could induce dependence; no cluster-robust analysis is claimed. Missing-budget films are not recovered by fitting complete cases. Inflation adjustment, alternative forms and dependence-aware inference remain future work.

## Reproduce and inspect

After installing the existing pinned requirements, run `python robustness.py` in the repository. No additional package is required. The script uses only the included checksum-verified movies.csv and writes the files below. Run `analysis.py` and `verify_results.py` for the original results separately.

- [Source code](robustness.py)
- [One-way assumption and Welch tests](assumption_tests.csv)
- [Observed cell counts](observed_cells.csv)
- [All runtime contrasts and intervals](sensitivity_comparison.csv)
- [Model diagnostics](model_diagnostics.csv)
- [Machine-readable summary](robustness_summary.json)
- [Full-size comparison figure](sensitivity_comparison.png)

Executed with Python {platform.python_version()} and the existing pinned environment on Windows. AI-agent execution is not represented as human independent reproduction. Validation: Welch results agree with a separate statsmodels implementation; the full-rank cell test reproduces the original classical nested F; robust restrictions have covariance rank 19; B/C/D row identities and full-rank designs are verified. The original budget estimate remains 0.221210 log10 units (ratio 1.664218).

Method references: [SciPy Welch ANOVA](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.f_oneway.html), [statsmodels robust covariance](https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.RegressionResults.get_robustcov_results.html), [statsmodels Wald tests](https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.RegressionResults.wald_test.html).
'''
(BASE/'ROBUSTNESS.md').write_text(report,encoding='utf-8')
# Simple accessible HTML reader; Markdown stays available for GitHub readers.
blocks = []
for paragraph in report.split('\n\n'):
    paragraph = paragraph.strip()
    if paragraph.startswith('# '): blocks.append('<h1>'+escape(paragraph[2:])+'</h1>')
    elif paragraph.startswith('## '): blocks.append('<h2>'+escape(paragraph[3:])+'</h2>')
    elif paragraph.startswith('| Model'):
        blocks.append('<div class="scroll" tabindex="0" role="region" aria-label="Sensitivity table; swipe horizontally">'+focus[['model','n','ratio','CI_low','CI_high','R2']].round(4).to_html(index=False)+'</div>')
    elif paragraph.startswith('!['): blocks.append('<figure><img src="sensitivity_comparison.png" alt="Four model specifications compare three runtime groups with 95 percent HC3 intervals; budget adjustment substantially reduces the fitted ratios."><figcaption>Compare A to B for sample restriction, B to C for adding budget, and C to D for adding year. <a href="sensitivity_comparison.png">Full-size figure</a> · <a href="sensitivity_comparison.csv">Numerical results</a></figcaption></figure>')
    else:
        import re
        html = escape(paragraph)
        html = re.sub(r'\[([^\]]+)\]\(([^)]+)\)',r'<a href="\2">\1</a>',html)
        blocks.append('<p>'+html.replace('\n','<br>')+'</p>')
style = '*{box-sizing:border-box}body{margin:0;background:#f5f5ee;color:#172b36;font:17px/1.7 system-ui,sans-serif}main{max-width:1050px;margin:auto;padding:28px 20px}a{color:#075f58}p{overflow-wrap:anywhere}h1{font-size:clamp(28px,6vw,44px);line-height:1.2}h2{margin-top:36px}.scroll{max-width:100%;overflow-x:auto;border:1px solid #bbc9c0;padding:12px}table{border-collapse:collapse;min-width:690px;width:100%;font-size:14px}td,th{padding:9px;text-align:left;border-bottom:1px solid #ccd3cc}figure{margin:28px 0}img{width:100%;height:auto}figcaption{font-size:14px}'
(BASE/'robustness.html').write_text('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Statistical reliability audit | LIU ZHIYI</title><style>'+style+'</style><main><nav><a href="index.html">Portfolio home</a> · <a href="analysis.html">Original analysis reader</a> · <a href="https://github.com/victorylzy-star/CISC7204-Data-Science-Portfolio/blob/main/ROBUSTNESS.md">Report on GitHub</a></nav>'+''.join(blocks)+'</main></html>',encoding='utf-8')
