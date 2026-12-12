"""Decision outputs when conformal coverage or decline dynamics breach thresholds."""
from __future__ import annotations

from dataclasses import dataclass, asdict
from typing import Any

import numpy as np

from declinecal.model import DeclineConformalModel


@dataclass
class Alert:
    unit: str
    kind: str
    message: str
    severity: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def evaluate_unit(
    unit: str,
    t: np.ndarray,
    y: np.ndarray,
    model: DeclineConformalModel,
    target_coverage: float = 0.85,
    d_baseline: float | None = None,
) -> list[Alert]:
    alerts: list[Alert] = []
    lo, hi = model.interval(t)
    cov = float(np.mean((y >= lo) & (y <= hi)))
    if cov < target_coverage:
        alerts.append(
            Alert(
                unit=unit,
                kind="coverage_breach",
                message=f"empirical coverage {cov:.3f} below target {target_coverage:.2f}",
                severity="high",
            )
        )
    if d_baseline is not None and model.decline_rate_alert(d_baseline, factor=1.4):
        alerts.append(
            Alert(
                unit=unit,
                kind="decline_acceleration",
                message=f"decline rate d={model.d:.4f} exceeds baseline {d_baseline:.4f}",
                severity="medium",
            )
        )
    return alerts


def summarize_alerts(alerts: list[Alert]) -> dict[str, Any]:
    by_kind: dict[str, int] = {}
    for a in alerts:
        by_kind[a.kind] = by_kind.get(a.kind, 0) + 1
    return {"count": len(alerts), "by_kind": by_kind, "samples": [a.to_dict() for a in alerts[:10]]}