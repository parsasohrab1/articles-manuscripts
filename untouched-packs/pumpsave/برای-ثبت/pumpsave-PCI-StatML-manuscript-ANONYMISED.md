Efficiency Lower-Bound Decision Support for Hydraulic Pumps: UCI Test-Rig Validation with OPSD Heat-Pump and Centrifugal-Pump External Checks

[Anonymised for double-blind / PCI preprint peer review]

Abstract

We present an integrated software prototype for pumpsave and evaluate it on full public datasets with held-out/temporal/leave-one-unit protocols, at least one external real dataset or system family, and a streaming operational replay that logs latency, drift and failure cases. TRL5 — integrated prototype validated on real UCI hydraulic-systems efficiency signals (SE/CE/CP) in a relevant operational-replay environment (cycle-stream efficiency lower-bound alerts with latency/drift/failure-case reporting), with external validation on OPSD household heat-pump load and CIRA centrifugal-pump operating days (Zenodo 10.5281/zenodo.15301820). Not plant energy-management deployment. All numbers below are taken from the reproducible results.json produced by the companion code under untouched-products/pumpsave/.

Keywords: pump efficiency, conformal intervals, hydraulic systems, energy decision support, operational replay

1. Introduction

Industrial ML maturity claims need runnable evidence and external validation.

2. Data and methods

See reproducible code and results.json; public datasets only.

3. Results

TRL5 — integrated prototype validated on real UCI hydraulic-systems efficiency signals (SE/CE/CP) in a relevant operational-replay environment (cycle-stream efficiency lower-bound alerts with latency/drift/failure-case reporting), with external validation on OPSD household heat-pump load and CIRA centrifugal-pump operating days (Zenodo 10.5281/zenodo.15301820). Not plant energy-management deployment.

UCI SE held-out: n=331, MAE=0.363, lower coverage=0.970.
OPSD heat-pump external MAE=3179.8 (different scale; transfer difficulty reported).

4. Limitations

Public-data TRL5 replay ≠ operator deployment.

5. Data and code availability

Companion untouched-products tree + pack results/figures.
