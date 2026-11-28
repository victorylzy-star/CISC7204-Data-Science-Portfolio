# Verification summary — 28 November 2026

## Current status

- Windows / Python 3.12.14. Published pinned dependencies installed successfully in fresh environments using the local package cache.
- analysis.py and verify_results.py passed; raw/clean/main/regression sample counts were 7,668 / 7,478 / 7,369 / 5,352. Checksum and selected F statistics/R² matched the supplied snapshot within 1e-8.
- plot_runtime_ratios.py reproduced ratios 1.1808 [1.0348,1.3474], 1.6642 [1.4166,1.9551], and 1.9449 [1.4629,2.5858]; reference ≤90 minutes.
- Executed notebook: eight successful code cells including plotting setup, four inline figures, no error outputs. Independent AI sub-agent reproduced all regression columns and five valid PNGs; see AGENT_REPRODUCTION.md.
- Actual iPhone 13 / Safari and WeChat review reported working main-page content, figures and links, but clipped GitHub notebook tables. The separate analysis.html reader addressed this. The author subsequently supplied the classmate's no-problem confirmation. See PEER_REVIEW.md for the complete chain and actual commit links.
- At simulated width 390 pixels the reader had no page overflow; all nine table regions used horizontal scrolling, and keyboard input moved the first table by 40 pixels. Execution paths were removed from displayed logs while retaining warning messages/results.
- The verified movies.csv snapshot is now included with DATA_SOURCE.md, removing the need for a Kaggle login for this version. The published commit archive was anonymously downloaded and successfully rerun using only its included CSV; see FINAL_BUNDLE_VERIFICATION.md.

## Scope limits

Agent execution is not human classmate reproduction. Fresh Kaggle download, online package installation, macOS/Linux execution and an interactive VS Code/Jupyter user workflow were not tested. Browser simulation is not an iPhone touch test; the latter is represented only by the supplied review. Numerical reproduction does not prove causal identification, model validity or worldwide data coverage. The interaction rank-deficiency warning is retained and its empty-cell limitation is documented.

## Published archive verification

The official GitHub archive for commit 07aa98169b061fd8cbe455952e27d9793a2ae5f9 was obtained without cookies (HTTP 200). Archive paths were checked before extraction. Only files and movies.csv from that archive were used. All three scripts returned exit code 0 and verify_results.py printed PASS; the two ANOVA effect sizes also matched. This final run reused the separately created pinned-dependency environment, rather than claiming another installation. [Full report](FINAL_BUNDLE_VERIFICATION.md).
