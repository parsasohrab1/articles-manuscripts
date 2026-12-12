"""Monthly rolling replay with latency, drift, and failure accounting."""
from __future__ import annotations

import time
from typing import Any

import numpy as np

from declinecal.model import DeclineConformalModel


def monthly_replay(
    series: dict[str, tuple[np.ndarray, np.ndarray, np.ndarray]],
    alpha: float = 0.1,
    min_history: int = 18,
) -> dict[str, Any]:
    latencies_ms: list[float] = []
    failures = 0
    coverage_failures = 0
    drift_events = 0
    steps = 0
    coverages: list[float] = []

    for field, (t, y, _) in series.items():
        if len(t) < min_history + 3:
            continue
        d_prev: float | None = None
        for end in range(min_history, len(t)):
            t0 = time.perf_counter()
            t_win, y_win = t[:end], y[:end]
            cal_n = max(2, int(0.2 * len(t_win)))
            cal_idx = np.arange(len(t_win) - cal_n, len(t_win))
            try:
                model = DeclineConformalModel.fit(t_win, y_win, cal_idx, alpha=alpha)
            except (ValueError, RuntimeError):
                failures += 1
                continue
            latencies_ms.append((time.perf_counter() - t0) * 1000.0)
            t_next = np.array([t[end]])
            y_next = np.array([y[end]])
            lo, hi = model.interval(t_next)
            pred = model.predict(t_next)
            c = float((y_next[0] >= lo[0]) and (y_next[0] <= hi[0]))
            coverages.append(c)
            steps += 1
            if c < 1.0:
                coverage_failures += 1
            if d_prev is not None and model.decline_rate_alert(d_prev, factor=1.35):
                drift_events += 1
            d_prev = model.d

    return {
        "replay_steps": steps,
        "mean_latency_ms": float(np.mean(latencies_ms)) if latencies_ms else float("nan"),
        "p95_latency_ms": float(np.percentile(latencies_ms, 95)) if latencies_ms else float("nan"),
        "fit_failures": failures,
        "coverage_alert_count": coverage_failures,
        "decline_acceleration_alerts": drift_events,
        "rolling_coverage": float(np.mean(coverages)) if coverages else float("nan"),
    }