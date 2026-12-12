# Operational Flight-Delay Risk Classification on Full BTS On-Time Performance: Temporal, Carrier-Held-Out, and Cross-Season Validation with Daily Replay

Mohammad Parsa Sohrabi
Petro Pala Toos, Tehran, Iran
Parsa International Group, Istanbul, Türkiye
oil.ms.sohrabi@gmail.com
ORCID: not available in author records (do not invent).

## Abstract
We report an integrated software prototype (flightdelay) validated on full public datasets with held-out temporal and/or leave-one-unit-out splits, external independent real data, and rolling operational replay (latency, drift, failure reporting). TRL5: departure delay (>15 min) classification validated on full BTS On-Time Performance months Jan and Jul 2023 with temporal day holdout within January, independent July season external test, leave-one-carrier-out checks, and daily rolling operational replay with latency/drift/failure reporting. Numeric claims are from the reproducible product run (https://github.com/parsasohrab1/articles-FlightDelay); nothing was fabricated.

## 1. Introduction
This manuscript is prepared for Safety Science on the subscription / fee-free path (SUB-0). Scimago Q1 safety research; delay ops risk / alert replay fits Safety Science. Prefer over EAAI to avoid traffic with registered xai-clinical. Distinct from AvGuard NTSB Safety Science pack.
Dual-submission note: Do not dual with AvGuard Safety Science pack (NTSB claims). Do not open a second EAAI track while xai-clinical EAAI-26-40341 is registered. Fallback EAAI only as a different title after Safety Science decision.

## 2. Methods
Public-data download, preprocessing, model training/inference, evaluation, alert/decision outputs, and operational walk-forward replay are implemented in the product repository. Validation protocol and honesty limits are documented in results.json and the README evidence table.

## 3. Results
Measured metrics and figures accompany this pack (results.json, figures/). Key JSON excerpt (truncated):
{
  "datasets": {
    "jan_rows": 527197,
    "july_rows": 585058
  },
  "temporal_holdout_jan": {
    "train_rows": 355299,
    "test_rows": 171898,
    "split": "jan_early_days_vs_late_days",
    "accuracy": 0.8152101827828131,
    "roc_auc": 0.6201186834001029,
    "positive_rate": 0.18238141223283574
  },
  "external_july": {
    "train_month": "2023-01",
    "test_month": "2023-07",
    "test_rows": 585058,
    "accuracy": 0.7215626484895514,
    "roc_auc": 0.6454306607749668,
    "positive_rate": 0.2795791186514841
  },
  "leave_one_carrier_out": {
    "n_carriers": 12,
    "mean_roc_auc": 0.6269506411804676,
    "per_carrier": [
      {
        "held_carrier": "WN",
        "accuracy": 0.7840530647070156,
        "roc_auc": 0.6876357047628493,
        "positive_rate": 0.21594693529298434
      },
      {
        "held_carrier": "DL",
        "accuracy": 0.7995135650841855,
        "roc_auc": 0.6194132951311977,
        "positive_rate": 0.19415740603878043
      },
      {
        "held_carrier": "AA",
        "accuracy": 0.8043537452010783,
        "roc_auc": 0.6274264168564029,
        "positive_rate": 0.19564625479892178
      },
      {
        "held_carrier": "UA",
        "accuracy": 0.7855334925671099,
        "roc_auc": 0.649700337712247,
        "positive_rate": 0.21446650743289009
      },
      {
        "held_carrier": "OO",
        "accuracy": 0.8129108272355203,
        "roc_auc": 0.5720475988733622,
        "positive_rate": 0.18708917276447973
      },
      {
        "held_carrier": "YX",
        "accuracy": 0.8769179591667013,
        "roc_auc": 0.6558721131036674,
        "positive_rate": 0.12308204083329868
      },
      {
        "held_carrier": "B6",
        "accuracy": 0.7474540865175385,
        "roc_auc": 0.644547991414369,
        "positive_rate": 0.25254591348246147
      },
      {
        "held_carrier": "NK",
        "accuracy": 0.7218006370620199,
        "roc_auc": 0.6328219586738653,
        "positive_rate": 0.27819936293798014
      },
      {
        "held_carrier": "AS",
        "accuracy": 0.8195767468204521,
        "roc_auc": 0.5654036005270491,
        "positive_rate": 0.1804232531795479
      },
      {
        "held_carrier": "MQ",
        "accuracy": 0.8269577080491133,
        "roc_auc": 0.5998241141811305,
        "positive_rate": 0.17304229195088677
      },
      {
        "held_carrier": "9E",
        "accuracy": 0.8207008475085652,
        "roc_auc": 0.6230450041568989,
        "positive_rate": 0.17929915249143474
      },
      {
        "held_carrier": "OH",
        "accuracy": 0.8791295746785361,
        "roc_auc": 0.6456695587725712,
        "positive_rate": 0.1208704253214639
      }
    ]
  },
  "operational_daily_replay": {
    "replay_days": 14,
    "mean_latency_ms": 1304.4677572856926,
    "p95_latency_ms": 1628.4931434999862,
    "mean_daily_roc_auc": 0.6244114316968925,
    "delay_rate_drift_std_last_week": 0.033285368956359876,
    "high_delay_low_skill_alerts": 0,
    "fit_failures": 0
  },
  "delay_alerts_last_day": {
    "count": 0,
    "samples": []
  },
  "trl_scope": "TRL5: departure delay (>15 min) classification validated on full BTS On-Time Performance months Jan and

## 4. Discussion and limitations
TRL5: departure delay (>15 min) classification validated on full BTS On-Time Performance months Jan and Jul 2023 with temporal day holdout within January, independent July season external test, leave-one-carrier-out checks, and daily rolling operational replay with latency/drift/failure reporting.
Do not extrapolate beyond the scoped relevant environment stated above.

## 5. Data and code availability
Code and download scripts: https://github.com/parsasohrab1/articles-FlightDelay. Public dataset URLs are in the repository.

## Declarations
Author contributions: sole author — Mohammad Parsa Sohrabi.
Funding: None.
Conflicts of interest: None declared. Founder/CEO Petro Pala Toos; Parsa International Group disclosed.
AI use: generative AI assisted pack formatting; all numbers from executed pipelines.
Ethics: public datasets only.
