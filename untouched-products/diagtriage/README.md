# articles-DiagTriage

Diagnostic triage / differential ranking on full UCI diagnosis-style tables.

| Criterion | Evidence |
|---|---|
| Real primary | UCI Acute Inflammations (full diagnosis.data) |
| External real | UCI Heart Disease Cleveland |
| Ops replay | age/temp-ordered streaming triage decisions |
| **TRL claim** | **TRL5: integrated diagnostic-triage prototype validated on real UCI Acute Inflammations with external real UCI Heart Disease ranking/replay (public data; not ED deployment)** |

```bash
./scripts/run_all.sh
```
