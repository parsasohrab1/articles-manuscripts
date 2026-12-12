# articles-QSysProfile

Device/calibration profiling using **real IBM property snapshots** embedded in Qiskit fake backends.

| Criterion | Evidence |
|---|---|
| Real primary | FakeSherbrooke properties (real IBM calibration snapshot) |
| External sites | FakeTorino, FakeKyiv |
| Ops replay | Qubit-ordered health alerts with latency/drift/failures |
| **TRL claim** | **TRL5: integrated device-calibration profiling prototype validated on real IBM property snapshots (FakeSherbrooke) with external real site FakeTorino (+FakeKyiv) and operational-replay qubit-health alerts** |

Differentiation vs cisesi-caldrift: qubit-health conformal alerts on multi-site snapshots, not the CalDrift manuscript framing.

```bash
./scripts/run_all.sh
```
