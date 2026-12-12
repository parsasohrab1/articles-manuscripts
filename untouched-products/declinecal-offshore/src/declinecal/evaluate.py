"""Held-out field (LOFO) and external Volve validation."""
from __future__ import annotations

import numpy as np

from declinecal.model import DeclineConformalModel


def coverage(y: np.ndarray, lo: np.ndarray, hi: np.ndarray) -> float:
    inside = (y >= lo) & (y <= hi)
    return float(np.mean(inside)) if len(y) else float("nan")


def mae(y: np.ndarray, pred: np.ndarray) -> float:
    return float(np.mean(np.abs(y - pred))) if len(y) else float("nan")


def _temporal_splits(n: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    cal_n = max(2, int(0.2 * n))
    test_n = max(2, int(0.2 * n))
    train_end = n - cal_n - test_n
    if train_end < 6:
        train_end = max(6, n - cal_n - 1)
        test_n = max(1, n - cal_n - train_end)
    train_idx = np.arange(0, train_end)
    cal_idx = np.arange(train_end, train_end + cal_n)
    test_idx = np.arange(train_end + cal_n, min(n, train_end + cal_n + test_n))
    return train_idx, cal_idx, test_idx


def _fit_with_external_quantile(
    t: np.ndarray, y: np.ndarray, train_idx: np.ndarray, cal_idx: np.ndarray, q_margin: float, alpha: float
) -> DeclineConformalModel | None:
    from scipy.optimize import curve_fit
    from declinecal.model import exp_decline

    t_tr, y_tr = t[train_idx], y[train_idx]
    try:
        (q0, d), _ = curve_fit(
            exp_decline,
            t_tr,
            y_tr,
            p0=(max(float(y_tr[0]), 1e-6), 0.01),
            bounds=([1e-9, 1e-6], [np.inf, 5.0]),
            maxfev=20_000,
        )
    except (ValueError, RuntimeError):
        return None
    return DeclineConformalModel(
        q0=float(q0), d=float(d), residual_quantile=float(q_margin), alpha=alpha
    )


def lofo_eval(series: dict[str, tuple[np.ndarray, np.ndarray, np.ndarray]], alpha: float = 0.1) -> dict:
    fields = sorted(series.keys())
    per_field: list[dict] = []
    covs, maes = [], []
    for held in fields:
        others = [f for f in fields if f != held]
        pooled_res: list[float] = []
        for f in others:
            t, y, _ = series[f]
            tr, cal, _ = _temporal_splits(len(t))
            if len(tr) < 6 or len(cal) < 2:
                continue
            m = _fit_with_external_quantile(t, y, tr, cal, q_margin=0.0, alpha=alpha)
            if m is None:
                continue
            cal_pred = m.predict(t[cal])
            pooled_res.extend(np.abs(y[cal] - cal_pred).tolist())
        if len(pooled_res) < 10:
            continue
        q_margin = float(np.quantile(pooled_res, 1.0 - alpha))
        t_ht, y_ht, _ = series[held]
        tr, cal, te = _temporal_splits(len(t_ht))
        if len(te) < 1:
            continue
        model = _fit_with_external_quantile(t_ht, y_ht, tr, cal, q_margin=q_margin, alpha=alpha)
        if model is None:
            continue
        lo, hi = model.interval(t_ht[te])
        pred = model.predict(t_ht[te])
        c = coverage(y_ht[te], lo, hi)
        per_field.append({"field": held, "coverage": c, "mae": mae(y_ht[te], pred), "decline_d": model.d})
        covs.append(c)
        maes.append(mae(y_ht[te], pred))
    return {
        "n_fields": len(per_field),
        "mean_coverage": float(np.nanmean(covs)) if covs else float("nan"),
        "mean_mae": float(np.nanmean(maes)) if maes else float("nan"),
        "per_field": per_field[:20],
    }


def external_volve_eval(
    series: dict[str, tuple[np.ndarray, np.ndarray, np.ndarray]], alpha: float = 0.1
) -> dict:
    rows = []
    covs, maes = [], []
    for well, (t, y, _) in series.items():
        n = len(t)
        cal_n = max(3, int(0.2 * n))
        cal_idx = np.arange(n - cal_n, n)
        try:
            model = DeclineConformalModel.fit(t, y, cal_idx, alpha=alpha)
        except ValueError:
            continue
        test_idx = np.arange(0, n - cal_n)
        lo, hi = model.interval(t[test_idx])
        pred = model.predict(t[test_idx])
        c = coverage(y[test_idx], lo, hi)
        rows.append({"well": well, "coverage": c, "mae": mae(y[test_idx], pred), "decline_d": model.d})
        covs.append(c)
        maes.append(mae(y[test_idx], pred))
    return {
        "n_wells": len(rows),
        "mean_coverage": float(np.nanmean(covs)) if covs else float("nan"),
        "mean_mae": float(np.nanmean(maes)) if maes else float("nan"),
        "per_well": rows,
    }