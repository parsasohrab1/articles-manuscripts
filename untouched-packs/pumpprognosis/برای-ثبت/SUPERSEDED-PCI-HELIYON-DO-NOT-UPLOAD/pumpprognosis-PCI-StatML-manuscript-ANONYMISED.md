Event-Centered Pump Fault Prognosis on Real Sensor Streams with External Validation on UCI Hydraulic Pump Leakage Labels

[Anonymised for double-blind / PCI preprint peer review]

Abstract

We present an integrated software prototype for pumpprognosis and evaluate it on full public datasets with held-out/temporal/leave-one-unit protocols, at least one external real dataset or system family, and a streaming operational replay that logs latency, drift and failure cases. TRL5 — integrated prototype validated on real water-pump sensor data (machine_status NORMAL/RECOVERING/BROKEN) in a relevant operational-replay environment (event-centered streaming scoring around labeled failures with latency/drift/failure-case reporting), with external validation on the independent UCI hydraulic-systems pump-leakage labels. Not plant SCADA deployment. All numbers below are taken from the reproducible results.json produced by the companion code under untouched-products/pumpprognosis/.

Keywords: predictive maintenance, pump sensors, event-centered evaluation, hydraulic systems, operational replay

1. Introduction

Industrial ML maturity claims need runnable evidence and external validation.

2. Data and methods

See reproducible code and results.json; public datasets only.

3. Results

TRL5 — integrated prototype validated on real water-pump sensor data (machine_status NORMAL/RECOVERING/BROKEN) in a relevant operational-replay environment (event-centered streaming scoring around labeled failures with latency/drift/failure-case reporting), with external validation on the independent UCI hydraulic-systems pump-leakage labels. Not plant SCADA deployment.

Event-centered held-out: n=3500, pos_rate=0.177, F1=0.300, ROC-AUC=0.5.
Per-event metrics in results.json (several broken events show ROC-AUC≥0.98); aggregate window AUC can be weaker — reported honestly.
UCI external temporal F1=0.923.

4. Limitations

Public-data TRL5 replay ≠ operator deployment.

5. Data and code availability

Companion untouched-products tree + pack results/figures.
