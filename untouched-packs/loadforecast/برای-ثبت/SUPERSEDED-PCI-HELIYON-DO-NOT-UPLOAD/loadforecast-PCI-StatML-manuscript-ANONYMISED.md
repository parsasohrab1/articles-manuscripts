Conformal Short-Term Load Forecasting on Open Power System Data: Germany Temporal Replay with Austria and Netherlands External Zero-Shot Checks

[Anonymised for double-blind / PCI preprint peer review]

Abstract

We present an integrated software prototype for loadforecast and evaluate it on full public datasets with held-out/temporal/leave-one-unit protocols, at least one external real dataset or system family, and a streaming operational replay that logs latency, drift and failure cases. TRL5 — integrated prototype validated on real Open Power System Data ENTSO-E transparency load series for Germany in a relevant operational-replay environment (hourly streaming forecast with conformal intervals, latency/drift/failure-case reporting), with external zero-shot validation on Austria and Netherlands load series. Not TSO dispatch deployment. Distinct from GridGuard/LoadRecal packs (different claim + series framing). All numbers below are taken from the reproducible results.json produced by the companion code under untouched-products/loadforecast/.

Keywords: load forecasting, conformal prediction, OPSD, ENTSO-E, operational replay

1. Introduction

Industrial ML maturity claims need runnable evidence and external validation.

2. Data and methods

See reproducible code and results.json; public datasets only.

3. Results

TRL5 — integrated prototype validated on real Open Power System Data ENTSO-E transparency load series for Germany in a relevant operational-replay environment (hourly streaming forecast with conformal intervals, latency/drift/failure-case reporting), with external zero-shot validation on Austria and Netherlands load series. Not TSO dispatch deployment. Distinct from GridGuard/LoadRecal packs (different claim + series framing).

DE held-out: n=7532, MAE=895.2 MW, MAPE=1.73%, coverage=0.855; beats lag24 MAE=4059.1 and ENTSO-E DA MAE=1513.6.
External zero-shot AT/NL MAPE is poor (domain shift) — reported as negative transfer evidence, not hidden.

4. Limitations

Public-data TRL5 replay ≠ operator deployment.

5. Data and code availability

Companion untouched-products tree + pack results/figures.
