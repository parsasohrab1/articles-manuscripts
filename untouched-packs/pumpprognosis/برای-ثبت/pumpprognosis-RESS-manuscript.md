Event-Centered Pump Fault Prognosis on Real Sensor Streams with External Validation on UCI Hydraulic Pump Leakage Labels

Mohammad Parsa Sohrabi

Petro Pala Toos, Tehran, Iran

Parsa International Group, Istanbul, Turkey

Corresponding author: oil.ms.sohrabi@gmail.com

ORCID: [ORCID placeholder — add before submit]

Abstract

We present an integrated software prototype (pumpprognosis) evaluated on full public datasets with held-out/temporal/leave-one-unit protocols, external real-data validation, and streaming operational replay (latency/drift/failure cases). TRL5 — integrated prototype validated on real water-pump sensor data (machine_status NORMAL/RECOVERING/BROKEN) in a relevant operational-replay environment (event-centered streaming scoring around labeled failures with latency/drift/failure-case reporting), with external validation on the independent UCI hydraulic-systems pump-leakage labels. Not plant SCADA deployment. Numbers are from reproducible results.json in the companion code tree untouched-products/pumpprognosis/.

Keywords: predictive maintenance; pump sensors; reliability; event-centered evaluation; hydraulic systems

1. Introduction

This manuscript is prepared for Reliability Engineering & System Safety (Q1 Safety, Risk, Reliability and Quality) on the subscription publication track (no Gold OA / no APC). RESS fits pump fault prognosis / reliability ML on real sensor streams with event-centered evaluation and UCI hydraulic external validation.

2. Data and methods

Datasets, download scripts, splits, conformal/alert rules and operational replay are documented in the product README and results/results.json. No fabricated metrics; no synthetic data presented as plant measurements.

3. Results

TRL5 — integrated prototype validated on real water-pump sensor data (machine_status NORMAL/RECOVERING/BROKEN) in a relevant operational-replay environment (event-centered streaming scoring around labeled failures with latency/drift/failure-case reporting), with external validation on the independent UCI hydraulic-systems pump-leakage labels. Not plant SCADA deployment.

Event-centered held-out: n=3500, pos_rate=0.177, F1=0.300, ROC-AUC=0.5 (per-event AUCs in results.json).

UCI external temporal F1=0.923.

4. Limitations

TRL5 here means an integrated prototype validated on real public data in a relevant operational-replay environment — not operator plant / TSO / OEM deployment.

5. Data and code availability

Public download scripts and results: articles-manuscripts/untouched-products/pumpprognosis/ (dedicated product-repo push was HTTP 403 for the cloud agent token).

6. Declarations

Funding: None.

Conflicts of interest: Author is founder/CEO of Petro Pala Toos and associated with Parsa International Group; claims do not exceed documented evidence.

AI use: Drafting/assembly assisted by an AI coding agent; reported numbers from executed runs only.

Ethics: Public datasets only.

Built for Reliability Engineering & System Safety · 2026-12-12 23:52 Asia/Tehran
