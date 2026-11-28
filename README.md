# LIU ZHIYI — Data Science Portfolio

[Live portfolio](https://victorylzy-star.github.io/CISC7204-Data-Science-Portfolio/) · [Mobile-friendly analysis reader](https://victorylzy-star.github.io/CISC7204-Data-Science-Portfolio/analysis.html) · [Executable notebook](analysis.ipynb) · [Assessment evidence](CHECKLIST.md)

## Project and individual contribution

**Movie runtime, genre and reported gross revenue, 1980–2020.** Research question: how do runtime and primary genre relate to the dataset's reported gross revenue, and do these associations remain after accounting for production budget?

This is a Team 02 collaborative project. My contributions were ANOVA, interaction analysis, budget-adjusted regression, and the final oral presentation. Dataset preparation, notebook development, visual outputs and team documents also reflect teammates' work. AI assistance supported preparation and verification; I remain responsible for reviewing the work.

## Current status

Analysis, website, formal Moodle registration and feedback-driven improvements are complete. The author supplied an iPhone 13 review in Safari and WeChat, then reported that the reviewer found no further problems after the mobile reader fix. A separate AI sub-agent reproduced the scripts and notebook. This is not described as human Python reproduction. The new reliability supplement now adds Welch tests, an estimable HC3 interaction test, same-sample budget comparisons and year-category sensitivity. Inflation adjustment and dependence-aware modelling remain future research improvements.

## File guide

| Files | Purpose |
|---|---|
| index.html, analysis.html | Portfolio and horizontally scrollable reading view |
| analysis.py, analysis.ipynb | Executable analysis and saved notebook outputs |
| movies.csv, DATA_SOURCE.md | Included data snapshot, checksum, provider licence and source limitations |
| requirements.txt | Pinned direct dependencies, tested with Python 3.12.14 |
| verify_results.py, plot_runtime_ratios.py | Validate fresh outputs; regenerate the ratio figure/table |
| Root PNG/CSV/summary.json | Verified displayed results; fresh analysis outputs go into analysis_outputs/ |
| PEER_REVIEW.md, VERIFICATION.md, AGENT_REPRODUCTION.md | Feedback, testing scope and independent agent evidence |
| CHECKLIST.md, REVIEW_TASKS.md | Rubric mapping and optional further reproduction tasks |

## Reproduce from the downloaded repository

1. Select **Code → Download ZIP**, extract it, and open a terminal in the folder containing analysis.py and requirements.txt. The exact movies.csv snapshot is included; no data login is needed.
2. Install Python 3.12 if needed, create an environment, and install dependencies.
3. Run analysis, validate the newly generated outputs, then regenerate the additional ratio plot.

Windows PowerShell or Command Prompt (no activation required):

```text
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe analysis.py
.venv\Scripts\python.exe verify_results.py
.venv\Scripts\python.exe plot_runtime_ratios.py
```

macOS/Linux equivalent (provided for convenience; execution was tested on Windows):

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python analysis.py
.venv/bin/python verify_results.py
.venv/bin/python plot_runtime_ratios.py
```

Expected: source rows **7,668**; main-analysis films **7,369**; budget regression **n=5,352** and **R²≈0.451856**; verification prints **PASS**. Four PNGs, summary.json and numerical tables appear under analysis_outputs/. The ratio script writes runtime_ratios.png and runtime_ratios.csv at the root, using fresh regression output when present. Root display snapshots are not silently substituted by the validator.

The script uses the local movies.csv. If removed, it attempts the provider's public archive endpoint, which has not been tested in these runs. Dependencies need network access unless locally cached. The source checksum is `addcc5390a8ebca83ff24f8b8de9341ca21ed8572931fd0a055b7c212d21e142`. See [data provenance](DATA_SOURCE.md). In VS Code, select the .venv Python interpreter as the notebook kernel and run all cells; a standalone Jupyter browser interface is not installed by requirements.txt. The saved notebook and reading page can be viewed without installing Python.

## Methods and answers

Numeric coercion; removal of missing/non-positive runtime or gross; primary genres with at least 50 films; runtime bins (0,90], (90,120], (120,150], >150. Two films above 300 minutes are retained. Outcome: log10(gross). Budget model: runtime group + primary genre + log10(budget), with HC3 uncertainty.

| Research question | Result | Evidence and interpretation |
|---|---|---|
| Does reported revenue differ by runtime group? | Classical ANOVA F(3,7365)=129.10, p<.001; η²≈5.0%. Mean log10(gross): 6.91, 7.14, 7.61, 7.63. | runtime_means.png; runtime_description.csv. Descriptive rise flattens in the longest groups; significance is not causation. |
| Does it differ by primary genre? | Classical ANOVA F(7,7361)=123.70, p<.001; η²≈10.5%. | genre_description.csv; analysis reader. These are unadjusted group differences and can reflect other factors. |
| Does the runtime pattern vary by genre? | Exploratory nested F(19,7339)=3.339, p≈1.18×10⁻⁶. | interaction.png; cell_counts.png. Unequal groups and empty cells constrain inference; no values are imputed. |
| Does a runtime association remain after budget adjustment? | R²≈0.452, n=5,352. 120–150 vs ≤90 coefficient≈0.221 log10 units → ratio≈1.66, 95% HC3 interval 1.42–1.96. | runtime_ratios.png; regression_HC3.csv. Same genre and budget in the model; not an arithmetic-mean dollar ratio or a causal effect. |

Sample flow: **7,668 → 7,478 → 7,369 → 5,352**. The budget model excludes 2,017 main-analysis films without a positive recorded budget. Its coverage is 72.6% of the main sample, or 69.8% of raw records. The denominators differ.

## Statistical reliability and same-sample sensitivity extension

The [new computed report](ROBUSTNESS.md) and [mobile reading page](https://victorylzy-star.github.io/CISC7204-Data-Science-Portfolio/robustness.html) supplement the original notebook. Added on 28 November 2026 with AI assistance; these checks are not attributed to the original team report or presentation.

- Median-centred Levene tests identify unequal spread. Welch ANOVA still detects runtime differences (F=130.179, p≈7.98×10⁻⁶⁹) and genre differences (F=122.122, p≈4.27×10⁻¹⁴⁵). The saved Tukey HSD output is not robust pairwise confirmation.
- The original interaction design has 32 columns but rank 30. A full-rank observed-cell model tests 19 estimable departures from additivity: HC3 F(19,7339)=3.144, p≈4.54×10⁻⁶. This supports some non-additivity, not inference for unobserved combinations.
- For 120–150 vs ≤90 minutes, the genre-adjusted ratio changes from 8.00 in all 7,369 films to 6.28 after restricting to 5,352 positive-budget films. Adding budget on those identical rows gives 1.66 (95% HC3 interval 1.42–1.96); adding release-year categories gives 1.64 (1.39–1.92). These are distinct sample and specification changes, not causal decompositions.

Run the additional check after installing the existing requirements:

```text
python robustness.py
```

It regenerates ROBUSTNESS.md, robustness.html, assumption_tests.csv, observed_cells.csv, model_diagnostics.csv, sensitivity_comparison.csv/.png and robustness_summary.json beside the script. Original notebook outputs remain unchanged. Welch statistics are cross-checked against a second implementation; the estimable cell-model classical test reproduces the original nested F; same-row models are verified by row identity. No extra package is needed. Year categories are not inflation adjustment; pointwise intervals are not multiplicity-adjusted, and independence and sparse-cell limitations remain. This is AI-agent execution on Windows, not human independent reproduction.

![Separate sample changes from budget adjustment](sensitivity_comparison.png)

## Figures

![Reported gross by runtime](runtime_means.png)
![Sample cell counts](cell_counts.png)
![Adjusted runtime ratios and 95% HC3 intervals](runtime_ratios.png)

Source: Grijalva Movie Industry; Team 02 analysis. First two figures n=7,369; ratio figure n=5,352. Additional interaction and diagnostic figures are in the analysis reader. Images have full-size links on the website.

## Meaningful limitations

Observational associations cannot establish causation. Revenue coverage depends on the source definition; the sample is not established as representative of worldwide cinema. Nominal revenue across years is not inflation-adjusted. Budget missingness limits coverage. Unequal groups, heteroskedasticity and empty cells limit classical ANOVA/interaction interpretation. HC3 adjusts uncertainty for the budget model, not confounding or every model assumption. No strong claim is made for unobserved runtime–genre cells.

## Feedback and verification

The first textual review prompted plain-language explanations. Actual phone review then identified clipped GitHub notebook tables; analysis.html added horizontal scrolling and collapsible code. The author subsequently reported the classmate's no-problem confirmation. [Feedback evidence and exact commits](PEER_REVIEW.md).

Script/notebook execution and numerical comparisons passed. [Scope and limitations](VERIFICATION.md) · [Independent AI sub-agent report](AGENT_REPRODUCTION.md) · [Published ZIP verification](FINAL_BUNDLE_VERIFICATION.md). Human Python execution is not claimed or required by this evidence record.

## Other coursework

- [Assignment 1: Data Analysis](https://github.com/victorylzy-star/CISC7204-Assgn01-Data-Analysis)
- [Assignment 2: Data Visualization](https://github.com/victorylzy-star/CISC7204-Assgn02-Data-Visualization)

The public project omits student IDs, private contact details, team photographs and full team administrative documents. The included film metadata are third-party public data under the provider-listed licence, with attribution above.
