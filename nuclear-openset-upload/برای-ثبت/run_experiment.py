"""One-command reproduction: download NPPAD (if needed), evaluate open-set methods, write results.json and figures.

    python scripts/run_experiment.py
"""
import json
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from sklearn.ensemble import RandomForestClassifier

ROOT = os.path.join(os.path.dirname(__file__), "..")
sys.path.insert(0, os.path.join(ROOT, "src"))
from nucopenset import data, features, reject, scores  # noqa: E402

WINDOWS = [120, 300, 600]
KEEP_FRAC = 0.9  # target 10% known false-reject on calibration
ALPHA_SCORE = 0.05
NSPLIT_LOO = 5
NSPLIT_CLOSED = 10
N_PCA = 10

runs_dir = os.path.join(ROOT, "data", "runs")
if not os.path.isdir(runs_dir) or not os.listdir(runs_dir):
    print("Downloading NPPAD runs…", flush=True)
    data.download(runs_dir)
X, y, _ids = data.load(runs_dir)
K = len(data.TYPES)


def split_indices(seed):
    rng = np.random.default_rng(seed)
    tr, ca, te = [], [], []
    for c in range(K):
        idx = rng.permutation(np.where(y == c)[0])
        a, b = int(0.5 * len(idx)), int(0.75 * len(idx))
        tr += list(idx[:a])
        ca += list(idx[a:b])
        te += list(idx[b:])
    return np.array(tr), np.array(ca), np.array(te)


def fit_rf(f_tr, y_tr, seed):
    return RandomForestClassifier(n_estimators=200, random_state=seed, n_jobs=1).fit(f_tr, y_tr)


def mean_std(vals):
    return [float(np.mean(vals)), float(np.std(vals))]


out = {
    "maturity_level": 5,
    "public_data": {
        "name": "NPPAD simulated PWR accident runs (NuclearPowerPlantAccidentData)",
        "url": "https://github.com/thu-inet/NuclearPowerPlantAccidentData",
        "licence": "CC BY 4.0 (Sci. Data 2022; repository terms)",
        "accessed": "2026-12-21",
    },
    "reproduce": "python scripts/run_experiment.py",
    "statistics": "mean and standard deviation over repeated run-level splits; leave-one-accident-type-out means",
    "n_runs": int(len(y)),
    "types": data.TYPES,
    "runs_per_type": {t: int((y == i).sum()) for i, t in enumerate(data.TYPES)},
    "windows_s": WINDOWS,
    "msp_reject": {"keep_frac_known_cal": KEEP_FRAC, "by_window": {}},
    "open_set_scores": {"alpha": ALPHA_SCORE, "n_components": N_PCA, "by_window": {}},
    "closed_set_rf": {"by_window": {}},
    "baselines": {
        "names": [
            "random forest point prediction without reject",
            "maximum softmax probability reject (MSP) calibrated on known validation runs",
            "class-conditional Mahalanobis distance in PCA subspace",
            "multinomial logistic energy score in PCA subspace",
        ],
    },
}


# Closed-set RF accuracy (no reject) for context
for w in WINDOWS:
    accs = []
    for seed in range(NSPLIT_CLOSED):
        tr, ca, te = split_indices(seed)
        f_tr, scale = features.window_features(X[tr], w)
        f_te, _ = features.window_features(X[te], w, scale)
        model = fit_rf(f_tr, y[tr], seed)
        prob = model.predict_proba(f_te)
        pred = model.classes_[prob.argmax(1)]
        accs.append(float(np.mean(pred == y[te])))
    out["closed_set_rf"]["by_window"][str(w)] = mean_std(accs)

# Leave-one-type-out open-set evaluation
for w in WINDOWS:
    msp_rows, mah_rows, en_rows = [], [], []
    for held in range(K):
        per_seed_msp, per_mah, per_en = [], [], []
        for seed in range(NSPLIT_LOO):
            tr, ca, te = split_indices(seed)
            tr_k, ca_k = tr[y[tr] != held], ca[y[ca] != held]
            te_k = te[y[te] != held]
            unknown_idx = np.concatenate([tr[y[tr] == held], ca[y[ca] == held], te[y[te] == held]])
            classes = sorted(set(y[tr_k]))
            remap = {k: i for i, k in enumerate(classes)}
            y_tr_m = np.array([remap[k] for k in y[tr_k]])
            y_ca_m = np.array([remap[k] for k in y[ca_k]])
            y_te_m = np.array([remap[k] for k in y[te_k]])

            f_tr, scale = features.window_features(X[tr_k], w)
            f_ca, _ = features.window_features(X[ca_k], w, scale)
            f_te, _ = features.window_features(X[te_k], w, scale)
            f_u, _ = features.window_features(X[unknown_idx], w, scale)

            model = fit_rf(f_tr, y_tr_m, seed)
            p_ca = model.predict_proba(f_ca)
            p_te = model.predict_proba(f_te)
            p_u = model.predict_proba(f_u)
            thr = reject.threshold(p_ca, keep=KEEP_FRAC)
            kr, ud = reject.rates(p_te, p_u, thr)
            acc_k, cov_k = reject.accepted_accuracy(p_te, y_te_m, thr)
            per_seed_msp.append(
                {
                    "known_false_reject": kr,
                    "unknown_detect": ud,
                    "accepted_known_accuracy": acc_k,
                    "known_accept_rate": cov_k,
                }
            )

            queries = [f_u, f_te, f_ca]
            for kind, bucket in (("mahalanobis", per_mah), ("energy", per_en)):
                s_u, s_k, s_ca = scores.scores(f_tr, y[tr_k], queries, kind, N_PCA)
                thr_s = scores.upper_threshold(s_ca, ALPHA_SCORE)
                bucket.append(
                    {
                        "unknown_detect": float(np.mean(np.asarray(s_u) > thr_s)),
                        "known_reject": float(np.mean(np.asarray(s_k) > thr_s)),
                        "auroc": scores.auroc(s_u, s_k),
                    }
                )
        msp_rows.append(
            {
                "held_out": data.TYPES[held],
                **{k: float(np.mean([r[k] for r in per_seed_msp])) for k in per_seed_msp[0]},
            }
        )
        for kind, per_kind, rows in (
            ("mahalanobis", per_mah, mah_rows),
            ("energy", per_en, en_rows),
        ):
            rows.append(
                {
                    "held_out": data.TYPES[held],
                    **{k: float(np.mean([r[k] for r in per_kind])) for k in per_kind[0]},
                }
            )
        print(f"window {w}s held-out {data.TYPES[held]} MSP detect {msp_rows[-1]['unknown_detect']:.3f}", flush=True)

    def pack(rows, keys):
        return {
            "per_type": rows,
            **{k: float(np.mean([r[k] for r in rows])) for k in keys},
        }

    msp_keys = list(msp_rows[0].keys())
    msp_keys.remove("held_out")
    out["msp_reject"]["by_window"][str(w)] = pack(msp_rows, msp_keys)
    score_block = {}
    for label, rows in (("mahalanobis", mah_rows), ("energy", en_rows)):
        keys = [k for k in rows[0] if k != "held_out"]
        score_block[label] = pack(rows, keys)
    out["open_set_scores"]["by_window"][str(w)] = score_block

# Figures
fig_dir = os.path.join(ROOT, "figures")
os.makedirs(fig_dir, exist_ok=True)

w_plot = "300"
msp = out["msp_reject"]["by_window"][w_plot]
types_ord = [r["held_out"] for r in msp["per_type"]]
det = [r["unknown_detect"] for r in msp["per_type"]]

fig, ax = plt.subplots(figsize=(7, 4))
ax.bar(types_ord, det, color="steelblue")
ax.axhline(msp["unknown_detect"], color="crimson", ls="--", label=f"mean {msp['unknown_detect']:.2f}")
ax.set_ylabel("Unknown-type detection rate (MSP reject)")
ax.set_xlabel("Held-out accident type")
ax.set_title(f"Leave-one-type-out at {w_plot} s window")
ax.legend()
fig.tight_layout()
fig.savefig(os.path.join(fig_dir, "fig1_msp_per_type.png"), dpi=150)
plt.close(fig)

fig, ax = plt.subplots(figsize=(6, 4))
means = []
for w in WINDOWS:
    means.append(out["msp_reject"]["by_window"][str(w)]["unknown_detect"])
ax.plot(WINDOWS, means, "o-", label="MSP reject")
for kind, style in (("mahalanobis", "s--"), ("energy", "^-.")):
    ys = [out["open_set_scores"]["by_window"][str(w)][kind]["unknown_detect"] for w in WINDOWS]
    ax.plot(WINDOWS, ys, style, label=kind)
ax.set_xlabel("Window end time after accident (s)")
ax.set_ylabel("Mean unknown-type detection rate")
ax.set_title("Open-set detectors on NPPAD (leave-one-type-out)")
ax.legend()
fig.tight_layout()
fig.savefig(os.path.join(fig_dir, "fig2_detect_vs_window.png"), dpi=150)
plt.close(fig)

fig, ax = plt.subplots(figsize=(6, 4))
acc = [out["closed_set_rf"]["by_window"][str(w)][0] for w in WINDOWS]
ax.plot(WINDOWS, acc, "o-", label="RF closed-set accuracy")
msp_acc = [out["msp_reject"]["by_window"][str(w)]["accepted_known_accuracy"] for w in WINDOWS]
ax.plot(WINDOWS, msp_acc, "s--", label="MSP on accepted known runs")
ax.set_xlabel("Window end time (s)")
ax.set_ylabel("Accuracy")
ax.set_title("Closed-set vs selective MSP")
ax.legend()
fig.tight_layout()
fig.savefig(os.path.join(fig_dir, "fig3_accuracy_tradeoff.png"), dpi=150)
plt.close(fig)

fig, ax = plt.subplots(figsize=(6, 4))
au_m = [out["open_set_scores"]["by_window"][str(w)]["mahalanobis"]["auroc"] for w in WINDOWS]
au_e = [out["open_set_scores"]["by_window"][str(w)]["energy"]["auroc"] for w in WINDOWS]
ax.plot(WINDOWS, au_m, "o-", label="Mahalanobis AUROC")
ax.plot(WINDOWS, au_e, "s--", label="Energy AUROC")
ax.axhline(0.5, color="gray", ls=":", lw=1)
ax.set_xlabel("Window end time (s)")
ax.set_ylabel("Mean AUROC (unknown vs known)")
ax.legend()
fig.tight_layout()
fig.savefig(os.path.join(fig_dir, "fig4_auroc.png"), dpi=150)
plt.close(fig)

fig, ax = plt.subplots(figsize=(6, 4))
kr = [out["msp_reject"]["by_window"][str(w)]["known_false_reject"] for w in WINDOWS]
ax.plot(WINDOWS, kr, "o-", label="MSP known false-reject")
ax.set_xlabel("Window end time (s)")
ax.set_ylabel("Rate")
ax.set_title("Calibration target ≈ 10% on known validation (keep=0.9)")
ax.legend()
fig.tight_layout()
fig.savefig(os.path.join(fig_dir, "fig5_known_reject.png"), dpi=150)
plt.close(fig)

out["figures"] = [
    "fig1_msp_per_type.png",
    "fig2_detect_vs_window.png",
    "fig3_accuracy_tradeoff.png",
    "fig4_auroc.png",
    "fig5_known_reject.png",
]

os.makedirs(os.path.join(ROOT, "outputs"), exist_ok=True)
dest = os.path.join(ROOT, "outputs", "results.json")
with open(dest, "w", encoding="utf-8") as handle:
    json.dump(out, handle, indent=1)
print("Wrote", dest, flush=True)