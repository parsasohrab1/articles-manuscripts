from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest

from sensorqc.config import DRIFT_WINDOW, ISOLATION_CONTAMINATION, Z_DRIFT_THRESHOLD
from sensorqc.features import add_rolling_features, feature_matrix, impute_train_medians


@dataclass
class QCModelBundle:
    isolation_forest: IsolationForest
    feature_cols: list[str]
    train_medians: pd.Series
    site_baselines: dict[str, dict[str, float]]


def fit_qc_model(train_df: pd.DataFrame, random_state: int = 42) -> QCModelBundle:
    train_feat = add_rolling_features(train_df)
    X, cols = feature_matrix(train_feat)
    X_fit = X.fillna(X.median(numeric_only=True))
    if len(X_fit) < 20:
        raise ValueError("insufficient training rows for QC model")
    iso = IsolationForest(
        n_estimators=200,
        contamination=ISOLATION_CONTAMINATION,
        random_state=random_state,
        n_jobs=-1,
    )
    iso.fit(X_fit)

    site_baselines: dict[str, dict[str, float]] = {}
    for site, g in train_feat.groupby("site"):
        resid_cols = [c for c in g.columns if c.endswith("_resid")]
        site_baselines[site] = {c: float(g[c].median()) for c in resid_cols if g[c].notna().any()}

    return QCModelBundle(
        isolation_forest=iso,
        feature_cols=cols,
        train_medians=X_fit.median(),
        site_baselines=site_baselines,
    )


def predict_scores(bundle: QCModelBundle, df: pd.DataFrame) -> pd.DataFrame:
    feat = add_rolling_features(df)
    X, _ = feature_matrix(feat)
    for c in bundle.feature_cols:
        if c not in X.columns:
            X[c] = np.nan
    X = X[bundle.feature_cols]
    X = X.fillna(bundle.train_medians)
    scores = bundle.isolation_forest.decision_function(X)
    flags_iso = bundle.isolation_forest.predict(X) == -1
    out = feat[["site", "date", "qualifier"]].copy()
    out["iso_score"] = scores
    out["iso_flag"] = flags_iso

    drift_flags = []
    for site, g in feat.groupby("site", sort=False):
        resid_cols = [c for c in g.columns if c.endswith("_resid")]
        roll = g[resid_cols].rolling(DRIFT_WINDOW, min_periods=max(5, DRIFT_WINDOW // 3)).mean()
        z = roll / (g[resid_cols].rolling(DRIFT_WINDOW, min_periods=5).std().replace(0, np.nan))
        drift = (z.abs() > Z_DRIFT_THRESHOLD).any(axis=1)
        drift_flags.append(drift)
    out["drift_flag"] = pd.concat(drift_flags).sort_index()
    out["qc_alert"] = out["iso_flag"] | out["drift_flag"]
    return out


def temporal_split(df: pd.DataFrame, test_frac: float) -> tuple[pd.DataFrame, pd.DataFrame]:
    trains, tests = [], []
    for site, g in df.groupby("site"):
        g = g.sort_values("date")
        n = len(g)
        cut = int(n * (1 - test_frac))
        cut = max(cut, 1)
        trains.append(g.iloc[:cut])
        tests.append(g.iloc[cut:])
    return pd.concat(trains), pd.concat(tests)