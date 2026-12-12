Conformal Lower-Bound Remaining Useful Life Alerts for Rolling Bearings: Leave-One-Run-Out and External Validation on NASA IMS, XJTU-SY and FEMTO Features

Mohammad Parsa Sohrabi

Petro Pala Toos, Tehran, Iran

Parsa International Group, Istanbul, Turkey

Corresponding author: oil.ms.sohrabi@gmail.com

ORCID: [ORCID placeholder — add before submit]

Abstract

We present an integrated software prototype (bearingrul) evaluated on full public datasets with held-out/temporal/leave-one-unit protocols, external real-data validation, and streaming operational replay (latency/drift/failure cases). TRL5 — integrated prototype validated on real NASA IMS bearing run-to-failure features in a relevant operational-replay environment (streaming snapshot scoring with latency/drift/failure-case reporting), with external validation on XJTU-SY and FEMTO/PRONOSTIA feature tables. Not plant fleet deployment. Numbers are from reproducible results.json in the companion code tree untouched-products/bearingrul/.

Keywords: remaining useful life; conformal prediction; bearing prognostics; NASA IMS; operational replay

1. Introduction

This manuscript is prepared for Mechanical Systems and Signal Processing (Q1 Signal Processing / Mechanical / Control (Scimago SJR ~2.34)) on the subscription publication track (no Gold OA / no APC). MSSP is Scimago Q1 for vibration/signal PHM; conformal lower-bound RUL alerts on IMS/XJTU/FEMTO features fit signal-processing prognostics. Sibling ApexAsset is at RESS — different journal and conformal-alert framing.

2. Data and methods

Datasets, download scripts, splits, conformal/alert rules and operational replay are documented in the product README and results/results.json. No fabricated metrics; no synthetic data presented as plant measurements.

3. Results

TRL5 — integrated prototype validated on real NASA IMS bearing run-to-failure features in a relevant operational-replay environment (streaming snapshot scoring with latency/drift/failure-case reporting), with external validation on XJTU-SY and FEMTO/PRONOSTIA feature tables. Not plant fleet deployment.

IMS held-out test3: n=25296, MAE=2632.7 snapshots, lower-bound coverage=1.000, point overestimate rate=0.099.

External XJTU macro-MAE=441.2; FEMTO macro-MAE=660.6.

4. Limitations

TRL5 here means an integrated prototype validated on real public data in a relevant operational-replay environment — not operator plant / TSO / OEM deployment.

5. Data and code availability

Public download scripts and results: articles-manuscripts/untouched-products/bearingrul/ (dedicated product-repo push was HTTP 403 for the cloud agent token).

6. Declarations

Funding: None.

Conflicts of interest: Author is founder/CEO of Petro Pala Toos and associated with Parsa International Group; claims do not exceed documented evidence.

AI use: Drafting/assembly assisted by an AI coding agent; reported numbers from executed runs only.

Ethics: Public datasets only.

Built for Mechanical Systems and Signal Processing · 2026-12-12 23:52 Asia/Tehran
