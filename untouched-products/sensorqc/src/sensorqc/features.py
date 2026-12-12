from __future__ import annotations

import numpy as np
import pandas as pd

from sensorqc.config import PARAMETERS, ROLLING_DAYS


VALUE_COLS = list(PARAMETERS.values())


def add_rolling_features(df: pd.DataFrame, window: int = ROLLING_DAYS) -> pd.DataFrame:
    out = df.sort_values(["site", "date"]).copy()
    for site, g in out.groupby("site", sort=False):
        idx = g.index
        for col in VALUE_COLS:
            if col not in out.columns:
                continue
            s = g[col]
            med = s.rolling(window, min_periods=max(3, window // 3)).median()
            mad = (s - med).abs().rolling(window, min_periods=max(3, window // 3)).median()
            out.loc[idx, f"{col}_resid"] = s - med
            out.loc[idx, f"{col}_robust_z"] = (s - med) / (1.4826 * mad.replace(0, np.nan))
            out.loc[idx, f"{col}_d1"] = s.diff()
    feat_cols = [c for c in out.columns if any(c.endswith(suf) for suf in ("_resid", "_robust_z", "_d1"))]
    out[feat_cols] = out[feat_cols].replace([np.inf, -np.inf], np.nan)
    return out


def feature_matrix(df: pd.DataFrame) -> tuple[pd.DataFrame, list[str]]:
    cols = [c for c in df.columns if c.endswith("_robust_z") or c.endswith("_d1")]
    cols = sorted(c for c in cols if c in df.columns)
    X = df[cols].copy()
    return X, cols


def impute_train_medians(X_train: pd.DataFrame, X_other: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    med = X_train.median(numeric_only=True)
    return X_train.fillna(med), X_other.fillna(med)