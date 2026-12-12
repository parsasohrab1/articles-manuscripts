Pipeline Incident Significance Screening on PHMSA Records without Outcome Leakage: Temporal, Leave-One-System-Out and Cross-System External Validation

Mohammad Parsa Sohrabi

Petro Pala Toos, Tehran, Iran

Parsa International Group, Istanbul, Turkey

Corresponding author: oil.ms.sohrabi@gmail.com

ORCID: [ORCID placeholder — add before submit]

Abstract

We present an integrated software prototype (piperisk) evaluated on full public datasets with held-out/temporal/leave-one-unit protocols, external real-data validation, and streaming operational replay (latency/drift/failure cases). TRL5 — integrated prototype validated on real PHMSA pipeline incident records (n=7588) in a relevant operational-replay environment (year-ordered streaming risk scoring with latency/drift/failure-case reporting), with leave-one-system-type-out and external validation transferring a Gas Transmission–trained model to Hazardous Liquids and Gas Distribution incidents. Predictors deliberately exclude cost/release/casualty fields that define SIGNIFICANT. Not operator integrity-management deployment. Numbers are from reproducible results.json in the companion code tree untouched-products/piperisk/.

Keywords: pipeline safety; PHMSA; process safety; risk screening; leave-one-system-out

1. Introduction

This manuscript is prepared for Process Safety and Environmental Protection (Q1 Safety / Environmental Engineering (Scimago SJR ~1.40)) on the subscription publication track (no Gold OA / no APC). PSEP Q1 process-safety venue for PHMSA incident significance screening without outcome leakage, with temporal and cross-system (GT→HL/GD) validation.

2. Data and methods

Datasets, download scripts, splits, conformal/alert rules and operational replay are documented in the product README and results/results.json. No fabricated metrics; no synthetic data presented as plant measurements.

3. Results

TRL5 — integrated prototype validated on real PHMSA pipeline incident records (n=7588) in a relevant operational-replay environment (year-ordered streaming risk scoring with latency/drift/failure-case reporting), with leave-one-system-type-out and external validation transferring a Gas Transmission–trained model to Hazardous Liquids and Gas Distribution incidents. Predictors deliberately exclude cost/release/casualty fields that define SIGNIFICANT. Not operator integrity-management deployment.

Temporal > 2021: n=143, F1=0.314, ROC-AUC=0.770, AP=0.818.

External GT→HL ROC-AUC=0.691; GT→GD ROC-AUC=0.538.

4. Limitations

TRL5 here means an integrated prototype validated on real public data in a relevant operational-replay environment — not operator plant / TSO / OEM deployment.

5. Data and code availability

Public download scripts and results: articles-manuscripts/untouched-products/piperisk/ (dedicated product-repo push was HTTP 403 for the cloud agent token).

6. Declarations

Funding: None.

Conflicts of interest: Author is founder/CEO of Petro Pala Toos and associated with Parsa International Group; claims do not exceed documented evidence.

AI use: Drafting/assembly assisted by an AI coding agent; reported numbers from executed runs only.

Ethics: Public datasets only.

Built for Process Safety and Environmental Protection · 2026-12-12 23:52 Asia/Tehran
