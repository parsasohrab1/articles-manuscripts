"""Emit QC alert stream from full fitted model."""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

from sensorqc.config import RESULTS, SITES_PRIMARY
from sensorqc.ingest import load_or_build
from sensorqc.model import fit_qc_model, predict_scores, temporal_split
from sensorqc.config import TEMPORAL_TEST_FRAC


def export_alert_stream(panel: pd.DataFrame | None = None, path: Path | None = None) -> Path:
    panel = panel if panel is not None else load_or_build()
    primary = panel[panel["site"].isin(SITES_PRIMARY)]
    train, test = temporal_split(primary, TEMPORAL_TEST_FRAC)
    bundle = fit_qc_model(train)
    pred = predict_scores(bundle, test)
    alerts = pred[pred["qc_alert"]][["site", "date", "iso_flag", "drift_flag", "iso_score"]]
    alerts["date"] = alerts["date"].dt.strftime("%Y-%m-%d")
    records = alerts.to_dict(orient="records")
    path = path or (RESULTS / "qc_alerts.jsonl")
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        for r in records:
            f.write(json.dumps(r) + "\n")
    return path