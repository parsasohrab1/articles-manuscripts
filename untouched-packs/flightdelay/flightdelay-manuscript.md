# Operational Flight-Delay Classification on Full BTS On-Time Performance Months: Temporal, Carrier-Held-Out, and Cross-Season Validation

Mohammad Parsa Sohrabi
Petro Pala Toos, Tehran, Iran
Parsa International Group, Istanbul, Türkiye
oil.ms.sohrabi@gmail.com
ORCID: not available in author records (placeholder — do not invent an ORCID iD).

## Abstract
We present an integrated software prototype for flightdelay and evaluate it on full public datasets with temporal and/or leave-one-unit-out splits, at least one independent external real dataset or site, and a rolling operational replay that reports latency, drift, and failure cases. TRL5: departure delay (>15 min) classification validated on full BTS On-Time Performance months Jan and Jul 2023 with temporal day holdout within January, independent July season external test, leave-one-carrier-out checks, and daily rolling operational replay with latency/drift/failure reporting. All numeric claims are taken from the reproducible run in the product repository (https://github.com/parsasohrab1/articles-FlightDelay); nothing was fabricated for this pack.

## 1. Introduction
Operational decision support requires more than a single offline accuracy number: ingest, training, inference, alerts, and replay under shifting conditions must be demonstrated on real public data. This manuscript documents that integrated path.
Target venue for this pack: Peer Community In Statistics and Machine Learning → optional PCJ. Choice: PCI Statistics and Machine Learning. Justification: Core contribution is supervised classification with temporal/carrier external validation and operational replay — squarely within PCI StatML. Fallback: Heliyon (Computer Science / Decision Sciences) if no StatML recommender handles it.

## 2. Methods
Data download scripts pull full public releases (not synthetic samples). Preprocessing, model training, inference, evaluation, and alert/decision outputs are implemented in the product repository. Validation uses held-out temporal splits and/or leave-one-unit-out plus external independent data. Operational replay walks forward in time with latency, drift, and failure logging.
Author contributions: sole author conceptualization, software, validation, writing.

## 3. Results
Measured artifacts are stored in results/results.json and figures/ of the product repo and copied into this pack. Key excerpt (truncated JSON):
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
  "trl_scope": "TRL5: departure delay (>15 min) classification validated on full BTS On-Time Performance months Jan and Jul 2023 with temporal day holdout within January, independent July season external test, leave-one-carrier-out checks, and daily rolling operational replay with latency/drift/failure reporting."
}

## 4. Discussion and limitations
TRL5: departure delay (>15 min) classification validated on full BTS On-Time Performance months Jan and Jul 2023 with temporal day holdout within January, independent July season external test, leave-one-carrier-out checks, and daily rolling operational replay with latency/drift/failure reporting.
Limitations are stated in the product README evidence table. Do not extrapolate to operator SCADA, airline OCC, live QPU queues, or municipal flood desks without new evidence.

## 5. Data and code availability
Code: https://github.com/parsasohrab1/articles-FlightDelay. Public data sources are cited in the repository download scripts. Pack includes results.json and figures from the measured run.

## Declarations
Conflicts of interest: None declared. The author is founder/CEO of Petro Pala Toos; Parsa International Group affiliation is disclosed. No patent claims are evaluated here.
Funding: None.
AI use: generative AI assisted manuscript/pack formatting; all numeric results come from executed product pipelines on public data.
Ethics: public datasets only; no human subjects / no clinical intervention.

## References
See product README and download scripts for dataset DOIs/URLs.
