# Statistical reliability and same-sample sensitivity audit

28 November 2026. New, AI-assisted portfolio extension of the Team 02 analysis; not a claim that these checks were part of the original team report or oral presentation. It supplements the original notebook rather than replacing its historical outputs.

## What changed

The broad observational findings survive these checks, but the old equal-variance tests are no longer the only evidence. Runtime comparisons change substantially after budget adjustment on identical rows. Adding year categories leaves the 120–150-minute comparison close to the original adjusted estimate. These checks do not validate causality or guarantee a grade.

## 1. Assumptions and one-way comparisons

Median-centred Levene tests detect unequal spread: runtime p=4.37e-06; genre p=9.28e-07. Consequently, report Welch's unequal-variance ANOVA alongside the original classical ANOVA:

- Runtime: Welch F(3, 810.06)=130.179, p=7.98e-69.
- Genre: Welch F(7, 1675.13)=122.122, p=4.27e-145.

Both support an omnibus difference in mean log10 revenue. Neither identifies which pairs differ or establishes practical importance. The old Tukey HSD table in the notebook assumes equal variance and should not be treated as robust pairwise confirmation. No new claim relies on that table. Classical eta-squared values remain descriptive variance shares, not causal effects.

## 2. Interaction without inventing empty cells

There are 30 observed combinations out of 32: no >150-minute Animation or Horror films. The original 32-column interaction design has rank 30; individual coefficients for missing combinations cannot all be uniquely interpreted.

The extension fits a full-rank model with one mean per observed cell. For the 30 cell means, the additive runtime-plus-genre space has rank 11. A null-space basis supplies 19 independent, estimable restrictions testing departures from that additive space. The classical Wald version reproduces the old nested F=3.339, validating that it tests the same observed-cell hypothesis. The HC3 robust Wald F(19, 7339)=3.144, p=4.54e-06.

This supports some non-additivity among observed combinations. It does not establish every genre-specific pattern or predict empty cells. The smallest observed cell has only 6 films; maximum cell-model leverage is 0.167. HC3 helps with unequal variance but does not eliminate sparse-cell uncertainty. This interaction check has no budget adjustment and remains exploratory.

## 3. Separate sample restriction from budget adjustment

Every model controls for genre. A uses all 7,369 analysis films. B uses only the 5,352 films with positive budgets, without adding budget to the formula. C adds log10(budget) to B. D adds categorical release year to C. B/C/D use exactly the same film rows; this was checked by row identity, not just counts.

| Model | Films | 120–150 vs ≤90 ratio | 95% HC3 interval | R² |
|---|---:|---:|---|---:|
| A_all_genre | 7,369 | 8.001 | 6.653–9.622 | 0.174 |
| B_same_genre | 5,352 | 6.275 | 5.197–7.577 | 0.179 |
| C_same_budget | 5,352 | 1.664 | 1.417–1.955 | 0.452 |
| D_same_budget_year | 5,352 | 1.638 | 1.394–1.924 | 0.481 |


![Same-sample sensitivity comparisons](sensitivity_comparison.png)

For 120–150 vs ≤90 minutes, A→B changes the estimate from 8.001 to 6.275 because the analysed sample changes. B→C changes it from 6.275 to 1.664 when budget is added on the same sample. C→D gives 1.638 after year categories are added. This pattern is consistent with budget accounting for much of the modelled association; it is not proof of mediation or a causal decomposition. Budget itself may be jointly determined with other film characteristics.

These ratios are 10 raised to log10 model coefficients, with transformed pointwise 95% HC3 t intervals. They compare fitted log-revenue levels; they are not arithmetic-mean dollar ratios. The full CSV and figure include all three runtime contrasts. Intervals are not adjusted for multiple comparisons. This is a post-hoc sensitivity exercise, not a pre-registered confirmatory test. Year categories absorb common release-year differences; they do not convert nominal revenues to inflation-adjusted dollars. R² changes between B/C/D are within-sample fit comparisons, not out-of-sample predictive performance.

## 4. Residual checks and remaining uncertainty

All four models show small Breusch–Pagan p-values; the budget model p=1.08e-60. Jarque–Bera p-values numerically underflow to zero in all models; this means extremely small computed probabilities, not literal zero probability. Residual normality is not supported. HC3 inference is an asymptotic approximation, not a repair of the outcome distribution or functional form. Diagnostic tables report leverage and Cook's distance; no films are deleted to obtain a desired result. The year-category model has maximum leverage 0.128, so temporal adjustment is a sensitivity check rather than a new definitive model.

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

Executed with Python 3.12.14 and the existing pinned environment on Windows. AI-agent execution is not represented as human independent reproduction. Validation: Welch results agree with a separate statsmodels implementation; the full-rank cell test reproduces the original classical nested F; robust restrictions have covariance rank 19; B/C/D row identities and full-rank designs are verified. The original budget estimate remains 0.221210 log10 units (ratio 1.664218).

Method references: [SciPy Welch ANOVA](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.f_oneway.html), [statsmodels robust covariance](https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.RegressionResults.get_robustcov_results.html), [statsmodels Wald tests](https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.RegressionResults.wald_test.html).
