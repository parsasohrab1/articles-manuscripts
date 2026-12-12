# Post-Hoc Calibration and Conformal Reliability Alerts on Real Clinical Tables: Heart Disease and an Independent WDBC Operational Replay

Target: Computers in Biology and Medicine

Mohammad Parsa Sohrabi
Parsa International Group, Istanbul, Turkey
Petro Pala Toos, Tehran, Iran
oil.ms.sohrabi@gmail.com
ORCID: not available in author records (do not invent)

## Abstract

Integrated TRL5 prototype: Post-Hoc Calibration and Conformal Reliability Alerts on Real Clinical Tables. Full public datasets, held-out/temporal/unit protocols, second independent real dataset, operational replay. Claim: TRL5: integrated calibration/conformal prototype validated on real UCI Heart Disease with second independent real dataset UCI WDBC and operational-replay streams (public tabular clinical data; not bedside deployment)

## Keywords

calibration, conformal prediction, ECE, UCI Heart Disease, WDBC, clinical reliability

## 1. Introduction

Calibration-first conformal alerts on full UCI Heart + independent WDBC ops replay. Not readmitcal (no diabetes readmission). Sibling npa-volumetrics also targets CBM but is a distinct neuroimaging paper — submit as separate manuscripts; do not bundle.

## 2. Methods

See product README + results.json for downloads, splits, conformal rules, ops-replay.

## 3. Results

From results/results.json:
{
  "primary_dataset": {
    "name": "UCI Heart Disease Cleveland (full processed)",
    "n": 297,
    "n_pos": 137
  },
  "external_dataset": {
    "dataset": "UCI WDBC (full)",
    "n": 569,
    "heldout_raw": {
      "auc": 0.9897600000000001,
      "ece": 0.02443985860477392
    },
    "heldout_isotonic": {
      "auc": 0.9847466666666667,
      "ece": 0.02951042980522202
    },
    "ece_reduction": -0.0050705712004480985
  },
  "models": {
    "heart|logit|raw": {
      "auc": 0.8901459854014598,
      "ci": [
        0.851870430174166,
        0.9238176454063376
      ],
      "ece": 0.06388982768829791,
      "brier": 0.1283545365976463
    },
    "heart|rf|raw": {
      "auc": 0.9048813868613139,
      "ci": [
        0.8691744184003745,
        0.9357230112612888
      ],
      "ece": 0.05831247884502372,
      "brier": 0.12602547940283076
    },
    "heart|heldout|raw": {
      "auc": 0.9029017857142857,
      "ece": 0.09623051293618984
    },
    "heart|heldout|isotonic": {
      "auc": 0.906063988095238,
      "ece": 0.10822389244253326
    }
  },
  "ops_replay_wdbc": {
    "n_stream": 206,
    "mean_latency_ms": 1.0606831548159754,
    "p95_latency_ms": 2.4884214440016867,
    "wall_s": 0.17260239699999147,
    "empirical_coverage": 0.9466019417475728,
    "decision_counts": {
      "clear": 17,
      "abstain": 7,
      "alert_positive": 182
    },
    "failure_cases_n": 0,
    "failure_cases_sample": [],
    "ece_stream": 0.048243779226488204
  },
  "ops_replay_heart_age_ordered": {
    "n_stream": 104,
    "mean_latency_ms": 1.3120279499995984,
    "p95_latency_ms": 3.1728005875010012,
    "wall_s": 0.09434057400005713,
    "empirical_coverage": 0.9903846153846154,
    "decision_counts": {
      "abstain": 75,
      "alert_positive": 18,
      "clear": 11
    },
    "failure_cases_n": 0,
    "failure_cases_sample": [],
    "ece_stream": 0.12332013738804692
  },
  "trl_claim": "TRL5: integrated calibration/conformal prototype validated on real UCI Heart Disease with second independent real dataset UCI WDBC and operational-replay streams (public tabular clinical data; not bedside deployment)",
  "differentiation": "Not readmitcal (no diabetes readmission); not neuropredict/npa (no imaging)."
}

## 4. Discussion and limits

TRL5: integrated calibration/conformal prototype validated on real UCI Heart Disease with second independent real dataset UCI WDBC and operational-replay streams (public tabular clinical data; not bedside deployment) Public-data operational replay — not live hospital/QPU deployment.

## 5. Declarations

Author: Mohammad Parsa Sohrabi. Affiliations: Parsa International Group, Istanbul, Turkey; Petro Pala Toos, Tehran, Iran. Funding: none. COI: none beyond affiliation. Ethics: public de-identified data. AI: editorial packaging only; numbers from executed pipelines.

## Data and code availability

Code: articles-manuscripts/untouched-products/clincal/. Datasets via download scripts; not redistributed.
