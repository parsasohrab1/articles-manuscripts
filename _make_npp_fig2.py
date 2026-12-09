from pathlib import Path
import json
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

p = Path("npp-hmi-upload/figures")
p.mkdir(parents=True, exist_ok=True)
print("existing", list(p.glob("*")))
d = json.loads(
    Path(
        r"C:\Users\asus\Documents\companies\petro pala toos\AI\products\clones\_reject-mature-5\articles-npp-hmi-timing\outputs\results.json"
    ).read_text(encoding="utf-8")
)
first = d["closed_set"]["alpha_0.05"]["first_correct_singleton_s"]
# Cumulative share of runs that have already produced a correct singleton by time T
# (only windows reported in results.json).
xs = [60, 120, 600]
ys = [
    first["share_resolved_by_60s"],
    first["share_resolved_by_120s"],
    1.0 - first["share_never_resolved_by_600s"],
]
plt.figure(figsize=(5, 3), dpi=100)
plt.plot(xs, ys, "o-")
plt.axvline(120, color="r", ls="--")
plt.xlabel("Time (s)")
plt.ylabel("Share resolved by time")
plt.title(
    "Cumulative correct singleton (by 120s="
    + str(round(first["share_resolved_by_120s"], 3))
    + "; never by 600s="
    + str(round(first["share_never_resolved_by_600s"], 3))
    + ")"
)
plt.ylim(0, 1.05)
plt.tight_layout()
out = p / "fig2_first_singleton.png"
plt.savefig(out)
plt.close()
print("saved", out, out.stat().st_size)
for f in sorted(p.glob("*.png")):
    print(f.name, f.stat().st_size)
