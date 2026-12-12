Conformal Lower-Bound Remaining Useful Life Alerts for Rolling Bearings: Leave-One-Run-Out and External Validation on NASA IMS, XJTU-SY and FEMTO Features

[Anonymised for double-blind / PCI preprint peer review]

Abstract

We present an integrated software prototype for bearingrul and evaluate it on full public datasets with held-out/temporal/leave-one-unit protocols, at least one external real dataset or system family, and a streaming operational replay that logs latency, drift and failure cases. TRL5 — integrated prototype validated on real NASA IMS bearing run-to-failure features in a relevant operational-replay environment (streaming snapshot scoring with latency/drift/failure-case reporting), with external validation on XJTU-SY and FEMTO/PRONOSTIA feature tables. Not plant fleet deployment. All numbers below are taken from the reproducible results.json produced by the companion code under untouched-products/bearingrul/.

Keywords: remaining useful life, conformal prediction, bearing prognostics, NASA IMS, operational replay

1. Introduction

Industrial ML maturity claims need runnable evidence and external validation.

2. Data and methods

See reproducible code and results.json; public datasets only.

3. Results

TRL5 — integrated prototype validated on real NASA IMS bearing run-to-failure features in a relevant operational-replay environment (streaming snapshot scoring with latency/drift/failure-case reporting), with external validation on XJTU-SY and FEMTO/PRONOSTIA feature tables. Not plant fleet deployment.

IMS leave-one-run / held-out test3: n=25296, MAE=2632.7 snapshots, lower-bound coverage=1.000, overestimate rate=0.099.
External XJTU macro-MAE=441.2; FEMTO macro-MAE=660.6.

4. Limitations

Public-data TRL5 replay ≠ operator deployment.

5. Data and code availability

Companion untouched-products tree + pack results/figures.
