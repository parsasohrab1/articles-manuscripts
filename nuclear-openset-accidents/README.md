# Nuclear open-set accident identification (NPPAD)

Reproducible open-set evaluation on the public NPPAD PWR simulator corpus.

```bash
pip install -r requirements.txt
python scripts/run_experiment.py
```

Writes `outputs/results.json` and `figures/fig*.png`. Requires network on first run to download CSV runs via the GitHub API (`gh`).

Maturity level 5 on public data only — not plant or operator field evidence.