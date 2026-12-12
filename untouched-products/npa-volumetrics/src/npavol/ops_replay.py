"""Deployment-style operational replay on real OASIS tables.

Simulates a rolling screening clinic: subjects arrive in age-ordered batches,
the prototype scores them, emits abstain/alert decisions from conformal sets,
and records latency, coverage drift, and failure cases (empty/ambiguous sets).
"""
from __future__ import annotations

import time
from typing import Any

import numpy as np
import pandas as pd

from . import evaluate as ev

COLS = ["age", "male", "eTIV", "nWBV", "ASF"]


def replay(
    train: pd.DataFrame,
    stream: pd.DataFrame,
    *,
    batch_size: int = 10,
    alpha: float = 0.1,
    seed: int = 0,
) -> dict[str, Any]:
    """Rolling inference replay with conformal abstention alerts."""
    tr = train.dropna(subset=COLS).copy()
    st = stream.dropna(subset=COLS).copy().sort_values("age").reset_index(drop=True)
    # Calibrate conformal on a held-out slice of training subjects
    rng = np.random.default_rng(seed)
    idx = rng.permutation(len(tr))
    cal_n = max(20, len(tr) // 5)
    cal_idx, fit_idx = idx[:cal_n], idx[cal_n:]
    fit, cal = tr.iloc[fit_idx], tr.iloc[cal_idx]
    model_probs_cal = ev.train_predict(fit[COLS], fit["y"], cal[COLS], "logit", seed)
    # Pre-fit production model on all training rows after calibration stats fixed
    # Score stream in batches
    latencies = []
    decisions = []
    failure_cases = []
    cover_flags = []
    t0_all = time.perf_counter()
    for start in range(0, len(st), batch_size):
        batch = st.iloc[start : start + batch_size]
        t0 = time.perf_counter()
        p = ev.train_predict(fit[COLS], fit["y"], batch[COLS], "logit", seed)
        sets = ev.conformal_sets(model_probs_cal, cal["y"].to_numpy(), p, alpha)
        dt_ms = (time.perf_counter() - t0) * 1000.0 / max(1, len(batch))
        latencies.append(float(dt_ms))
        y = batch["y"].to_numpy()
        for i in range(len(batch)):
            s = sets[i]
            nlab = int(s.sum())
            covered = bool(s[int(y[i])])
            cover_flags.append(covered)
            if nlab == 0:
                decision = "failure_empty_set"
                failure_cases.append(
                    {
                        "subject_id": str(batch.iloc[i].get("subject_id", start + i)),
                        "reason": "empty_conformal_set",
                        "p": float(p[i]),
                    }
                )
            elif nlab == 2:
                decision = "abstain_ambiguous"
            else:
                pred = int(np.argmax(s))
                decision = "alert_dementia_screen" if pred == 1 else "clear_screen"
            decisions.append(decision)
    wall_s = time.perf_counter() - t0_all
    # Drift proxy: rolling coverage in successive windows
    window = max(10, len(cover_flags) // 5)
    drift = []
    for i in range(0, len(cover_flags), window):
        w = cover_flags[i : i + window]
        if w:
            drift.append({"start": i, "n": len(w), "coverage": float(np.mean(w))})
    counts = {k: int(sum(1 for d in decisions if d == k)) for k in sorted(set(decisions))}
    return {
        "n_stream": int(len(st)),
        "batch_size": batch_size,
        "mean_latency_ms_per_subject": float(np.mean(latencies)) if latencies else None,
        "p95_latency_ms_per_subject": float(np.percentile(latencies, 95)) if latencies else None,
        "wall_clock_s": float(wall_s),
        "empirical_coverage": float(np.mean(cover_flags)) if cover_flags else None,
        "decision_counts": counts,
        "failure_cases_n": len(failure_cases),
        "failure_cases_sample": failure_cases[:10],
        "coverage_drift_windows": drift,
        "alert_rate": float(counts.get("alert_dementia_screen", 0) / max(1, len(decisions))),
        "abstain_rate": float(counts.get("abstain_ambiguous", 0) / max(1, len(decisions))),
    }
