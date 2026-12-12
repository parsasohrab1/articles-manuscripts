"""Digital-twin drift monitoring on NASA battery ageing cycles."""
from __future__ import annotations
import json, time
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error, mean_squared_error
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

FEATS = ["cycle", "charge_ah", "v_max", "v_min", "duration_s", "coulombic_efficiency"]

def load_cycles(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    df = df.dropna(subset=["discharge_ah_reported"]).copy()
    df["y"] = df["discharge_ah_reported"].astype(float)
    for c in FEATS:
        df[c] = pd.to_numeric(df[c], errors="coerce")
    df = df.dropna(subset=FEATS + ["y"])
    return df

def train_twin(X, y):
    pipe = Pipeline([("scaler", StandardScaler()), ("m", Ridge(alpha=1.0))])
    pipe.fit(X, y)
    return pipe

def conformal_q(y, yhat, alpha=0.1):
    resid = np.abs(y - yhat)
    n = len(resid)
    q_level = min(1.0, np.ceil((n + 1) * (1 - alpha)) / max(n, 1))
    return float(np.quantile(resid, q_level))

def metrics(y, yhat, q):
    lo, hi = yhat - q, yhat + q
    return {
        "n": int(len(y)),
        "mae": float(mean_absolute_error(y, yhat)),
        "rmse": float(mean_squared_error(y, yhat) ** 0.5),
        "interval_coverage": float(np.mean((y >= lo) & (y <= hi))),
        "q": float(q),
    }

def replay(model, g, q, drift_z=3.0):
    X = g[FEATS].to_numpy(); y = g["y"].to_numpy()
    t0 = time.perf_counter()
    yhat = model.predict(X)
    lat = (time.perf_counter() - t0) * 1000 / max(len(y), 1)
    resid = y - yhat
    # twin drift alert when residual exceeds conformal band persistently
    alerts = np.abs(resid) > q
    # rolling drift score
    win = 10
    roll = pd.Series(resid).rolling(win).mean().to_numpy()
    drift_flags = np.zeros(len(y), dtype=bool)
    if np.nanstd(resid[: max(20, len(y)//5)]) > 0:
        base = np.nanstd(resid[: max(20, len(y)//5)])
        drift_flags = np.abs(roll) > drift_z * base
    fail_missed = int(np.any(np.abs(resid[-5:]) > 2 * q) and not np.any(alerts[-10:]))
    return {
        "n_steps": int(len(y)),
        "mean_infer_latency_ms": float(lat),
        "drift_alerts": int(np.nansum(drift_flags)),
        "band_violations": int(np.sum(alerts)),
        "missed_end_drift_failure": fail_missed,
        "end_residual": float(resid[-1]),
    }

def run(root: Path):
    df = load_cycles(root / "data" / "cycles.csv")
    primary_cells = ["B0005", "B0006", "B0007", "B0018"]
    primary = df[df["cell"].isin(primary_cells)].copy()
    external = df[~df["cell"].isin(primary_cells)].copy()
    results = {
        "product": "twindrift",
        "trl_claim": (
            "TRL5 — integrated prototype validated on real NASA PCoE Li-ion ageing cycles "
            "(primary FY08Q4 cells B0005/6/7/18) in a relevant operational-replay environment "
            "(cycle-stream twin residual monitoring with latency/drift/failure-case reporting), "
            "with external validation on independent NASA PCoE cells from other batches. "
            "Not OEM digital-twin plant deployment."
        ),
        "n_primary_rows": int(len(primary)),
        "n_external_rows": int(len(external)),
        "external_cells": sorted(external["cell"].unique().tolist()),
    }
    # leave-one-cell-out on primary
    loco = {}
    for hold in primary_cells:
        tr = primary[primary["cell"] != hold]
        te = primary[primary["cell"] == hold].sort_values("cycle")
        # temporal fit/cal within train cells
        fit_parts, cal_parts = [], []
        for _, g in tr.groupby("cell"):
            g = g.sort_values("cycle")
            cut = int(0.7 * len(g))
            fit_parts.append(g.iloc[:cut]); cal_parts.append(g.iloc[cut:])
        fit = pd.concat(fit_parts); cal = pd.concat(cal_parts)
        model = train_twin(fit[FEATS], fit["y"])
        q = conformal_q(cal["y"].to_numpy(), model.predict(cal[FEATS]))
        yhat = model.predict(te[FEATS])
        loco[hold] = metrics(te["y"].to_numpy(), yhat, q)
        loco[hold]["replay"] = replay(model, te, q)
    results["leave_one_cell_out"] = loco

    # final model on B0005/6/7, hold B0018 temporal + external batches
    tr = primary[primary["cell"].isin(["B0005", "B0006", "B0007"])]
    te = primary[primary["cell"] == "B0018"].sort_values("cycle")
    fit_parts, cal_parts = [], []
    for _, g in tr.groupby("cell"):
        g = g.sort_values("cycle"); cut = int(0.7 * len(g))
        fit_parts.append(g.iloc[:cut]); cal_parts.append(g.iloc[cut:])
    fitdf = pd.concat(fit_parts); caldf = pd.concat(cal_parts)
    model = train_twin(fitdf[FEATS], fitdf["y"])
    q = conformal_q(caldf["y"].to_numpy(), model.predict(caldf[FEATS]))
    results["heldout_B0018"] = metrics(te["y"].to_numpy(), model.predict(te[FEATS]), q)
    results["heldout_B0018"]["replay"] = replay(model, te, q)

    ext_metrics = []
    for cell, g in external.groupby("cell"):
        g = g.sort_values("cycle")
        if len(g) < 20:
            continue
        m = metrics(g["y"].to_numpy(), model.predict(g[FEATS]), q)
        m["cell"] = cell
        m["batch"] = str(g["batch"].iloc[0])
        m["replay"] = replay(model, g, q)
        ext_metrics.append(m)
    results["external_validation"] = {
        "n_cells": len(ext_metrics),
        "macro_mae": float(np.mean([m["mae"] for m in ext_metrics])) if ext_metrics else None,
        "macro_coverage": float(np.mean([m["interval_coverage"] for m in ext_metrics])) if ext_metrics else None,
        "cells": ext_metrics,
    }

    figdir = root / "figures"; figdir.mkdir(exist_ok=True)
    yhat = model.predict(te[FEATS])
    plt.figure(figsize=(8, 4))
    plt.plot(te["cycle"], te["y"], label="measured capacity")
    plt.plot(te["cycle"], yhat, label="twin pred")
    plt.fill_between(te["cycle"], yhat - q, yhat + q, alpha=0.2, label="conformal band")
    plt.xlabel("cycle"); plt.ylabel("discharge Ah"); plt.legend()
    plt.title("TwinDrift replay on B0018")
    plt.tight_layout(); plt.savefig(figdir / "fig_b0018_replay.png", dpi=150); plt.close()

    out = root / "results" / "results.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    return results
