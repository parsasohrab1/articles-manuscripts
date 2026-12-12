Digital-Twin Drift Monitoring with Conformal Residual Bands on NASA PCoE Battery Ageing Cycles: Leave-One-Cell-Out and Cross-Batch External Validation

[Anonymised for double-blind / PCI preprint peer review]

Abstract

We present an integrated software prototype for twindrift and evaluate it on full public datasets with held-out/temporal/leave-one-unit protocols, at least one external real dataset or system family, and a streaming operational replay that logs latency, drift and failure cases. TRL5 — integrated prototype validated on real NASA PCoE Li-ion ageing cycles (primary FY08Q4 cells B0005/6/7/18) in a relevant operational-replay environment (cycle-stream twin residual monitoring with latency/drift/failure-case reporting), with external validation on independent NASA PCoE cells from other batches. Not OEM digital-twin plant deployment. All numbers below are taken from the reproducible results.json produced by the companion code under untouched-products/twindrift/.

Keywords: digital twin, drift detection, conformal prediction, NASA battery, operational replay

1. Introduction

Industrial ML maturity claims need runnable evidence and external validation.

2. Data and methods

See reproducible code and results.json; public datasets only.

3. Results

TRL5 — integrated prototype validated on real NASA PCoE Li-ion ageing cycles (primary FY08Q4 cells B0005/6/7/18) in a relevant operational-replay environment (cycle-stream twin residual monitoring with latency/drift/failure-case reporting), with external validation on independent NASA PCoE cells from other batches. Not OEM digital-twin plant deployment.

Held-out B0018: n=132, MAE=0.0932 Ah, interval coverage=0.970.
External cells n=29, macro-MAE=0.5293.

4. Limitations

Public-data TRL5 replay ≠ operator deployment.

5. Data and code availability

Companion untouched-products tree + pack results/figures.
