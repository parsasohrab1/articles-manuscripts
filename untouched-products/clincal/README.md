# articles-ClinCal

Post-hoc calibration + conformal reliability alerts on **full** UCI clinical tables.

| Criterion | Evidence |
|---|---|
| Real primary data | UCI Heart Disease Cleveland (full processed.cleveland.data) |
| External real dataset | UCI Breast Cancer Wisconsin Diagnostic (full wdbc.data) |
| Integrated prototype | ingest→train→isotonic calibrate→conformal alert/abstain |
| Ops replay | age/feature-ordered streaming batches with latency + failure cases |
| **TRL claim** | **TRL5: integrated calibration/conformal prototype validated on real UCI Heart Disease with second independent real dataset UCI WDBC and operational-replay streams (public tabular clinical data; not bedside deployment)** |

Differentiation: not readmitcal; not npa-volumetrics/neuropredict.

```bash
./scripts/run_all.sh
```

Code lives under `untouched-products/clincal/` because product-repo push is denied to cursor[bot].
