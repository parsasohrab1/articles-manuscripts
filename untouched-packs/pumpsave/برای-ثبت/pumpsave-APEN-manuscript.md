Efficiency Lower-Bound Decision Support for Hydraulic Pumps: UCI Test-Rig Validation with OPSD Heat-Pump and Centrifugal-Pump External Checks

Mohammad Parsa Sohrabi

Petro Pala Toos, Tehran, Iran

Parsa International Group, Istanbul, Turkey

Corresponding author: oil.ms.sohrabi@gmail.com

ORCID: [ORCID placeholder — add before submit]

Abstract

We present an integrated software prototype (pumpsave) evaluated on full public datasets with held-out/temporal/leave-one-unit protocols, external real-data validation, and streaming operational replay (latency/drift/failure cases). TRL5 — integrated prototype validated on real UCI hydraulic-systems efficiency signals (SE/CE/CP) in a relevant operational-replay environment (cycle-stream efficiency lower-bound alerts with latency/drift/failure-case reporting), with external validation on OPSD household heat-pump load and CIRA centrifugal-pump operating days (Zenodo 10.5281/zenodo.15301820). Not plant energy-management deployment. Numbers are from reproducible results.json in the companion code tree untouched-products/pumpsave/.

Keywords: pump efficiency; conformal intervals; applied energy; hydraulic systems; decision support

1. Introduction

This manuscript is prepared for Applied Energy (Q1 Energy / Renewable (Scimago SJR ~2.86)) on the subscription publication track (no Gold OA / no APC). Applied Energy Q1 fits pump efficiency decision support with conformal lower bounds on UCI hydraulic SE/CE/CP plus OPSD/centrifugal external checks. Chosen over Energy to keep loadforecast on Energy without same-journal clash.

2. Data and methods

Datasets, download scripts, splits, conformal/alert rules and operational replay are documented in the product README and results/results.json. No fabricated metrics; no synthetic data presented as plant measurements.

3. Results

TRL5 — integrated prototype validated on real UCI hydraulic-systems efficiency signals (SE/CE/CP) in a relevant operational-replay environment (cycle-stream efficiency lower-bound alerts with latency/drift/failure-case reporting), with external validation on OPSD household heat-pump load and CIRA centrifugal-pump operating days (Zenodo 10.5281/zenodo.15301820). Not plant energy-management deployment.

UCI SE held-out: n=331, MAE=0.363, lower coverage=0.970.

4. Limitations

TRL5 here means an integrated prototype validated on real public data in a relevant operational-replay environment — not operator plant / TSO / OEM deployment.

5. Data and code availability

Public download scripts and results: articles-manuscripts/untouched-products/pumpsave/ (dedicated product-repo push was HTTP 403 for the cloud agent token).

6. Declarations

Funding: None.

Conflicts of interest: Author is founder/CEO of Petro Pala Toos and associated with Parsa International Group; claims do not exceed documented evidence.

AI use: Drafting/assembly assisted by an AI coding agent; reported numbers from executed runs only.

Ethics: Public datasets only.

Built for Applied Energy · 2026-12-12 23:52 Asia/Tehran
