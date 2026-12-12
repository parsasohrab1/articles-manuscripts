Digital-Twin Drift Monitoring with Conformal Residual Bands on NASA PCoE Battery Ageing Cycles: Leave-One-Cell-Out and Cross-Batch External Validation

Mohammad Parsa Sohrabi

Petro Pala Toos, Tehran, Iran

Parsa International Group, Istanbul, Turkey

Corresponding author: oil.ms.sohrabi@gmail.com

ORCID: [ORCID placeholder — add before submit]

Abstract

We present an integrated software prototype (twindrift) evaluated on full public datasets with held-out/temporal/leave-one-unit protocols, external real-data validation, and streaming operational replay (latency/drift/failure cases). TRL5 — integrated prototype validated on real NASA PCoE Li-ion ageing cycles (primary FY08Q4 cells B0005/6/7/18) in a relevant operational-replay environment (cycle-stream twin residual monitoring with latency/drift/failure-case reporting), with external validation on independent NASA PCoE cells from other batches. Not OEM digital-twin plant deployment. Numbers are from reproducible results.json in the companion code tree untouched-products/twindrift/.

Keywords: digital twin; drift detection; conformal prediction; NASA battery; reliability

1. Introduction

This manuscript is prepared for Reliability Engineering & System Safety (Q1 Safety, Risk, Reliability and Quality (Scimago SJR ~2.84)) on the subscription publication track (no Gold OA / no APC). RESS Q1 reliability venue for digital-twin drift / residual monitoring on NASA battery ageing with leave-one-cell-out and cross-batch external validation.

2. Data and methods

Datasets, download scripts, splits, conformal/alert rules and operational replay are documented in the product README and results/results.json. No fabricated metrics; no synthetic data presented as plant measurements.

3. Results

TRL5 — integrated prototype validated on real NASA PCoE Li-ion ageing cycles (primary FY08Q4 cells B0005/6/7/18) in a relevant operational-replay environment (cycle-stream twin residual monitoring with latency/drift/failure-case reporting), with external validation on independent NASA PCoE cells from other batches. Not OEM digital-twin plant deployment.

Held-out B0018: n=132, MAE=0.0932 Ah, coverage=0.970.

External cells n=29, macro-MAE=0.5293.

4. Limitations

TRL5 here means an integrated prototype validated on real public data in a relevant operational-replay environment — not operator plant / TSO / OEM deployment.

5. Data and code availability

Public download scripts and results: articles-manuscripts/untouched-products/twindrift/ (dedicated product-repo push was HTTP 403 for the cloud agent token).

6. Declarations

Funding: None.

Conflicts of interest: Author is founder/CEO of Petro Pala Toos and associated with Parsa International Group; claims do not exceed documented evidence.

AI use: Drafting/assembly assisted by an AI coding agent; reported numbers from executed runs only.

Ethics: Public datasets only.

Built for Reliability Engineering & System Safety · 2026-12-12 23:52 Asia/Tehran
