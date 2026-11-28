# Feedback, response and final status — 28 November 2026

## Current conclusion

Feedback-driven improvements are implemented, and the author supplied the classmate's final confirmation that the revised reader had no further problems. Real phone review and AI program reproduction are separate evidence. No human classmate Python execution is claimed. Reviewer names were not supplied. Original screenshots and responses remain in the conversation and are not republished.

| Stage | What was actually checked | Finding and response | Exact evidence |
|---|---|---|---|
| Initial text/structure review | Wording and role attribution; no real phone or code execution | The 1.66 sentence was difficult; glossary and plain-language explanation added | [Initial response commit](https://github.com/victorylzy-star/CISC7204-Data-Science-Portfolio/commit/c3a0ad2fd3198e8b5118a80f88d708f3535d5d31) |
| Follow-up text/structure review | Captions, text, sample counts and attribution; no external link opening or Python | Requested narrow-screen guidance; note and image/table links added | Included in [phone-reader fix](https://github.com/victorylzy-star/CISC7204-Data-Science-Portfolio/commit/7312ad6340c66cba48544637fcb76d337bccb9c8), rather than a separately named commit |
| Actual iPhone 13 review | Safari and WeChat; main text, three figures, full-size links, numerical table, six external destinations | Main content/links worked; GitHub notebook tables/code were clipped without horizontal access | Four user-supplied screenshots; [reader fix](https://github.com/victorylzy-star/CISC7204-Data-Science-Portfolio/commit/7312ad6340c66cba48544637fcb76d337bccb9c8) |
| Author/assistant reader check | Simulated 390-pixel viewport; nine tables, four figures; keyboard scrolling | No page overflow; table regions scroll horizontally. This is not a real-phone touch test. | [Verification/log cleanup](https://github.com/victorylzy-star/CISC7204-Data-Science-Portfolio/commit/721d77ee4253709354357f45ba26d6a28f67be79) |
| Classmate's follow-up confirmation | Author reported “同學反饋沒問題了” after receiving the updated reader | No further problems reported. No additional screenshot/per-browser details supplied; these are not inferred. | [Acceptance record](https://github.com/victorylzy-star/CISC7204-Data-Science-Portfolio/commit/f1df39d125c1555e6167e009cdd3e1f6fc3b277a) |

## Program and public-access checks (AI evidence)

An independent agent used cookie-free GET requests for README, the original notebook, verification page, both assignment repositories and the initial feedback commit: all returned HTTP 200 without a login redirect. This does not by itself prove complete rendering.

A second independent AI sub-agent created a fresh environment, installed the pinned dependencies from cache, ran all three scripts and eight notebook code cells, decoded five PNGs and compared results at tolerance 1e-8. [Report](AGENT_REPRODUCTION.md). It used the supplied local CSV; human Python execution and a fresh Kaggle download are not claimed. The exact verified snapshot is now included so readers do not need a fresh download.
