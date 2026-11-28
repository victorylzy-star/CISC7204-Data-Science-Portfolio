# Final published-bundle verification

Date: 28 November 2026. Independent AI sub-agent check; not a human classmate review.

The public archive for commit `07aa98169b061fd8cbe455952e27d9793a2ae5f9` was downloaded anonymously, without cookies or credentials, from GitHub's official codeload endpoint. HTTP status: **200**. Archive entries were checked for absolute paths, parent traversal, backslash paths and symbolic links before extraction.

Archive SHA-256: `4fa7aa0270953fcee068e9158119ba5683efb4ee0ff5041ebf04e81233c36dff`.

Only the archive's included `movies.csv` was used; no separate local dataset was supplied. It contains **7,668 rows × 15 columns**, with SHA-256 `addcc5390a8ebca83ff24f8b8de9341ca21ed8572931fd0a055b7c212d21e142`.

The extracted code was executed on Windows with Python 3.12.14, using the fresh pinned-dependency environment from the independent sub-agent reproduction. Headless plotting used Agg. The environment was reused for this final archive check; it was not reinstalled a second time.

| Command from the extracted archive | Result |
|---|---|
| `python analysis.py` | Exit 0; fresh outputs generated |
| `python verify_results.py` | Exit 0; **PASS** |
| `python plot_runtime_ratios.py` | Exit 0; ratio table and figure generated |

Reproduced sample counts: 7,668 raw; 7,478 cleaned; 7,369 main analysis; 5,352 budget regression. Runtime F = 129.10222736; genre F = 123.69731986; exploratory interaction F = 3.33899315; budget-model R² = 0.45185576.

One-way ANOVA η², calculated as `(F × df1) / (F × df1 + df2)`: runtime **0.04996019**, genre **0.10525024**. These support the reported approximate effect sizes of 5.0% and 10.5% for the corresponding one-way comparisons.

The check demonstrates that the exact public archive supplies the code and CSV needed for this tested execution route. It does not establish causal validity, worldwide coverage of the source gross field, real-phone readability, human classmate reproduction, or online package/data downloading. Notebook execution was verified separately in the independent sub-agent report, not rerun in this final archive check.
