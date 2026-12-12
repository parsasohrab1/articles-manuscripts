"""Cross-validated scores, bootstrap intervals, calibration error, conformal sets and subgroup metrics."""
from __future__ import annotations

import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import RepeatedStratifiedKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


def make_model(kind: str, seed: int = 0):
    if kind == "rf":
        return RandomForestClassifier(n_estimators=300, min_samples_leaf=3, random_state=seed)
    return make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))


def cv_predictions(X, y, kind="logit", n_splits=5, n_repeats=10, seed=0) -> np.ndarray:
    """Out-of-fold probability, averaged over repeats (subject-level folds: one row per subject)."""
    X, y = np.asarray(X, float), np.asarray(y)
    acc, cnt = np.zeros(len(y)), np.zeros(len(y))
    for tr, te in RepeatedStratifiedKFold(n_splits=n_splits, n_repeats=n_repeats, random_state=seed).split(X, y):
        m = make_model(kind, seed).fit(X[tr], y[tr])
        acc[te] += m.predict_proba(X[te])[:, 1]
        cnt[te] += 1
    return acc / cnt


def auc_ci(y, p, n_boot=2000, seed=0) -> tuple[float, float, float]:
    rng = np.random.default_rng(seed)
    y, p = np.asarray(y), np.asarray(p)
    base = roc_auc_score(y, p)
    v = []
    for _ in range(n_boot):
        i = rng.integers(0, len(y), len(y))
        if len(np.unique(y[i])) == 2:
            v.append(roc_auc_score(y[i], p[i]))
    return float(base), float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))


def paired_auc_diff(y, p1, p2, n_boot=2000, seed=0) -> tuple[float, float, float]:
    """AUC(p1) - AUC(p2) with a paired bootstrap interval over subjects."""
    rng = np.random.default_rng(seed)
    y, p1, p2 = np.asarray(y), np.asarray(p1), np.asarray(p2)
    d = roc_auc_score(y, p1) - roc_auc_score(y, p2)
    v = []
    for _ in range(n_boot):
        i = rng.integers(0, len(y), len(y))
        if len(np.unique(y[i])) == 2:
            v.append(roc_auc_score(y[i], p1[i]) - roc_auc_score(y[i], p2[i]))
    return float(d), float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))


def ece(y, p, bins=10) -> float:
    y, p = np.asarray(y, float), np.asarray(p, float)
    edges = np.linspace(0, 1, bins + 1)
    idx = np.clip(np.digitize(p, edges[1:-1]), 0, bins - 1)
    return float(
        sum(
            (idx == b).mean() * abs(y[idx == b].mean() - p[idx == b].mean())
            for b in range(bins)
            if (idx == b).any()
        )
    )


def reliability(y, p, bins=5):
    y, p = np.asarray(y, float), np.asarray(p, float)
    q = np.quantile(p, np.linspace(0, 1, bins + 1))
    idx = np.clip(np.searchsorted(q[1:-1], p, side="right"), 0, bins - 1)
    return [(float(p[idx == b].mean()), float(y[idx == b].mean())) for b in range(bins) if (idx == b).any()]


def conformal_sets(p_cal, y_cal, p_test, alpha=0.1) -> np.ndarray:
    """Split-conformal label sets for a binary classifier."""
    p_cal, y_cal, p_test = np.asarray(p_cal, float), np.asarray(y_cal), np.asarray(p_test, float)
    s = np.sort(1 - np.where(y_cal == 1, p_cal, 1 - p_cal))
    n = len(s)
    q = s[min(int(np.ceil((n + 1) * (1 - alpha))), n) - 1]
    return np.c_[p_test <= q + 1e-12, 1 - p_test <= q + 1e-12]


def set_coverage(sets, y) -> float:
    y = np.asarray(y)
    return float(sets[np.arange(len(y)), y].mean())


def subgroup_auc(y, p, groups) -> dict:
    y, p, groups = np.asarray(y), np.asarray(p), np.asarray(groups)
    out = {}
    for g in np.unique(groups):
        m = groups == g
        out[str(g)] = float(roc_auc_score(y[m], p[m])) if len(np.unique(y[m])) == 2 else None
    return out


def train_predict(X_tr, y_tr, X_te, kind="logit", seed=0) -> np.ndarray:
    m = make_model(kind, seed).fit(np.asarray(X_tr, float), np.asarray(y_tr))
    return m.predict_proba(np.asarray(X_te, float))[:, 1]
