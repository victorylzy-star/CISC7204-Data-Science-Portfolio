from pathlib import Path
import hashlib, json, math

base = Path(__file__).resolve().parent
data = base / "movies.csv"
if data.exists():
    expected = "addcc5390a8ebca83ff24f8b8de9341ca21ed8572931fd0a055b7c212d21e142"
    assert hashlib.sha256(data.read_bytes()).hexdigest() == expected, "Different data snapshot: check provider version."
folder = base / "analysis_outputs"
assert folder.exists(), "Run analysis.py first; this check requires freshly generated outputs."
s = json.loads((folder / "summary.json").read_text())
for key, expected in {"raw_n":7668,"clean_n":7478,"analysis_n":7369,"reg_n":5352,"genres":8}.items():
    assert s[key] == expected, (key, s[key], expected)
for key, expected in {"runtime_F":129.10222735974747,"genre_F":123.69731985829883,"interaction_F":3.33899315211962,"R2":0.45185575673034606}.items():
    assert math.isclose(s[key],expected,rel_tol=1e-8,abs_tol=1e-8), (key,s[key],expected)
for name in ["runtime_means.png","cell_counts.png","interaction.png","regression_diagnostics.png"]:
    assert (folder/name).stat().st_size > 1000, name
print("PASS: source snapshot (when present), populations, selected statistics and four generated figures.")
print("This is a numerical smoke check, not proof of model validity or independent human review.")
