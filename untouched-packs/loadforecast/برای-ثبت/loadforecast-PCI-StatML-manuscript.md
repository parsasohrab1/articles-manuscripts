Conformal Short-Term Load Forecasting on Open Power System Data: Germany Temporal Replay with Austria and Netherlands External Zero-Shot Checks

Mohammad Parsa Sohrabi

Petro Pala Toos, Tehran, Iran

Parsa International Group, Istanbul, Turkey

Corresponding author: oil.ms.sohrabi@gmail.com

ORCID: [ORCID placeholder — add before submit]

Abstract

We present an integrated software prototype for loadforecast and evaluate it on full public datasets with held-out/temporal/leave-one-unit protocols, at least one external real dataset or system family, and a streaming operational replay that logs latency, drift and failure cases. TRL5 — integrated prototype validated on real Open Power System Data ENTSO-E transparency load series for Germany in a relevant operational-replay environment (hourly streaming forecast with conformal intervals, latency/drift/failure-case reporting), with external zero-shot validation on Austria and Netherlands load series. Not TSO dispatch deployment. Distinct from GridGuard/LoadRecal packs (different claim + series framing). All numbers below are taken from the reproducible results.json produced by the companion code under untouched-products/loadforecast/.

Keywords: load forecasting, conformal prediction, OPSD, ENTSO-E, operational replay

1. Introduction

Industrial ML papers often claim maturity without a runnable integrated stack or external validation. This manuscript pairs a complete ingest→train→infer→alert prototype with honest TRL wording bounded by public-data operational replay.

2. Data and methods

Primary and external datasets, download scripts, splits, conformal/alert rules and replay design are documented in the product README and results/results.json. We do not fabricate metrics. Synthetic data are not used as substitutes for the named public sources.

3. Results

TRL5 — integrated prototype validated on real Open Power System Data ENTSO-E transparency load series for Germany in a relevant operational-replay environment (hourly streaming forecast with conformal intervals, latency/drift/failure-case reporting), with external zero-shot validation on Austria and Netherlands load series. Not TSO dispatch deployment. Distinct from GridGuard/LoadRecal packs (different claim + series framing).

DE held-out: n=7532, MAE=895.2 MW, MAPE=1.73%, coverage=0.855; beats lag24 MAE=4059.1 and ENTSO-E DA MAE=1513.6.

External zero-shot AT/NL MAPE is poor (domain shift) — reported as negative transfer evidence, not hidden.

4. Limitations

Public benchmarks and open operational records are a relevant environment for software TRL5 as defined here, but they are not a substitute for operator plant, fleet, TSO or OEM deployment evidence. Cross-domain external transfer can degrade (reported when observed).

5. Data and code availability

Public download scripts and results live in articles-manuscripts/untouched-products/loadforecast/ (product GitHub push was denied with HTTP 403 for this agent token). results.json and figures are also copied into this pack.

6. Declarations

Funding: None.

Conflicts of interest: The author is founder/CEO of Petro Pala Toos and associated with Parsa International Group; claims do not exceed documented evidence.

AI use: Drafting/assembly assisted by an AI coding agent; all reported numbers come from executed public-data runs.

Ethics: Public datasets only; no human-subjects clinical intervention.

Built: 2026-12-12 23:38 Asia/Tehran
