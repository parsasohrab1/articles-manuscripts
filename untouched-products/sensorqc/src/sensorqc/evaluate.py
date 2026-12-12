from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

from sensorqc.config import SITES_EXTERNAL, SITES_PRIMARY, TEMPORAL_TEST_FRAC
from sensorqc.features import add_rolling_features
from sensorqc.ingest import flag_suspect_qualifiers, load_or_build
from sensorqc.model import fit_qc_model, predict_scores, temporal_split


def flag_extreme_residuals(train: pd.DataFrame, test: pd.DataFrame, z_cut: float = 4.0) -> pd.Series:
    """Hold-out weak labels: test-day robust residuals vs training medians/MAD."""
    tr = add_rolling_features(train)
    te = add_rolling_features(test)
    z_cols = [c for c in te.columns if c.endswith("_robust_z")]
    train_med = tr[z_cols].median()
    flags = []
    for _, row in te.iterrows():
        zs = (row[z_cols] - train_med).abs()
        flags.append(bool((zs > z_cut).any()))
    return pd.Series(flags, index=te.index)


def _binary_metrics(y_true: np.ndarray, y_pred: np.ndarray) -> dict[str, float]:
    y_true = y_true.astype(bool)
    y_pred = y_pred.astype(bool)
    tp = int((y_true & y_pred).sum())
    fp = int((~y_true & y_pred).sum())
    fn = int((y_true & ~y_pred).sum())
    tn = int((~y_true & ~y_pred).sum())
    prec = tp / (tp + fp) if (tp + fp) else 0.0
    rec = tp / (tp + fn) if (tp + fn) else 0.0
    f1 = 2 * prec * rec / (prec + rec) if (prec + rec) else 0.0
    return {
        "precision": float(prec),
        "recall": float(rec),
        "f1": float(f1),
        "tp": tp,
        "fp": fp,
        "fn": fn,
        "tn": tn,
        "alert_rate": float(y_pred.mean()) if len(y_pred) else 0.0,
    }


def evaluate_temporal_holdout(panel: pd.DataFrame) -> dict:
    primary = panel[panel["site"].isin(SITES_PRIMARY)].copy()
    train, test = temporal_split(primary, TEMPORAL_TEST_FRAC)
    bundle = fit_qc_model(train)
    pred = predict_scores(bundle, test)
    weak_q = flag_suspect_qualifiers(test).reindex(pred.index, fill_value=False)
    weak_jump = flag_extreme_residuals(train, test).reindex(pred.index, fill_value=False)
    weak = weak_q | weak_jump
    m_q = _binary_metrics(weak.values, pred["qc_alert"].values)
    return {
        "split": "temporal_holdout_primary_sites",
        "n_train": int(len(train)),
        "n_test": int(len(test)),
        "weak_label_metrics": m_q,
        "qualifier_positive_rate": float(weak_q.mean()),
        "extreme_residual_positive_rate": float(weak_jump.mean()),
        "alert_count_test": int(pred["qc_alert"].sum()),
    }


def evaluate_leave_one_site_out(panel: pd.DataFrame) -> dict:
    primary = panel[panel["site"].isin(SITES_PRIMARY)].copy()
    per_site = {}
    for held in SITES_PRIMARY:
        train = primary[primary["site"] != held]
        test = primary[primary["site"] == held]
        if len(test) < 30:
            continue
        bundle = fit_qc_model(train)
        pred = predict_scores(bundle, test)
        weak = (
            flag_suspect_qualifiers(test)
            | flag_extreme_residuals(train, test)
        ).reindex(pred.index, fill_value=False)
        per_site[held] = _binary_metrics(weak.values, pred["qc_alert"].values)
    return {"split": "leave_one_site_out", "sites": per_site}


def evaluate_external_site(panel: pd.DataFrame) -> dict:
    train = panel[panel["site"].isin(SITES_PRIMARY)].copy()
    test = panel[panel["site"].isin(SITES_EXTERNAL)].copy()
    if test.empty:
        return {"split": "external_site", "error": "no external data"}
    bundle = fit_qc_model(train)
    pred = predict_scores(bundle, test)
    weak = (
        flag_suspect_qualifiers(test) | flag_extreme_residuals(train, test)
    ).reindex(pred.index, fill_value=False)
    m = _binary_metrics(weak.values, pred["qc_alert"].values)
    return {
        "split": "external_independent_site",
        "external_sites": SITES_EXTERNAL,
        "n_train": int(len(train)),
        "n_test": int(len(test)),
        "weak_label_metrics": m,
        "alert_count_test": int(pred["qc_alert"].sum()),
    }


def run_all_evaluations(panel: pd.DataFrame | None = None) -> dict:
    panel = panel if panel is not None else load_or_build()
    return {
        "temporal_holdout": evaluate_temporal_holdout(panel),
        "leave_one_site_out": evaluate_leave_one_site_out(panel),
        "external_validation": evaluate_external_site(panel),
        "data_summary": {
            "sites": sorted(panel["site"].unique().tolist()),
            "date_min": str(panel["date"].min().date()),
            "date_max": str(panel["date"].max().date()),
            "n_rows": int(len(panel)),
        },
    }


def write_results(metrics: dict, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(metrics, indent=2), encoding="utf-8")