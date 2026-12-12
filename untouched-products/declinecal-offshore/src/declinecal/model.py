"""Exponential decline fit + split conformal prediction intervals."""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from scipy.optimize import curve_fit


def exp_decline(t: np.ndarray, q0: float, d: float) -> np.ndarray:
    return q0 * np.exp(-d * t)


@dataclass
class DeclineConformalModel:
    q0: float
    d: float
    residual_quantile: float
    alpha: float = 0.1

    def predict(self, t: np.ndarray) -> np.ndarray:
        return exp_decline(np.asarray(t, dtype=float), self.q0, self.d)

    def interval(self, t: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        pred = self.predict(t)
        margin = self.residual_quantile
        return np.maximum(pred - margin, 0.0), pred + margin

    @classmethod
    def fit(
        cls,
        t: np.ndarray,
        y: np.ndarray,
        cal_idx: np.ndarray,
        alpha: float = 0.1,
    ) -> "DeclineConformalModel":
        t = np.asarray(t, dtype=float)
        y = np.asarray(y, dtype=float)
        train_mask = np.ones(len(t), dtype=bool)
        train_mask[cal_idx] = False
        t_tr, y_tr = t[train_mask], y[train_mask]
        t_cal, y_cal = t[cal_idx], y[cal_idx]
        if len(t_tr) < 6:
            raise ValueError("not enough training points")

        p0 = (max(float(y_tr[0]), 1e-6), 0.01)
        bounds = ([1e-9, 1e-6], [np.inf, 5.0])
        (q0, d), _ = curve_fit(exp_decline, t_tr, y_tr, p0=p0, bounds=bounds, maxfev=20_000)

        cal_pred = exp_decline(t_cal, q0, d)
        abs_res = np.abs(y_cal - cal_pred)
        q = float(np.quantile(abs_res, 1.0 - alpha)) if len(abs_res) else 0.0
        return cls(q0=float(q0), d=float(d), residual_quantile=q, alpha=alpha)

    def decline_rate_alert(self, d_prior: float, factor: float = 1.5) -> bool:
        return self.d > d_prior * factor