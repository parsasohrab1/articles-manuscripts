"""Figures from results.json and the cross-validated predictions."""
from __future__ import annotations

import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from sklearn.metrics import roc_curve

B, O, G = "#1f6f8b", "#c2703d", "#999999"


def _s(fig, o, n):
    fig.tight_layout()
    fig.savefig(os.path.join(o, n + ".png"), dpi=130)
    plt.close(fig)


def make_all(res: dict, ctx: dict, outdir: str) -> list[str]:
    os.makedirs(outdir, exist_ok=True)
    d, p = ctx["d"], ctx["p"]
    y = d["y"].to_numpy()
    fig = plt.figure(figsize=(6.4, 3.4))
    ax = fig.gca()
    ax.hist([d.loc[d.y == 0, "age"], d.loc[d.y == 1, "age"]], bins=12, label=["CDR 0", "CDR > 0"], color=[B, O])
    ax.set_xlabel("Age (years)")
    ax.set_ylabel("Subjects")
    ax.legend()
    ax.set_title("OASIS-1 subjects with a CDR score", fontsize=10)
    _s(fig, outdir, "f1")
    fig = plt.figure(figsize=(6.4, 3.4))
    ax = fig.gca()
    ax.scatter(d.loc[d.y == 0, "age"], d.loc[d.y == 0, "nWBV"], s=14, color=B, label="CDR 0")
    ax.scatter(d.loc[d.y == 1, "age"], d.loc[d.y == 1, "nWBV"], s=14, color=O, label="CDR > 0")
    ax.set_xlabel("Age (years)")
    ax.set_ylabel("Normalised whole-brain volume")
    ax.legend()
    ax.set_title("Brain volume falls with age in both groups", fontsize=10)
    _s(fig, outdir, "f2")
    names = ["age", "age+sex", "nWBV", "eTIV+nWBV+ASF", "age+sex+volumes"]
    fig = plt.figure(figsize=(6.4, 3.6))
    ax = fig.gca()
    for j, kind, c in [(0, "logit", B), (1, "rf", O)]:
        a = [res["models"][f"{n}|{kind}"]["auc"] for n in names]
        e = [
            [a[i] - res["models"][f"{n}|{kind}"]["ci"][0] for i, n in enumerate(names)],
            [res["models"][f"{n}|{kind}"]["ci"][1] - a[i] for i, n in enumerate(names)],
        ]
        ax.bar(
            np.arange(len(names)) + j * 0.38,
            a,
            0.36,
            yerr=e,
            capsize=3,
            color=c,
            label="Logistic" if kind == "logit" else "Random forest",
        )
    ax.axhline(0.5, color="k", ls=":", lw=0.8)
    ax.set_xticks(np.arange(len(names)) + 0.19)
    ax.set_xticklabels([n.replace("+", "+\n") for n in names], fontsize=8)
    ax.set_ylim(0.4, 1)
    ax.set_ylabel("Cross-validated AUC (95% interval)")
    ax.legend(fontsize=8)
    ax.set_title("Which inputs separate CDR > 0 from CDR 0 (OASIS-1)", fontsize=10)
    _s(fig, outdir, "f3")
    fig = plt.figure(figsize=(5.6, 3.6))
    ax = fig.gca()
    for n, c in [("age+sex", G), ("age+sex+volumes", B)]:
        idx, pp = ctx["oof"][f"{n}|logit"]
        f, t, _ = roc_curve(d.loc[idx, "y"], pp)
        ax.plot(f, t, color=c, label=n)
    ax.plot([0, 1], [0, 1], "k:", lw=0.8)
    ax.set_xlabel("False positive rate")
    ax.set_ylabel("True positive rate")
    ax.legend()
    ax.set_title("ROC of age and sex with and without volumes", fontsize=10)
    _s(fig, outdir, "f4")
    fig = plt.figure(figsize=(5.2, 3.6))
    ax = fig.gca()
    r = np.array(res["reliability"])
    ax.plot(r[:, 0], r[:, 1], "o-", color=B)
    ax.plot([0, 1], [0, 1], "k:", lw=0.8)
    ax.set_xlabel("Mean predicted probability")
    ax.set_ylabel("Observed share with CDR > 0")
    ax.set_title("Calibration of the age+sex+volumes model", fontsize=10)
    _s(fig, outdir, "f5")
    fig = plt.figure(figsize=(5.6, 3.4))
    ax = fig.gca()
    sg = {
        **{"age " + k: v for k, v in res["subgroup_auc"]["age"].items()},
        **{k: v for k, v in res["subgroup_auc"]["sex"].items()},
    }
    ax.bar(list(sg), [v or 0 for v in sg.values()], color=B)
    ax.set_ylim(0.4, 1)
    ax.set_ylabel("AUC")
    ax.set_title("AUC by age band and sex (OASIS-1)", fontsize=10)
    _s(fig, outdir, "f6")
    fig = plt.figure(figsize=(5.8, 3.4))
    ax = fig.gca()
    c = res["conformal"]
    lab = ["All", "Age <75", "Age 75+", "Female", "Male"]
    val = [
        c["coverage"],
        c["by_age"].get("<75", 0),
        c["by_age"].get("75+", 0),
        c["by_sex"].get("female", 0),
        c["by_sex"].get("male", 0),
    ]
    ax.bar(lab, val, color=B)
    ax.axhline(0.9, color="r", ls="--")
    ax.set_ylim(0.5, 1)
    ax.set_ylabel("Label-set coverage (90% target)")
    ax.set_title("Conformal label sets by subgroup", fontsize=10)
    _s(fig, outdir, "f7")
    # External validation figure when present
    ext = res.get("external_oasis2")
    if ext and ext.get("status") == "ok":
        fig = plt.figure(figsize=(5.8, 3.6))
        ax = fig.gca()
        names_e = ["age+sex", "age+sex+volumes"]
        aucs = [ext["models"][n]["auc"] for n in names_e]
        errs = [
            [a - ext["models"][n]["ci"][0] for a, n in zip(aucs, names_e)],
            [ext["models"][n]["ci"][1] - a for a, n in zip(aucs, names_e)],
        ]
        ax.bar(names_e, aucs, yerr=errs, capsize=4, color=B)
        ax.set_ylim(0.4, 1)
        ax.set_ylabel("AUC on OASIS-2 (first visit)")
        ax.set_title("External validation: train OASIS-1 → test OASIS-2", fontsize=10)
        _s(fig, outdir, "f8")
    return [f"f{i}" for i in range(1, 8)] + (["f8"] if ext and ext.get("status") == "ok" else [])
