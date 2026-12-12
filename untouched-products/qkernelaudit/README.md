# articles-QKernelAudit

Classical RBF vs quantum-inspired fidelity-kernel audit on full UCI tables (classical simulation — no QPU).

| Criterion | Evidence |
|---|---|
| Real primary | UCI Wine (full) |
| External | UCI Banknote Authentication (full) |
| Ops replay | Streaming fidelity-kernel alignment + conformal alerts |
| Hardware | **No QPU** — classical simulation of amplitude-encoding fidelity kernel |
| **TRL claim** | **TRL5: integrated kernel-audit prototype … validated on real UCI Wine with external real UCI Banknote and operational-replay … No QPU hardware access — simulation audit only.** |

```bash
./scripts/run_all.sh
```
