# articles-CalDrift

Next-calibration forecasts and conformal bounds for qubit T1 drift, on the **public** IBM Quantum calibration history
([Hugging Face `phanerozoic/qiskit-calibration-drift`](https://huggingface.co/datasets/phanerozoic/qiskit-calibration-drift), CC-BY-4.0; no IBM account or token needed).

## Run
```bash
pip install -e . pytest pytest-cov huggingface_hub
python -m caldrift.run                 # downloads the 114 MB parquet, writes results/results.json and results/figs/f1..f7.png
python -m caldrift.run --parquet path/to/train-00000-of-00001.parquet
pytest                                 # 18 tests on synthetic data in the public schema, fails below 90% line coverage (now 99.7%)
```

## What it does
- `data.py`: reads only the T1 rows (the full file has 36M rows); converts values stored in **seconds but labelled "us"** (everything below 0.01 is treated as seconds; audit in results.json: converted median 173 us vs native median 168 us); drops failure ceilings, out-of-range values, duplicates.
- `features.py`: last 3 values, median of last 5, time since last event, chip median of the previous 24 h; chronological 60/20/20 split.
- `models.py`: persistence, rolling median, ridge, gradient boosting.
- `conformal.py`: static split, rolling window, per-qubit scaled score, per-qubit quantile (pooled fallback).
- `evaluate.py`, `figures.py`, `run.py`: marginal, per-qubit and per-month coverage; 7 figures.

## Result (run 2026-11-29, 3 Heron processors, 122,187 T1 events, test = last 20% of time)
- Forecast MAE 26-29% of T1 (gradient boosting) vs 35-40% (repeat last value); gain over the rolling median is about 1 point.
- 90% intervals: marginal coverage 0.910-0.920, half-width a factor 1.6-1.7; worst qubit 0.50-0.56; 7-15% of qubits below 85%.
- Rolling window, per-qubit scale and per-qubit quantile do not fix the qubit-level shortfall.

## Limits
Three months of test data; T1 only; the unit correction is an inference checked on medians, not confirmed by the data provider; one seed; torino excluded (retired). Exploratory.
