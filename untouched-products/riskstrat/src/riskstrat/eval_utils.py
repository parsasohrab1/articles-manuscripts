"""Shared eval helpers."""
from __future__ import annotations
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.metrics import roc_auc_score, brier_score_loss, accuracy_score
from sklearn.model_selection import StratifiedKFold, train_test_split
from sklearn.calibration import CalibratedClassifierCV
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


def make_model(kind="logit", seed=0):
    if kind == "rf":
        return RandomForestClassifier(n_estimators=200, min_samples_leaf=3, random_state=seed)
    if kind == "gb":
        return GradientBoostingClassifier(random_state=seed)
    return make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000))


def cv_proba(X, y, kind="logit", n_splits=5, seed=0):
    X, y = np.asarray(X, float), np.asarray(y)
    oof = np.zeros(len(y))
    for tr, te in StratifiedKFold(n_splits=n_splits, shuffle=True, random_state=seed).split(X, y):
        m = make_model(kind, seed).fit(X[tr], y[tr])
        oof[te] = m.predict_proba(X[te])[:, 1]
    return oof


def auc_ci(y, p, n_boot=1000, seed=0):
    rng = np.random.default_rng(seed)
    y, p = np.asarray(y), np.asarray(p)
    base = float(roc_auc_score(y, p))
    vals = []
    for _ in range(n_boot):
        i = rng.integers(0, len(y), len(y))
        if len(np.unique(y[i])) == 2:
            vals.append(roc_auc_score(y[i], p[i]))
    return base, float(np.percentile(vals, 2.5)), float(np.percentile(vals, 97.5))


def ece(y, p, bins=10):
    y, p = np.asarray(y, float), np.asarray(p, float)
    edges = np.linspace(0, 1, bins + 1)
    idx = np.clip(np.digitize(p, edges[1:-1]), 0, bins - 1)
    return float(sum((idx == b).mean() * abs(y[idx == b].mean() - p[idx == b].mean()) for b in range(bins) if (idx == b).any()))


def conformal_sets(p_cal, y_cal, p_te, alpha=0.1):
    p_cal, y_cal, p_te = np.asarray(p_cal, float), np.asarray(y_cal), np.asarray(p_te, float)
    s = np.sort(1 - np.where(y_cal == 1, p_cal, 1 - p_cal))
    n = len(s)
    q = s[min(int(np.ceil((n + 1) * (1 - alpha))), n) - 1]
    return np.c_[p_te <= q + 1e-12, 1 - p_te <= q + 1e-12]


def set_coverage(sets, y):
    y = np.asarray(y)
    return float(sets[np.arange(len(y)), y].mean())


def train_predict(Xtr, ytr, Xte, kind="logit", seed=0):
    m = make_model(kind, seed).fit(np.asarray(Xtr, float), np.asarray(ytr))
    return m.predict_proba(np.asarray(Xte, float))[:, 1]


def calibrate_proba(Xtr, ytr, Xte, method="isotonic", seed=0):
    base = make_model("logit", seed)
    # sklearn >=1.6 uses estimator=; older uses base_estimator=
    try:
        cal = CalibratedClassifierCV(estimator=base, method=method, cv=3)
    except TypeError:
        cal = CalibratedClassifierCV(base_estimator=base, method=method, cv=3)
    cal.fit(np.asarray(Xtr, float), np.asarray(ytr))
    return cal.predict_proba(np.asarray(Xte, float))[:, 1]
