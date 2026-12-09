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
cs = d["closed_set"]["alpha_0.05"]["by_window"]
first = d["closed_set"]["alpha_0.05"]["first_correct_singleton_s"]
xs = [20, 60, 90, 120, 180, 300, 600]
ys = [cs[str(x)]["singleton_correct"][0] for x in xs]
plt.figure(figsize=(5, 3), dpi=100)
plt.plot(xs, ys, "o-")
plt.axvline(120, color="r", ls="--")
plt.xlabel("Time (s)")
plt.ylabel("Correct-singleton share")
plt.title(
    "by 120s="
    + str(round(first["share_resolved_by_120s"], 3))
    + "; never="
    + str(round(first["share_never_resolved_by_600s"], 3))
)
plt.ylim(0, 1.05)
plt.tight_layout()
out = p / "fig2_first_singleton.png"
plt.savefig(out)
plt.close()
print("saved", out, out.stat().st_size)
for f in sorted(p.glob("*.png")):
    print(f.name, f.stat().st_size)
