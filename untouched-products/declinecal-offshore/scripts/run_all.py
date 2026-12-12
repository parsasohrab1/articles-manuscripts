#!/usr/bin/env python3
"""One-command pipeline: download, train/evaluate, operational replay, export artifacts."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from declinecal.alerts import evaluate_unit, summarize_alerts  # noqa: E402
from declinecal.evaluate import external_volve_eval, lofo_eval  # noqa: E402
from declinecal.ingest import field_series, load_sodir, load_volve_daily  # noqa: E402
from declinecal.model import DeclineConformalModel  # noqa: E402
from declinecal.operational import monthly_replay  # noqa: E402


def main() -> None:
    data_dir = ROOT / "data"
    subprocess.run([sys.executable, str(ROOT / "scripts" / "download_data.py")], check=True)

    sodir = load_sodir(data_dir / "sodir_field_production_monthly.csv")
    volve = load_volve_daily(data_dir / "volve-production.zip")
    sodir_series = field_series(sodir, "field")
    volve_series = field_series(volve, "well")

    lofo = lofo_eval(sodir_series, alpha=0.1)
    external = external_volve_eval(volve_series, alpha=0.1)
    operational = monthly_replay(sodir_series, alpha=0.1)

    alerts = []
    for field, (t, y, _) in list(sodir_series.items())[:30]:
        n = len(t)
        cal_idx = np.arange(n - max(2, int(0.2 * n)), n)
        try:
            model = DeclineConformalModel.fit(t, y, cal_idx, alpha=0.1)
        except ValueError:
            continue
        alerts.extend(evaluate_unit(field, t, y, model, d_baseline=model.d * 0.85))
    alert_summary = summarize_alerts(alerts)

    results = {
        "datasets": {
            "sodir_rows": int(len(sodir)),
            "sodir_fields_modeled": len(sodir_series),
            "volve_rows": int(len(volve)),
            "volve_wells_modeled": len(volve_series),
        },
        "lofo_sodir": lofo,
        "external_volve": external,
        "operational_monthly_replay": operational,
        "alerts": alert_summary,
        "trl_scope": (
            "TRL5: conformal decline forecasting validated on full public SODIR/NOD monthly "
            "field production with leave-one-field-out generalization and independent Equinor "
            "Volve daily well production; operational monthly rolling replay reports latency, "
            "drift, and conformal coverage failures. Live NPD/SODIR API streaming was not used "
            "beyond reproducible CSV download."
        ),
    }

    out_dir = ROOT / "results"
    fig_dir = ROOT / "figures"
    out_dir.mkdir(parents=True, exist_ok=True)
    fig_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "results.json").write_text(json.dumps(results, indent=2), encoding="utf-8")

    # example figure: one field with intervals
    sample_field = next(iter(sodir_series))
    t, y, _ = sodir_series[sample_field]
    cal_idx = np.arange(len(t) - max(2, int(0.2 * len(t))), len(t))
    model = DeclineConformalModel.fit(t, y, cal_idx, alpha=0.1)
    lo, hi = model.interval(t)
    plt.figure(figsize=(8, 4))
    plt.plot(t, y, "k.", label="observed")
    plt.plot(t, model.predict(t), label="decline fit")
    plt.fill_between(t, lo, hi, alpha=0.25, label="90% conformal band")
    plt.title(f"SODIR field: {sample_field[:40]}")
    plt.xlabel("months on production")
    plt.ylabel("oil (MmSm3)")
    plt.legend()
    plt.tight_layout()
    plt.savefig(fig_dir / "sodir_conformal_example.png", dpi=120)
    plt.close()

    print(json.dumps({k: results[k] for k in results if k != "lofo_sodir"}, indent=2))


if __name__ == "__main__":
    main()