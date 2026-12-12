# Conformal Risk Stratification with Abstention on UCI Diabetes 130: Temporal and Unit Hold-Out Plus Heart External Replay

Target: Artificial Intelligence in Medicine

Mohammad Parsa Sohrabi
Parsa International Group, Istanbul, Turkey
Petro Pala Toos, Tehran, Iran
oil.ms.sohrabi@gmail.com
ORCID: not available in author records (do not invent)

## Abstract

Integrated TRL5 prototype: Conformal Risk Stratification with Abstention on UCI Diabetes 130. Full public datasets, held-out/temporal/unit protocols, second independent real dataset, operational replay. Claim: TRL5: integrated risk-stratification prototype with conformal abstention validated on real UCI Diabetes 130 (temporal + unit held-out) with external real UCI Heart and operational-replay streaming (public EHR-extract tables; not hospital CDSS deployment)

## Keywords

risk stratification, conformal abstention, Diabetes 130, temporal validation, clinical AI

## 1. Introduction

Acuity/extended-stay conformal strata with temporal+unit hold-out — not readmitcal. Outcome is emergency admission OR stay≥8d — NOT 30-day readmission (readmitcal/BMC). Distinct from inescape (esophageal prognostic Cox). Disclose both if asked.

## 2. Methods

See product README + results.json for downloads, splits, conformal rules, ops-replay.

## 3. Results

From results/results.json:
{
  "primary_dataset": {
    "name": "UCI Diabetes 130-US hospitals (full CSV, first encounter/patient)",
    "n": 71518,
    "n_pos": 41496,
    "outcome": "high-acuity proxy: emergency admission_type_id==1 OR time_in_hospital>=8 (NOT 30-day readmission)"
  },
  "models": {
    "diabetes130_temporal|logit": {
      "n_train": 50062,
      "n_test": 21456,
      "auc": 0.7165025196127857,
      "ci": [
        0.7097309889351842,
        0.723542653703951
      ],
      "ece": 0.08793796406755863
    },
    "diabetes130_temporal|gb": {
      "n_train": 50062,
      "n_test": 21456,
      "auc": 0.7661657937202357,
      "ci": [
        0.7599979566618112,
        0.7729229075435478
      ],
      "ece": 0.07815767814084987
    }
  },
  "leave_one_unit_out_admission_source": [
    {
      "unit": 1,
      "n": 22007,
      "auc": 0.9157831580377979
    },
    {
      "unit": 2,
      "n": 926,
      "auc": 0.928599355149915
    },
    {
      "unit": 3,
      "n": 138,
      "auc": 0.9635937832659144
    },
    {
      "unit": 4,
      "n": 2583,
      "auc": 0.9387285588662675
    },
    {
      "unit": 5,
      "n": 545,
      "auc": 0.8386046511627907
    },
    {
      "unit": 6,
      "n": 1801,
      "auc": 0.6062111178005217
    },
    {
      "unit": 7,
      "n": 38290,
      "auc": 0.6057183867863537
    }
  ],
  "external_dataset": {
    "dataset": "UCI Heart Cleveland (independent clinical risk table)",
    "auc": 0.9029017857142857,
    "ci": [
      0.8405207944407221,
      0.9562309639764996
    ],
    "ece": 0.09623051293618984,
    "n": 297
  },
  "ops_replay": {
    "n_stream": 19311,
    "mean_latency_ms": 23.63771589426437,
    "p95_latency_ms": 23.422437704500794,
    "wall_s": 440.284323716,
    "empirical_coverage": 0.9040961110248045,
    "decision_counts": {
      "high_risk_stratum": 5763,
      "abstain_escalate": 9492,
      "low_risk_stratum": 4056
    },
    "failure_cases_n": 0,
    "failure_cases_sample": [],
    "coverage_drift_windows": [
      {
        "start": 0,
        "coverage": 0.93
      },
      {
        "start": 100,
        "coverage": 0.92
      },
      {
        "start": 200,
        "coverage": 0.9
      },
      {
        "start": 300,
        "coverage": 0.9
      },
      {
        "start": 400,
        "coverage": 0.93
      },
      {
        "start": 500,
        "coverage": 0.86
      },
      {
        "start": 600,
        "coverage": 0.96
      },
      {
        "start": 700,
        "coverage": 0.92
      },
      {
        "start": 800,
        "coverage": 0.9
      },
      {
        "start": 900,
        "coverage": 0.9
      },
      {
        "start": 1000,
        "coverage": 0.87
      },
      {
        "start": 1100,
        "coverage": 0.93
      },
      {
        "start": 1200,
        "coverage": 0.92
      },
      {
        "start": 1300,
        "coverage": 0.85
      },
      {
        "start": 1400,
        "coverage": 0.86
      },
      {
        "start": 1500,
        "coverage": 0.93
      },
      {
        "start": 1600,
        "coverage": 0.91
      },
      {
        "start": 1700,
        "coverage": 0.92
      },
      {
        "start": 1800,
        "coverage": 0.94
      },
      {
        "start": 1900,
        "coverage": 0.85
      }
    ]
  },
  "trl_claim": "TRL5: integrated risk-stratification prototype with conformal abstention validated on real UCI Diabetes 130 (temporal + unit held-out) with external real UCI Heart and operational-replay streaming (public EHR-extract tables; not hospital CDSS deployment)",
  "differentiation": "Outcome is acuity/extended-stay risk strata with abstention \u2014 not readmitcal's readmission label."
}

## 4. Discussion and limits

TRL5: integrated risk-stratification prototype with conformal abstention validated on real UCI Diabetes 130 (temporal + unit held-out) with external real UCI Heart and operational-replay streaming (public EHR-extract tables; not hospital CDSS deployment) Public-data operational replay — not live hospital/QPU deployment.

## 5. Declarations

Author: Mohammad Parsa Sohrabi. Affiliations: Parsa International Group, Istanbul, Turkey; Petro Pala Toos, Tehran, Iran. Funding: none. COI: none beyond affiliation. Ethics: public de-identified data. AI: editorial packaging only; numbers from executed pipelines.

## Data and code availability

Code: articles-manuscripts/untouched-products/riskstrat/. Datasets via download scripts; not redistributed.
