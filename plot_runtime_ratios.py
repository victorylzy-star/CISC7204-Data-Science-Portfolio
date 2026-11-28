from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

base = Path(__file__).resolve().parent
source = base / "analysis_outputs" / "regression_HC3.csv"
if not source.exists():
    source = base / "regression_HC3.csv"
d = pd.read_csv(source)
d = d.loc[d.term.str.startswith("C(runtime_bin)")].copy()
d["group"] = ["90–120 minutes", "120–150 minutes", ">150 minutes"]
for key, col in [("ratio", "coefficient"), ("lower_95", "CI_low"), ("upper_95", "CI_high")]:
    d[key] = np.power(10.0, d[col])
assert len(d) == 3 and (d.lower_95 < d.ratio).all() and (d.ratio < d.upper_95).all()
d[["group", "ratio", "lower_95", "upper_95"]].to_csv(base / "runtime_ratios.csv", index=False)
fig, ax = plt.subplots(figsize=(10.5, 5.9))
y = np.arange(3)
ax.errorbar(d.ratio, y, xerr=[d.ratio-d.lower_95, d.upper_95-d.ratio], fmt="o", color="#12675d", capsize=6, markersize=8, linewidth=2)
ax.axvline(1, color="#6b7475", linestyle="--", linewidth=1.3)
ax.set_yticks(y, d.group, fontsize=12)
ax.invert_yaxis()
ax.set_xlim(.85, 3.45)
ax.set_xlabel("Model-implied revenue ratio vs films up to 90 minutes", fontsize=11)
ax.set_title("Runtime comparisons after accounting for genre and budget", loc="left", fontsize=14, pad=34)
ax.text(0, 1.02, "Dots: estimates · Lines: 95% HC3 intervals · Dashed line: ratio 1 (reference)", transform=ax.transAxes, fontsize=10, color="#42545a")
for i, row in enumerate(d.itertuples()):
    ax.text(3.38, i, f"{row.ratio:.2f} [{row.lower_95:.2f}, {row.upper_95:.2f}]", ha="right", va="center", fontsize=11)
ax.grid(axis="x", alpha=.2)
ax.spines[["top", "right"]].set_visible(False)
fig.text(.02, .07, "Source: Grijalva Movie Industry; Team 02 analysis. Regression n = 5,352.", fontsize=10)
fig.text(.02, .025, "10 raised to log10 coefficients/intervals; not mean-dollar ratios, prediction intervals, or causal effects.", fontsize=9)
fig.subplots_adjust(left=.20, right=.98, top=.78, bottom=.23)
fig.savefig(base / "runtime_ratios.png", dpi=180)
plt.close(fig)
print(d[["group", "ratio", "lower_95", "upper_95"]].to_string(index=False))
