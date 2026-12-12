Pipeline Incident Significance Screening on PHMSA Records without Outcome Leakage: Temporal, Leave-One-System-Out and Cross-System External Validation

[Anonymised for double-blind / PCI preprint peer review]

Abstract

We present an integrated software prototype for piperisk and evaluate it on full public datasets with held-out/temporal/leave-one-unit protocols, at least one external real dataset or system family, and a streaming operational replay that logs latency, drift and failure cases. TRL5 — integrated prototype validated on real PHMSA pipeline incident records (n=7588) in a relevant operational-replay environment (year-ordered streaming risk scoring with latency/drift/failure-case reporting), with leave-one-system-type-out and external validation transferring a Gas Transmission–trained model to Hazardous Liquids and Gas Distribution incidents. Predictors deliberately exclude cost/release/casualty fields that define SIGNIFICANT. Not operator integrity-management deployment. All numbers below are taken from the reproducible results.json produced by the companion code under untouched-products/piperisk/.

Keywords: pipeline safety, PHMSA, risk screening, leave-one-system-out, operational replay

1. Introduction

Industrial ML maturity claims need runnable evidence and external validation.

2. Data and methods

See reproducible code and results.json; public datasets only.

3. Results

TRL5 — integrated prototype validated on real PHMSA pipeline incident records (n=7588) in a relevant operational-replay environment (year-ordered streaming risk scoring with latency/drift/failure-case reporting), with leave-one-system-type-out and external validation transferring a Gas Transmission–trained model to Hazardous Liquids and Gas Distribution incidents. Predictors deliberately exclude cost/release/casualty fields that define SIGNIFICANT. Not operator integrity-management deployment.

Temporal >> 2021: n=143, F1=0.314, ROC-AUC=0.770, AP=0.818.
External GT→HL ROC-AUC=0.691; GT→GD ROC-AUC=0.538.

4. Limitations

Public-data TRL5 replay ≠ operator deployment.

5. Data and code availability

Companion untouched-products tree + pack results/figures.
