# LIU ZHIYI — Data Science Portfolio

Portfolio for CISC7204. [Visit the website](https://victorylzy-star.github.io/CISC7204-Data-Science-Portfolio/) · [Analysis notebook](analysis.ipynb)

## Featured project: Movie runtime, genre and box office (1980–2020)

Research question: How do movie runtime and primary genre relate to the dataset’s reported gross revenue, and do these associations persist after adjusting for production budget?

This is a Team 02 project. My individual contribution was ANOVA, interaction analysis, budget-adjusted regression, and the final oral presentation. The dataset, charts and project materials are collaborative outputs; I do not claim sole authorship. My contribution is confirmed by me and described in the team report. AI assistance supported portfolio preparation and code verification; I remain responsible for reviewing the work.

## Data and responsible use

Daniel Grijalva, Movie Industry: https://www.kaggle.com/datasets/danielgrijalvas/movies

The source snapshot contains 7,668 records and 15 fields (1980–2020), downloaded in the supplied team materials on 6 November 2026. SHA-256: `addcc5390a8ebca83ff24f8b8de9341ca21ed8572931fd0a055b7c212d21e142`.

Only this dataset is analysed. The Movies Dataset was a background reference, not a merged analytical source. Early planning referred to 2018–2025; the final scope follows the actual 1980–2020 data.

The provider's Data Card labels this dataset **CC0: Public Domain** (checked 28 November 2026): https://www.kaggle.com/datasets/danielgrijalvas/movies · https://creativecommons.org/publicdomain/zero/1.0/. This records the provider's licence declaration; no ownership is asserted over third-party data. Raw CSV is obtained from the provider using the instructions below. No team photographs, student IDs, meeting records, private contact details, or full team documents are published in this repository. The site uses team-derived aggregate results with attribution. No blanket licence is asserted over teammates' work or third-party data.

## Start here

1. On this repository page, choose **Code → Download ZIP**, then extract it. Alternatively, clone the repository with Git.
2. Open a terminal in the extracted folder containing `analysis.py` and `requirements.txt`.
3. Download and extract `movies.csv` from the provider linked above; place it in this folder. A Kaggle sign-in may be required. Check the provider's terms before use.
4. Follow the environment commands below. The tested route uses a manually obtained local CSV.
5. Successful execution prints source rows **7,668**, regression **n=5,352**, and **R-squared ≈0.451856**, then saves results in `analysis_outputs/`.

## Run from a clean environment

Tested on Windows / Python 3.12.14 on 28 November 2026. Use Python 3.12 and the pinned dependencies.

```sh
python -m venv .venv
# Windows Command Prompt:
.venv\Scripts\activate
# Windows PowerShell alternative without activation:
# .venv\Scripts\python.exe -m pip install -r requirements.txt
# .venv\Scripts\python.exe analysis.py
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python analysis.py
```

Download `movies.csv` from the source above and place it beside `analysis.py`. If missing, the script attempts the provider's public archive endpoint. That fallback requires network access and may be subject to provider restrictions; manual download remains available. Check the printed SHA-256 against the snapshot above. The local-data route has been tested; automated download has not been tested in this verification run.

The script writes four figures and numerical evidence into `analysis_outputs/`. Root-level PNG/CSV/JSON files are the verified website snapshot. Re-running changes the output folder; copy reviewed updated figures to the root to update the website. For Jupyter, open `analysis.ipynb` with the same environment and run all cells in order. The notebook is generated from the same script with verification outputs and four inline figures. To read it without installing anything, use its GitHub preview. To run interactively in VS Code, install its official Python and Jupyter extensions and select the `.venv` interpreter as the notebook kernel. A standalone Jupyter browser interface is not installed by this requirements file.

## Methods and findings

Numeric cleaning removes missing/non-positive runtime and gross; primary genre categories need at least 50 films. Runtime bins are (0,90], (90,120], (120,150], and >150 minutes. Two films above 300 minutes are retained.

Sample flow: **7,668 → 7,478 → 7,369** (eight genres). Positive-budget regression: **5,352**, or 69.8% of the original data.

- Mean log10(gross) by runtime group: 6.91, 7.14, 7.61, 7.63. These are mean logarithms, not mean dollar revenues.
- Runtime ANOVA F≈129.10; genre ANOVA F≈123.70. Statistical significance does not establish large effects or causation.
- Exploratory nested interaction test F(19,7339)≈3.339. Empty cells reduce identifiability; no values are imputed.
- OLS includes runtime group, primary genre and log10(budget), with HC3 uncertainty. R²≈0.452. The 120–150 vs ≤90 coefficient is ≈0.221 log10 units, corresponding to a fitted revenue ratio of ≈1.66, conditional on model covariates. This is not a causal effect or a ratio of arithmetic mean revenues.

## Figures

![Runtime groups](runtime_means.png)
Source: Grijalva Movie Industry; Team 02 calculations; n=7,369. Gross is expressed on a base-10 logarithmic scale.

![Cell counts](cell_counts.png)
Source: same dataset; n=7,369. Zero denotes an unobserved runtime–genre cell.

![Exploratory interaction](interaction.png)
Source: same dataset; descriptive group means, n=7,369; gaps are not interpolated.

![Regression diagnostics](regression_diagnostics.png)
Source: same dataset; budget regression n=5,352. Diagnostics reveal remaining model limitations.

## Limitations and status

Observational associations cannot establish causation. Unequal groups and empty cells limit interaction interpretation. Missing positive budgets reduce regression coverage; residuals are heteroskedastic and non-normal. HC3 changes uncertainty estimation, not confounding or model fit. Revenues are nominal across years; adding year is not a full inflation adjustment. The source's gross-field coverage and comparability also depend on the provider. Analysis and site are prepared. Text/structure feedback was received on 28 November 2026 and addressed with a plain-language explanation and glossary; see PEER_REVIEW.md for scope and evidence.

## Reproducibility evidence

The full script was executed with local CSV in a newly created environment on 28 November 2026. Sample sizes, F statistics and R² match the supplied numerical snapshot within 1e-8. See [verification](VERIFICATION.md), [summary](summary.json), [sample flow](sample_flow.csv) and [regression estimates](regression_HC3.csv).

## Other coursework

- [Assignment 1: Data Analysis](https://github.com/victorylzy-star/CISC7204-Assgn01-Data-Analysis)
- [Assignment 2: Data Visualization](https://github.com/victorylzy-star/CISC7204-Assgn02-Data-Visualization)

## Peer review

Feedback received on 28 November 2026 identified the 1.66 ratio sentence as the main readability problem and suggested explaining log10, ANOVA and HC3. The website now splits the statistical statement into plain language, states the comparison groups and controls, and adds a glossary. [Review record](PEER_REVIEW.md) · [Feedback improvement commit](https://github.com/victorylzy-star/CISC7204-Data-Science-Portfolio/commit/c3a0ad2fd3198e8b5118a80f88d708f3535d5d31).

The supplied feedback explicitly used text/structure extraction. It does not establish a mobile visual test, successful link navigation or independent code reproduction.

Source metadata note: the provider page retains an older 6,820-row / 1986–2016 description, whereas the supplied CSV and source explorer cover 1980–2020. The verified snapshot has 7,668 rows; use its checksum, not the older prose, to identify the analysed data. The provider describes gross as movie revenue without independently establishing worldwide coverage in the visible field description; worldwide gross is the team’s project framing and should be interpreted with this provenance limitation.

## Added analysis evidence

![Adjusted runtime ratios](runtime_ratios.png)

The three runtime comparisons transform coefficients and HC3 confidence limits with `10**value`. They compare each group with ≤90 minutes at the same genre and budget. They are not arithmetic-mean dollar ratios, predictions for individual films, or causal effects. [Values](runtime_ratios.csv).

To validate fresh outputs and recreate this additional figure after running `analysis.py`:

```sh
python verify_results.py
python plot_runtime_ratios.py
```

`verify_results.py` checks generated results in `analysis_outputs/`, rather than silently accepting the saved root-level snapshot. Expected terminal result: `PASS`. `plot_runtime_ratios.py` uses fresh regression output if present and otherwise the included snapshot; it writes `runtime_ratios.png` and `runtime_ratios.csv` to the project root.

The budget model excludes 2,017 of the 7,369 main-analysis films because a positive recorded budget is absent. Its 5,352 films represent 72.6% of that sample and 69.8% of the raw records. This selection limits generalization; the two percentages use different denominators.

## Independent reproduction and follow-up review

Use [REVIEW_TASKS.md](REVIEW_TASKS.md) for a practical walkthrough and feedback template. The real-phone review has been received; the author has reported that the classmate found no further problems with the revised analysis.html reader. Human Python reproduction remains pending. A nontechnical reviewer can recheck the new reader; a reviewer with Python can attempt the reproduction task. Record what was actually done, including failures.

## Mobile analysis reader

[Open the readable analysis page](https://victorylzy-star.github.io/CISC7204-Data-Science-Portfolio/analysis.html). It preserves the executed notebook tables and figures in a separate reading view, with horizontally scrollable table/code regions and collapsible source code. The original analysis.ipynb remains the executable source. This was added after an iPhone 13 reviewer reported clipped GitHub notebook tables in both Safari and WeChat.

[Independent AI sub-agent reproduction report](AGENT_REPRODUCTION.md): pinned dependency installation, three scripts and the notebook passed in a separate environment. This is agent verification, not a human classmate execution. A human phone reviewer verified links and images, but did not execute Python. The author subsequently reported the classmate's no-problem confirmation for the revised reader; see PEER_REVIEW.md.
