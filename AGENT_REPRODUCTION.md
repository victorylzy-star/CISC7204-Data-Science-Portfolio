# Independent AI sub-agent reproduction

Date: 28 November 2026. **AI sub-agent reproduction, not a human classmate review.**

## Environment and procedure

A separate working folder and fresh virtual environment were created on Windows with Python 3.12.14. The portfolio's pinned `requirements.txt` installed successfully using `uv pip install --offline` from the available local package cache. No existing analysis outputs were copied into the execution folder.

The supplied local `movies.csv` was used; its SHA-256 was verified as `addcc5390a8ebca83ff24f8b8de9341ca21ed8572931fd0a055b7c212d21e142`. This run did not test downloading data from Kaggle. Scripts were run headlessly using the Agg plotting backend.

| Check | Result |
|---|---|
| `analysis.py` | Exit code 0; fresh tables, summary and four PNG figures generated |
| `verify_results.py` | Exit code 0; PASS |
| `plot_runtime_ratios.py` | Exit code 0; ratio table and fifth PNG generated |
| Numerical comparison | Population counts, selected statistics, all regression coefficient/HC3 columns, and all three ratio intervals agreed with the included portfolio snapshot at relative and absolute tolerance `1e-8` |
| PNG integrity | All five generated PNG files decoded and passed image integrity checks |
| Notebook rerun | Saved outputs cleared, all eight code cells executed successfully in the new environment; no error outputs and four inline PNG outputs |

## Reproduced results

Sample flow: **7,668 raw → 7,478 cleaned → 7,369 main analysis → 5,352 budget regression**.

Runtime ANOVA F = 129.10222736; genre ANOVA F = 123.69731986; exploratory interaction F = 3.33899315. Budget-model R² = 0.45185576.

| Runtime comparison versus ≤90 minutes | Model-implied ratio | 95% HC3 interval |
|---|---:|---:|
| 90–120 minutes | 1.1808 | 1.0348–1.3474 |
| 120–150 minutes | 1.6642 | 1.4166–1.9551 |
| >150 minutes | 1.9449 | 1.4629–2.5858 |

Ratios and endpoints are obtained by raising 10 to the corresponding log10 coefficient and interval endpoints. They are not ratios of arithmetic-mean dollar revenues or causal effects.

## Warnings and limits

The interaction model emitted a rank-deficiency warning, consistent with the documented empty cells and exploratory effective-rank comparison. Headless plotting emitted non-interactive-display warnings, while still exporting valid images. Notebook startup emitted Windows event-loop and local-kernel transport warnings; execution completed successfully.

This verifies that the supplied code runs and reproduces the included numerical snapshot. It does not establish statistical model validity, causal identification, source-data worldwide coverage, real-phone readability, public link behavior, or another student's ability to reproduce the project. Online package installation, the data-download fallback, macOS/Linux execution and an interactive VS Code/Jupyter user workflow were not tested.
