#!/usr/bin/env python3
"""One-command TRL5 validation pipeline for SensorQC."""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from sensorqc.alerts import export_alert_stream  # noqa: E402
from sensorqc.config import RESULTS  # noqa: E402
from sensorqc.download import download_all  # noqa: E402
from sensorqc.evaluate import run_all_evaluations, write_results  # noqa: E402
from sensorqc.figures import plot_site_timeseries  # noqa: E402
from sensorqc.ingest import load_all_sites, save_processed  # noqa: E402
from sensorqc.operational import run_operational  # noqa: E402


def main() -> int:
    RESULTS.mkdir(parents=True, exist_ok=True)
    download_all()
    panel = load_all_sites()
    save_processed(panel)
    metrics = run_all_evaluations(panel)
    operational = run_operational(panel)
    export_alert_stream(panel)
    plot_site_timeseries(panel)
    metrics["operational_replay"] = operational
    metrics["trl"] = {
        "level": 5,
        "statement": (
            "Relevant environment (USGS NWIS operational DV records, 2019–2024, four sites): "
            "multivariate QC/drift detector trained on primary sites, validated with temporal hold-out, "
            "leave-one-site-out, and independent external site 09380000; rolling replay reports latency "
            "and alert emissions. Evaluation uses weak labels (extreme multivariate residuals); USGS daily qualifiers "
            "were mostly approved-only in this extract — not ground-truth fault labels."
        ),
    }
    write_results(metrics, RESULTS / "results.json")
    print(json.dumps({"status": "ok", "results": str(RESULTS / "results.json")}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())