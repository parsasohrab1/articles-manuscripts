# Diagnostic Triage Ranking with Conformal Abstention: Real UCI Acute Inflammations and External Heart Disease Replay

Target: International Journal of Medical Informatics

Mohammad Parsa Sohrabi
Parsa International Group, Istanbul, Turkey
Petro Pala Toos, Tehran, Iran
oil.ms.sohrabi@gmail.com
ORCID: not available in author records (do not invent)

## Abstract

Integrated TRL5 prototype: Diagnostic Triage Ranking with Conformal Abstention. Full public datasets, held-out/temporal/unit protocols, second independent real dataset, operational replay. Claim: TRL5: integrated diagnostic-triage prototype validated on real UCI Acute Inflammations with external real UCI Heart Disease ranking/replay (public data; not ED deployment)

## Keywords

diagnostic triage, conformal abstention, medical informatics, UCI Acute Inflammations, decision support

## 1. Introduction

Triage ranking + conformal abstention on real acute-inflammation table with Heart external replay. Not clincal (triage≠calibration). Not riskstrat (acute triage≠diabetes acuity strata).

## 2. Methods

See product README + results.json for downloads, splits, conformal rules, ops-replay.

## 3. Results

From results/results.json:
{
  "primary_dataset": {
    "name": "UCI Acute Inflammations (full)",
    "n": 120,
    "n_pos": 90
  },
  "models": {
    "acute|logit": {
      "auc": 1.0,
      "ci": [
        0.9999999999999999,
        1.0
      ],
      "ece": 0.03463316973979194
    },
    "acute|rf": {
      "auc": 1.0,
      "ci": [
        0.9999999999999999,
        1.0
      ],
      "ece": 0.017769493794528225
    }
  },
  "external_dataset": {
    "dataset": "UCI Heart Cleveland full",
    "n": 297,
    "heldout_auc": 0.9029017857142857,
    "ci": [
      0.8405207944407221,
      0.9562309639764996
    ],
    "ece": 0.09623051293618984
  },
  "ops_replay_heart": {
    "n_stream": 108,
    "mean_latency_ms": 1.4966061999989695,
    "p95_latency_ms": 2.5447798874985494,
    "wall_s": 0.14405461800004105,
    "empirical_coverage": 0.9907407407407407,
    "decision_counts": {
      "abstain_review": 80,
      "triage_high": 14,
      "triage_low": 14
    },
    "failure_cases_n": 0,
    "top_rank_precision_at_5": 1.0
  },
  "ops_replay_acute": {
    "n_stream": 34,
    "mean_latency_ms": 0.6674418375041569,
    "p95_latency_ms": 1.1408282824999103,
    "wall_s": 0.023101713000073687,
    "empirical_coverage": 0.7941176470588235,
    "decision_counts": {
      "triage_high": 27,
      "abstain_review": 7
    },
    "failure_cases_n": 0,
    "top_rank_precision_at_5": 1.0
  },
  "trl_claim": "TRL5: integrated diagnostic-triage prototype validated on real UCI Acute Inflammations with external real UCI Heart Disease ranking/replay (public data; not ED deployment)",
  "differentiation": "Not riskstrat (no diabetes 130 risk strata); not clincal (triage ranking not calibration-first)."
}

## 4. Discussion and limits

TRL5: integrated diagnostic-triage prototype validated on real UCI Acute Inflammations with external real UCI Heart Disease ranking/replay (public data; not ED deployment) Public-data operational replay — not live hospital/QPU deployment.

## 5. Declarations

Author: Mohammad Parsa Sohrabi. Affiliations: Parsa International Group, Istanbul, Turkey; Petro Pala Toos, Tehran, Iran. Funding: none. COI: none beyond affiliation. Ethics: public de-identified data. AI: editorial packaging only; numbers from executed pipelines.

## Data and code availability

Code: articles-manuscripts/untouched-products/diagtriage/. Datasets via download scripts; not redistributed.
