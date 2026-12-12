# MRI-Derived Brain Volumetrics for Dementia Screening Alerts: Baselines, Calibration, Conformal Sets, and OASIS-2 Operational Replay

Target: Computers in Biology and Medicine

Mohammad Parsa Sohrabi
Parsa International Group, Istanbul, Turkey
Petro Pala Toos, Tehran, Iran
oil.ms.sohrabi@gmail.com
ORCID: not available in author records (do not invent)

## Abstract

Background: MRI-derived volumetrics for dementia screening need transparent baselines, external validation, and deployment-style evaluation. Methods: Integrated prototype on full OASIS-1 (n=235), OASIS-2 first-visit external test, and operational replay with conformal alerts. Results: age+sex+volumes AUC=0.775; ΔAUC=0.099; OASIS-2 external age+sex+volumes AUC=0.681; ops coverage≈0.9066666666666666. Conclusions: TRL5: integrated prototype (ingest→train→infer→conformal alerts) validated on real OASIS-1 with operational replay on OASIS-2 first visit; external cohort OASIS-2 first-visit AUC reported. Scope is public imaging-table screening replay — not hospital deployment.

## Keywords

OASIS, brain volumetrics, dementia screening, conformal prediction, calibration, operational replay

## 1. Introduction

Real OASIS-1 + OASIS-2 external + conformal screening ops replay — not neuropredict multimodal PoC. Distinct from neuropredict (JMS multimodal/pattern-inspired CDSS). Same CBM target as clincal but different paper — do not dual-submit identical text; keep volumetrics framing.

## 2. Methods

Public OASIS-1/2 clinical tables; repeated stratified CV; train→external; conformal sets; batch ops replay.

## 3. Results

From results/results.json:
{
  "n": 235,
  "gain": {
    "delta_auc": 0.09911111111111104,
    "lo": 0.04600812349233967,
    "hi": 0.1567173593894912
  },
  "external_status": "ok",
  "ops": {
    "n_stream": 150,
    "empirical_coverage": 0.9066666666666666,
    "decision_counts": {
      "abstain_ambiguous": 98,
      "alert_dementia_screen": 24,
      "clear_screen": 28
    },
    "failure_cases_n": 0
  }
}

## 4. Discussion and limits

TRL5: integrated prototype (ingest→train→infer→conformal alerts) validated on real OASIS-1 with operational replay on OASIS-2 first visit; external cohort OASIS-2 first-visit AUC reported. Scope is public imaging-table screening replay — not hospital deployment. Public-data operational replay — not live hospital/QPU deployment.

## 5. Declarations

Author: Mohammad Parsa Sohrabi. Affiliations: Parsa International Group, Istanbul, Turkey; Petro Pala Toos, Tehran, Iran. Funding: none. COI: none beyond affiliation. Ethics: public de-identified data. AI: editorial packaging only; numbers from executed pipelines.

## Data and code availability

Code: articles-manuscripts/untouched-products/npa-volumetrics/. Datasets via download scripts; not redistributed.
