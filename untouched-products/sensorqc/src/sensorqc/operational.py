"""Rolling operational replay with latency and drift reporting."""

from __future__ import annotations

import json
import time
from pathlib import Path

import pandas as pd

from sensorqc.config import RESULTS, ROLLING_DAYS, SITES_PRIMARY
from sensorqc.ingest import load_or_build
from sensorqc.model import fit_qc_model, predict_scores


def rolling_replay(panel: pd.DataFrame, window_days: int = ROLLING_DAYS) -> dict:
    primary = panel[panel["site"].isin(SITES_PRIMARY)].sort_values(["site", "date"])
    latencies_ms: list[float] = []
    alerts: list[dict] = []
    drift_events = 0
    failures = 0

    for site, g in primary.groupby("site"):
        g = g.sort_values("date").reset_index(drop=True)
        if len(g) < window_days + 5:
            continue
        step = max(7, window_days)
        for end in range(window_days, len(g), step):
            t0 = time.perf_counter()
            train = g.iloc[max(0, end - window_days * 4) : end]
            point = g.iloc[end : end + 1]
            try:
                bundle = fit_qc_model(train)
                pred = predict_scores(bundle, point)
            except Exception:
                failures += 1
                continue
            latencies_ms.append((time.perf_counter() - t0) * 1000)
            row = pred.iloc[0]
            if row["qc_alert"]:
                alerts.append(
                    {
                        "site": site,
                        "date": str(row["date"].date()),
                        "iso_flag": bool(row["iso_flag"]),
                        "drift_flag": bool(row["drift_flag"]),
                        "iso_score": float(row["iso_score"]),
                    }
                )
            if row["drift_flag"]:
                drift_events += 1

    lat = pd.Series(latencies_ms)
    return {
        "replay_windows": int(len(latencies_ms)),
        "alerts_emitted": len(alerts),
        "drift_events": drift_events,
        "replay_failures": failures,
        "latency_ms": {
            "p50": float(lat.median()) if len(lat) else None,
            "p95": float(lat.quantile(0.95)) if len(lat) else None,
            "mean": float(lat.mean()) if len(lat) else None,
        },
        "sample_alerts": alerts[:25],
    }


def run_operational(panel: pd.DataFrame | None = None, out_path: Path | None = None) -> dict:
    panel = panel if panel is not None else load_or_build()
    report = rolling_replay(panel)
    out_path = out_path or (RESULTS / "operational_replay.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    return report