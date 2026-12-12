# articles-RiskStrat

Clinical risk stratification with conformal abstention on **full** UCI Diabetes 130-US hospitals.

| Criterion | Evidence |
|---|---|
| Real primary | UCI Diabetes 130 full CSV (first encounter per patient) |
| Outcome (≠ readmitcal) | Emergency admission OR extended stay (≥8d) — **not** 30-day readmission |
| External | UCI Heart Cleveland |
| Splits | Temporal holdout + leave-one-admission-source-out |
| Ops replay | Streaming conformal risk strata with latency/drift/failures |
| **TRL claim** | **TRL5: integrated risk-stratification prototype with conformal abstention validated on real UCI Diabetes 130 (temporal + unit held-out) with external real UCI Heart and operational-replay streaming (public EHR-extract tables; not hospital CDSS deployment)** |

```bash
./scripts/run_all.sh
```
