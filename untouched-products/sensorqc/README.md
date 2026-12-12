
**TRL5:** TRL5 — Relevant environment (USGS NWIS operational DV records, 2019–2024, four sites): multivariate QC/drift detector trained on primary sites, validated with temporal hold-out, leave-one-site-out, and independent external site 09380000; rolling replay reports latency and alert emissions. Evaluation uses weak labels (extreme multivariate residuals); USGS daily qualifiers were mostly approved-only in this extract — not ground-truth fault labels.

# articles-SensorQC

Water-quality **sensor QC** and **drift alarms** on USGS NWIS daily values (DV) for temperature, dissolved oxygen, specific conductance, and turbidity.

**Author:** Mohammad Parsa Sohrabi  
**Affiliation:** Petro Pala Toos, Tehran, Iran (energy / environmental sensing)

## Quick start

```bash
python3 -m pip install -r environment.lock
pip install -e .
python3 scripts/run_all.py
python3 -m pytest -q
```

## Data (real, public)

| Source | Sites | Period | Parameters |
|--------|-------|--------|------------|
| [USGS NWIS DV](https://waterservices.usgs.gov/nwis/dv/) | 14211720, 01651800, 07374000 (train/val); **09380000** (external) | 2019-01-01 – 2024-12-31 | 00010, 00300, 00095, 63680 |

Download: `python3 scripts/download_data.py`

## Pipeline

| Step | Module |
|------|--------|
| Ingest | `src/sensorqc/ingest.py` |
| Features + IsolationForest + drift | `src/sensorqc/model.py` |
| Temporal hold-out, LOSO, external site | `src/sensorqc/evaluate.py` |
| QC alert JSONL | `src/sensorqc/alerts.py` |
| Rolling replay (latency / failures) | `src/sensorqc/operational.py` |

Outputs: `results/results.json`, `results/qc_alerts.jsonl`, `results/operational_replay.json`, `figures/`.

## TRL 5 scope (honest)

**Claim:** TRL **5** — integrated QC stack exercised on **operational USGS NWIS DV records** (not synthetic series), with temporal generalisation, site generalisation, independent external site, and rolling replay instrumentation.

**Not claimed:** Certified USGS fault labels, regulatory sign-off, or deployment on agency telemetry buses.

| Evidence block | Status |
|----------------|--------|
| Relevant environment (NWIS DV, multi-year, multi-site) | ✅ |
| Download + preprocess reproducible | ✅ `scripts/download_data.py` |
| Model train/infer + alerts | ✅ |
| Temporal hold-out | ✅ |
| Leave-one-site-out | ✅ |
| Second independent site (09380000) | ✅ |
| Operational rolling replay + latency | ✅ (see `replay_failures` when windows are sparse) |
| Unit tests + one-command run | ✅ |
| Weak-label QC metrics | ⚠️ Daily DV mostly `A` qualifiers; metrics use **extreme residual** weak labels — not ground-truth faults |

See `results/results.json` for numeric metrics after `run_all`.