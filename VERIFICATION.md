# Verification — 28 November 2026

Full script ran successfully in a fresh environment using the supplied local CSV.
Python 3.12.14; exact direct dependency versions are in requirements.txt.
Confirmed source checksum and four population counts. Runtime F, genre F, interaction F and regression R² match the supplied snapshot within 1e-8. Four figures and result tables were generated.
The notebook also executed successfully from top to bottom (eight code cells, including inline plotting setup) in the same environment. Automated data download and another student's reproduction are not claimed as tested.

Feedback revision: four PNG figures are embedded in the re-executed notebook. Website documentation links target readable GitHub previews; full-size links were added to both website figures. Reviewer limitations are recorded in PEER_REVIEW.md.

## Additional reproduction check — 28 November 2026

A second fresh Python 3.12 environment was created. The published requirements.txt installed successfully from the local package cache. Copies of analysis.py and the verified CSV were run in a separate empty output folder. verify_results.py returned PASS for the checksum, population counts, selected model statistics and four generated figures. plot_runtime_ratios.py then reproduced three transformed ratios and 95% HC3 intervals. This tests the pinned dependency set and fresh output generation; it does not test access to the provider from another account or constitute another student's reproduction.

Added ratio estimates [95% HC3 intervals]: 90–120: 1.1808 [1.0348, 1.3474]; 120–150: 1.6642 [1.4166, 1.9551]; >150: 1.9449 [1.4629, 2.5858]. Reference: ≤90 minutes. Intervals are transformed coefficient intervals, not individual prediction intervals.

Pending human tasks: REVIEW_TASKS.md contains an actual-device navigation/readability test and a separate Python reproduction walkthrough. No follow-up replies are claimed yet.
