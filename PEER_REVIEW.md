# Feedback and response — 28 November 2026

## Source and scope

The portfolio author supplied feedback described as a classmate's response, dated 28 November 2026. No reviewer name was supplied. The stated method was webpage text and structure extraction. The reviewer explicitly did not visually measure phone charts, open external links/README, or install/run the code. These limitations are retained; this record does not claim an independent reproduction or visual mobile test.

## Feedback received

The reviewer understood the research question and could distinguish individual contributions from team outputs. Their highest-priority request was to simplify the sentence describing the 1.66 fitted revenue ratio. They also recommended plain-language explanations of log10, ANOVA and HC3. They suggested a real phone/links check but did not report having performed it.

## Changes made in response

- Replaced the compressed coefficient sentence with separate statements describing the runtime groups and the genre/budget adjustment.
- Clarified that the ratio comes from log-transformed revenue, is not a ratio of arithmetic mean dollar revenues, and does not establish causation.
- Added a glossary explaining log10, ANOVA and HC3.

The commit entitled **Address portfolio feedback with plain-language results and glossary** contains this response. [View the exact improvement commit](https://github.com/victorylzy-star/CISC7204-Data-Science-Portfolio/commit/c3a0ad2fd3198e8b5118a80f88d708f3535d5d31).

## Separate author/assistant self-check improvements

Documentation and notebook links now lead to GitHub's readable previews. Figures have full-size links. README adds download, folder and expected-output steps. Notebook embeds its four generated figures. These changes are self-check improvements and are not represented as observations made by the reviewer.

## Verification

The response preserves the model estimate, sample counts and association/causation distinction. Notebook and website checks are documented in VERIFICATION.md. A further human visual review on a phone and an independent reproduction would strengthen the evidence.

## Follow-up invitation prepared

REVIEW_TASKS.md provides actual phone/links checks, a comprehension question and an independent reproduction task. A follow-up text/structure review has now been supplied (see below); successful classmate execution has not been reported. The new ratio chart, provenance wording and sample-selection explanation are author/assistant improvements; they are not attributed to additional reviewer observations.

## Follow-up feedback — 28 November 2026

Source: a second response supplied by the portfolio author. Stated environment: web text and structure retrieval, not an actual phone and without local Python. No reviewer name was supplied.

Attempted: A1 text reading, A2 caption/alt-text/link-structure inspection, A4 attribution and sample-count reading. Not attempted: real-phone zoom or image-label checks, A3 external link opening, B1–B5 installation/execution.

The response confirmed clearer 1.66 wording and glossary, accessible figure descriptions, clear individual/team attribution and the 7,668 → 7,369 → 5,352 sample explanation. It requested a short reminder near “A closer look at my analysis” pointing narrow-screen readers to the full-size Figure 3 and numerical table.

Response implemented: added that reminder with direct image/table links. Separately, tightened the ratio wording: 0.221 is a difference in fitted log10 revenue and 1.66 is the back-transformed ratio, not a ratio of log10 values. This is a statistical clarification by the author/assistant, not a new error claimed by the reviewer.

The commit titled **Address follow-up review with narrow-screen reading guidance** records these changes. Human phone/links testing and independent classmate reproduction remain uncompleted; an AI agent check, if added, is separate evidence.

## Actual phone review — 28 November 2026

The author supplied an iPhone 13 review using both WeChat's built-in browser and Safari, with four screenshots. Reported results: portfolio page text/layout was fine; all three charts and their full-size views were readable; the numerical table opened and the 1.66 estimate/interval could be found; Documentation, Notebook, Reproduction evidence, Assignments 1/2 and the feedback commit opened normally. The explanation was understandable. Python was not installed or executed in this review.

Concrete issue: wide tables in GitHub's rendered analysis.ipynb were clipped and could not be horizontally scrolled in either phone browser. Screenshots corroborate clipping of the raw-data preview and runtime-by-genre table, with long code also cut off. Screenshots are retained in the conversation, not republished.

Response: added analysis.html, a separate reader generated from the executed notebook, with per-table and per-code horizontal scrolling and collapsible code. The homepage's “Read the analysis notebook” now opens this reader; its navigation preserves the original executable notebook and run instructions. The commit titled **Fix phone notebook reading and record real-device feedback** records this improvement. The revised reader requires a follow-up phone check before claiming the observed issue is resolved on the reviewer's device.

## Separate AI agent checks

An independent agent's cookie-free HTTP checks returned 200 with no login redirect for the README, original notebook, verification page, both assignment repositories and initial feedback commit. This establishes anonymous retrieval, not complete notebook rendering. Another independent AI sub-agent reproduced the pinned installation, three scripts, numerical results, five PNGs and eight notebook code cells; see AGENT_REPRODUCTION.md. It used the provided local CSV, not a fresh Kaggle download. Neither agent check is labelled as a human classmate reproduction.

Phone-fix commit: https://github.com/victorylzy-star/CISC7204-Data-Science-Portfolio/commit/7312ad6340c66cba48544637fcb76d337bccb9c8

The updated reader was checked at a simulated 390-pixel viewport: all nine tables are horizontally scrollable regions; no full-page horizontal overflow was observed; keyboard interaction moved the first table. Actual iPhone touch rechecking remains pending.

## Revised reader accepted — 28 November 2026

After receiving the updated mobile analysis reader, the author reported: “同學反饋沒問題了” (the classmate reported no further problems). This closes the reported phone-reading issue through the supplied follow-up confirmation. No additional screenshot or per-browser breakdown was supplied for this recheck; those details are not inferred. The original issue was reported on iPhone 13 in Safari and WeChat. This acceptance concerns the revised reading experience, not a human Python execution.

Evidence chain: original real-device clipping report → separate horizontally scrollable analysis reader → simulated scrolling check → classmate's no-problem follow-up. The fix commit is 7312ad6340c66cba48544637fcb76d337bccb9c8, followed by verification/log-cleanup commit 721d77ee4253709354357f45ba26d6a28f67be79.
