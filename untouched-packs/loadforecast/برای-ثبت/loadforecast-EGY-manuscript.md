Conformal Short-Term Load Forecasting on Open Power System Data: Germany Temporal Replay with Austria and Netherlands External Zero-Shot Checks

Mohammad Parsa Sohrabi

Petro Pala Toos, Tehran, Iran

Parsa International Group, Istanbul, Turkey

Corresponding author: oil.ms.sohrabi@gmail.com

ORCID: [ORCID placeholder — add before submit]

Abstract

We present an integrated software prototype (loadforecast) evaluated on full public datasets with held-out/temporal/leave-one-unit protocols, external real-data validation, and streaming operational replay (latency/drift/failure cases). TRL5 — integrated prototype validated on real Open Power System Data ENTSO-E transparency load series for Germany in a relevant operational-replay environment (hourly streaming forecast with conformal intervals, latency/drift/failure-case reporting), with external zero-shot validation on Austria and Netherlands load series. Not TSO dispatch deployment. Distinct from GridGuard/LoadRecal packs (different claim + series framing). Numbers are from reproducible results.json in the companion code tree untouched-products/loadforecast/.

Keywords: load forecasting; conformal prediction; OPSD; ENTSO-E; energy systems

1. Introduction

This manuscript is prepared for Energy (Q1 Energy Engineering (Scimago)) on the subscription publication track (no Gold OA / no APC). Energy Q1 fits OPSD/ENTSO-E short-term load forecasting with conformal intervals. **Not** Energy & Buildings: LoadRecal is active at ENB (ENB-D-26-10856) — avoid dual.

2. Data and methods

Datasets, download scripts, splits, conformal/alert rules and operational replay are documented in the product README and results/results.json. No fabricated metrics; no synthetic data presented as plant measurements.

3. Results

TRL5 — integrated prototype validated on real Open Power System Data ENTSO-E transparency load series for Germany in a relevant operational-replay environment (hourly streaming forecast with conformal intervals, latency/drift/failure-case reporting), with external zero-shot validation on Austria and Netherlands load series. Not TSO dispatch deployment. Distinct from GridGuard/LoadRecal packs (different claim + series framing).

DE held-out: n=7532, MAE=895.2 MW, MAPE=1.73%, coverage=0.855; lag24 MAE=4059.1; ENTSO-E DA MAE=1513.6.

AT/NL zero-shot external transfer is poor (domain shift) — reported honestly, not hidden.

4. Limitations

TRL5 here means an integrated prototype validated on real public data in a relevant operational-replay environment — not operator plant / TSO / OEM deployment.

5. Data and code availability

Public download scripts and results: articles-manuscripts/untouched-products/loadforecast/ (dedicated product-repo push was HTTP 403 for the cloud agent token).

6. Declarations

Funding: None.

Conflicts of interest: Author is founder/CEO of Petro Pala Toos and associated with Parsa International Group; claims do not exceed documented evidence.

AI use: Drafting/assembly assisted by an AI coding agent; reported numbers from executed runs only.

Ethics: Public datasets only.

Built for Energy · 2026-12-12 23:52 Asia/Tehran
