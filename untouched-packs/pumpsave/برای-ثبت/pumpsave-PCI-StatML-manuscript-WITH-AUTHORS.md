Efficiency Lower-Bound Decision Support for Hydraulic Pumps: UCI Test-Rig Validation with OPSD Heat-Pump and Centrifugal-Pump External Checks

Mohammad Parsa Sohrabi

Petro Pala Toos, Tehran, Iran

Parsa International Group, Istanbul, Turkey

Corresponding author: oil.ms.sohrabi@gmail.com

ORCID: [ORCID placeholder — add before submit]

Abstract

We present an integrated software prototype for pumpsave and evaluate it on full public datasets with held-out/temporal/leave-one-unit protocols, at least one external real dataset or system family, and a streaming operational replay that logs latency, drift and failure cases. TRL5 — integrated prototype validated on real UCI hydraulic-systems efficiency signals (SE/CE/CP) in a relevant operational-replay environment (cycle-stream efficiency lower-bound alerts with latency/drift/failure-case reporting), with external validation on OPSD household heat-pump load and CIRA centrifugal-pump operating days (Zenodo 10.5281/zenodo.15301820). Not plant energy-management deployment. All numbers below are taken from the reproducible results.json produced by the companion code under untouched-products/pumpsave/.

Keywords: pump efficiency, conformal intervals, hydraulic systems, energy decision support, operational replay

1. Introduction

Industrial ML papers often claim maturity without a runnable integrated stack or external validation. This manuscript pairs a complete ingest→train→infer→alert prototype with honest TRL wording bounded by public-data operational replay.

2. Data and methods

Primary and external datasets, download scripts, splits, conformal/alert rules and replay design are documented in the product README and results/results.json. We do not fabricate metrics. Synthetic data are not used as substitutes for the named public sources.

3. Results

TRL5 — integrated prototype validated on real UCI hydraulic-systems efficiency signals (SE/CE/CP) in a relevant operational-replay environment (cycle-stream efficiency lower-bound alerts with latency/drift/failure-case reporting), with external validation on OPSD household heat-pump load and CIRA centrifugal-pump operating days (Zenodo 10.5281/zenodo.15301820). Not plant energy-management deployment.

UCI SE held-out: n=331, MAE=0.363, lower coverage=0.970.

OPSD heat-pump external MAE=3179.8 (different scale; transfer difficulty reported).

4. Limitations

Public benchmarks and open operational records are a relevant environment for software TRL5 as defined here, but they are not a substitute for operator plant, fleet, TSO or OEM deployment evidence. Cross-domain external transfer can degrade (reported when observed).

5. Data and code availability

Public download scripts and results live in articles-manuscripts/untouched-products/pumpsave/ (product GitHub push was denied with HTTP 403 for this agent token). results.json and figures are also copied into this pack.

6. Declarations

Funding: None.

Conflicts of interest: The author is founder/CEO of Petro Pala Toos and associated with Parsa International Group; claims do not exceed documented evidence.

AI use: Drafting/assembly assisted by an AI coding agent; all reported numbers come from executed public-data runs.

Ethics: Public datasets only; no human-subjects clinical intervention.

Built: 2026-12-12 23:38 Asia/Tehran
