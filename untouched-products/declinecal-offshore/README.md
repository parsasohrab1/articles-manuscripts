# articles-declinecal-offshore

Decline-curve production forecasting with split conformal calibration on public Norwegian Continental Shelf monthly field production (SODIR/NOD) and external validation on Equinor Volve daily well production (Zenodo).

**Author:** Mohammad Parsa Sohrabi — **Petro Pala Toos, Tehran, Iran** — oil.ms.sohrabi@gmail.com

## Quick start

```bash
pip install -r requirements.txt
pip install -e .
python3 scripts/run_all.py
python3 -m pytest -q
```

## Data

| Dataset | Source | Role |
|--------|--------|------|
| `data/sodir_field_production_monthly.csv` | [SODIR Factpages CSV export](https://factpages.sodir.no/) | Primary train / LOFO / operational replay |
| `data/volve-production.zip` | [Zenodo 24270845](https://zenodo.org/records/24270845) | Independent external (well-level daily oil) |

Download: `python3 scripts/download_data.py` (reuses `/tmp/shardB-data` when present).

## TRL5 evidence (scoped)

| Claim | Evidence in repo |
|-------|------------------|
| Real public full production history | SODIR CSV (~28k+ rows, 100+ fields); Volve daily parquet (7 wells) |
| Conformal calibrated decline forecasts | `src/declinecal/model.py`; coverage in `results/results.json` |
| Leave-one-field-out generalization | `lofo_sodir` metrics |
| Independent external dataset | `external_volve` on Zenodo Volve wells |
| Operational rolling replay | `operational_monthly_replay` latency/drift/failure counts |
| Alerts on coverage / decline acceleration | `alerts` summary in `results/results.json` |
| Reproducible one-command run | `scripts/run_all.py` |
| Unit tests | `tests/` |

**TRL5 statement:** System demonstrated on representative real offshore production data with held-out field generalization, external Volve validation, and monthly operational replay with decision alerts. Not demonstrated: live proprietary field SCADA integration or regulator-submitted production reporting automation.

## Layout

- `src/declinecal/` — ingest, model, evaluation, operational replay, alerts
- `results/results.json` — metrics after `run_all.py`
- `figures/` — example conformal decline plot