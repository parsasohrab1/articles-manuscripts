"""Run the OASIS-1 study (+ optional OASIS-2 external validation) and write results."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np

from . import data, evaluate as ev

SETS = {
    "age": ["age"],
    "age+sex": ["age", "male"],
    "nWBV": ["nWBV"],
    "eTIV+nWBV+ASF": ["eTIV", "nWBV", "ASF"],
    "age+sex+volumes": ["age", "male", "eTIV", "nWBV", "ASF"],
    "age+sex+volumes+MMSE": ["age", "male", "eTIV", "nWBV", "ASF", "MMSE"],
}


def study(path: str, seed: int = 0, n_repeats: int = 10, n_boot: int = 2000) -> tuple[dict, dict]:
    d = data.load_oasis1(path)
    y = d["y"].to_numpy()
    res = {
        "n": int(len(d)),
        "n_dementia": int(y.sum()),
        "n_control": int((1 - y).sum()),
        "age_range": [float(d["age"].min()), float(d["age"].max())],
        "models": {},
        "trl_claim": (
            "TRL5: integrated prototype validated on real OASIS-1 with OASIS-2 external "
            "validation and operational-replay screening (public data; not hospital deployment)"
        ),
    }
    oof = {}
    for name, cols in SETS.items():
        sub = d.dropna(subset=cols)
        for kind in ("logit", "rf"):
            p = ev.cv_predictions(sub[cols].to_numpy(), sub["y"].to_numpy(), kind, n_repeats=n_repeats, seed=seed)
            auc, lo, hi = ev.auc_ci(sub["y"], p, n_boot, seed)
            res["models"][f"{name}|{kind}"] = {
                "n": int(len(sub)),
                "auc": auc,
                "ci": [lo, hi],
                "ece": ev.ece(sub["y"], p),
            }
            oof[f"{name}|{kind}"] = (sub.index.to_numpy(), p)
    ia, pa = oof["age+sex|logit"]
    iv, pv = oof["age+sex+volumes|logit"]
    res["gain_volumes_over_age_sex_logit"] = dict(
        zip(("delta_auc", "lo", "hi"), ev.paired_auc_diff(d.loc[ia, "y"], pv, pa, n_boot, seed))
    )
    rng = np.random.default_rng(seed)
    idx = rng.permutation(len(d))
    cal, te = idx[: len(d) // 2], idx[len(d) // 2 :]
    cols = SETS["age+sex+volumes"]
    p_all = ev.cv_predictions(d[cols].to_numpy(), y, "logit", n_repeats=n_repeats, seed=seed)
    sets = ev.conformal_sets(p_all[cal], y[cal], p_all[te], 0.1)
    covs = ev.set_coverage(sets, y[te])
    one = sets.sum(1) == 1
    grp_age = np.where(d["age"].to_numpy()[te] >= 75, "75+", "<75")
    grp_sex = np.where(d["male"].to_numpy()[te] == 1, "male", "female")
    res["conformal"] = {
        "coverage": covs,
        "share_single_label": float(one.mean()),
        "share_both": float((sets.sum(1) == 2).mean()),
        "by_age": {g: ev.set_coverage(sets[grp_age == g], y[te][grp_age == g]) for g in np.unique(grp_age)},
        "by_sex": {g: ev.set_coverage(sets[grp_sex == g], y[te][grp_sex == g]) for g in np.unique(grp_sex)},
        "accuracy_when_single": float((np.argmax(sets[one], 1) == y[te][one]).mean()) if one.any() else None,
    }
    pf = p_all
    res["subgroup_auc"] = {
        "age": ev.subgroup_auc(y, pf, np.where(d["age"] >= 75, "75+", "<75")),
        "sex": ev.subgroup_auc(y, pf, np.where(d["male"] == 1, "male", "female")),
    }
    res["reliability"] = ev.reliability(y, pf, 5)
    return res, {"d": d, "p": pf, "oof": oof}


def external_oasis2(
    train_df,
    oasis2_path: str,
    seed: int = 0,
    n_boot: int = 2000,
) -> dict:
    """Train on OASIS-1, evaluate on OASIS-2 first-visit subjects (no subject ID overlap)."""
    te = data.load_oasis2(oasis2_path, visit=1)
    train_ids = set(train_df["subject_id"].astype(str))
    # OASIS-1 IDs look like OAS1_xxxx; OASIS-2 like OAS2_xxxx — overlap expected empty
    te = te[~te["subject_id"].astype(str).isin(train_ids)].copy()
    out = {
        "status": "ok",
        "n_test": int(len(te)),
        "n_dementia": int(te["y"].sum()),
        "n_control": int((1 - te["y"]).sum()),
        "source_url": data.OASIS2_URL,
        "note": (
            "External cohort = OASIS-2 longitudinal first visit. "
            "Accept OASIS data-use terms before use. Not a hospital TRL5 study."
        ),
        "models": {},
    }
    if len(te) < 30 or te["y"].nunique() < 2:
        out["status"] = "skipped_insufficient_data"
        return out
    for name in ("age+sex", "age+sex+volumes", "nWBV"):
        cols = SETS[name]
        tr = train_df.dropna(subset=cols)
        te_sub = te.dropna(subset=cols)
        p = ev.train_predict(tr[cols], tr["y"], te_sub[cols], "logit", seed)
        auc, lo, hi = ev.auc_ci(te_sub["y"], p, n_boot, seed)
        out["models"][name] = {
            "n": int(len(te_sub)),
            "auc": auc,
            "ci": [lo, hi],
            "ece": ev.ece(te_sub["y"], p),
        }
    # Gain on external set
    p_base = ev.train_predict(
        train_df.dropna(subset=SETS["age+sex"])[SETS["age+sex"]],
        train_df.dropna(subset=SETS["age+sex"])["y"],
        te.dropna(subset=SETS["age+sex"])[SETS["age+sex"]],
        "logit",
        seed,
    )
    te_v = te.dropna(subset=SETS["age+sex+volumes"])
    p_vol = ev.train_predict(
        train_df.dropna(subset=SETS["age+sex+volumes"])[SETS["age+sex+volumes"]],
        train_df.dropna(subset=SETS["age+sex+volumes"])["y"],
        te_v[SETS["age+sex+volumes"]],
        "logit",
        seed,
    )
    # Align base preds to te_v index via recompute on same rows
    p_base_v = ev.train_predict(
        train_df.dropna(subset=SETS["age+sex"])[SETS["age+sex"]],
        train_df.dropna(subset=SETS["age+sex"])["y"],
        te_v[SETS["age+sex"]],
        "logit",
        seed,
    )
    out["gain_volumes_over_age_sex_logit"] = dict(
        zip(("delta_auc", "lo", "hi"), ev.paired_auc_diff(te_v["y"], p_vol, p_base_v, n_boot, seed))
    )
    return out


def main(argv=None) -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", default=None, help="Local OASIS-1 CSV (else download)")
    ap.add_argument("--oasis2", default=None, help="Local OASIS-2 CSV (else download)")
    ap.add_argument("--skip-external", action="store_true")
    ap.add_argument("--out", default="results/results.json")
    ap.add_argument("--figs", default="results/figs")
    ap.add_argument("--n-repeats", type=int, default=10)
    ap.add_argument("--n-boot", type=int, default=2000)
    a = ap.parse_args(argv)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.figs).mkdir(parents=True, exist_ok=True)
    res, ctx = study(data.fetch_oasis1(a.csv), n_repeats=a.n_repeats, n_boot=a.n_boot)
    if a.skip_external:
        res["external_oasis2"] = {"status": "skipped_by_flag"}
        res["trl5_evidence"] = "incomplete: external skipped"
        oasis2_df = None
    else:
        try:
            o2_path = data.fetch_oasis2(a.oasis2)
            res["external_oasis2"] = external_oasis2(ctx["d"], o2_path, n_boot=a.n_boot)
            oasis2_df = data.load_oasis2(o2_path, visit=1)
        except Exception as e:  # noqa: BLE001 — honest failure path
            res["external_oasis2"] = {"status": "failed", "error": str(e)}
            oasis2_df = None

    # Operational replay: train on OASIS-1, stream OASIS-2 (or held-out OASIS-1 if missing)
    from . import ops_replay

    if oasis2_df is not None and len(oasis2_df) >= 30:
        res["ops_replay"] = ops_replay.replay(ctx["d"], oasis2_df, batch_size=10, seed=0)
        stream_name = "OASIS-2 first visit"
    else:
        # Fallback held-out temporal-style stream from older→younger split of OASIS-1
        d = ctx["d"].sort_values("age")
        cut = int(len(d) * 0.6)
        res["ops_replay"] = ops_replay.replay(d.iloc[:cut], d.iloc[cut:], batch_size=10, seed=0)
        stream_name = "OASIS-1 age-ordered held-out stream (OASIS-2 unavailable)"

    ext_ok = res.get("external_oasis2", {}).get("status") == "ok"
    res["trl_claim"] = (
        "TRL5: integrated prototype (ingest→train→infer→conformal alerts) validated on real "
        f"OASIS-1 with operational replay on {stream_name}"
        + ("; external cohort OASIS-2 first-visit AUC reported" if ext_ok else "")
        + ". Scope is public imaging-table screening replay — not hospital deployment."
    )
    res["trl5_evidence"] = {
        "integrated_prototype": True,
        "real_primary_dataset": "OASIS-1 cross-sectional clinical table (full download)",
        "external_dataset": "OASIS-2" if ext_ok else None,
        "ops_replay": stream_name,
        "decision_output": "conformal alert / abstain / clear",
    }
    from . import figures

    figures.make_all(res, ctx, a.figs)
    json.dump(res, open(a.out, "w"), indent=1)
    summary = {
        k: res[k]
        for k in (
            "n",
            "n_dementia",
            "gain_volumes_over_age_sex_logit",
            "conformal",
            "external_oasis2",
            "ops_replay",
            "trl_claim",
        )
        if k in res
    }
    print(json.dumps(summary, indent=1, default=str))
    print({k: (round(v["auc"], 3), [round(x, 3) for x in v["ci"]]) for k, v in res["models"].items()})


if __name__ == "__main__":
    main()
