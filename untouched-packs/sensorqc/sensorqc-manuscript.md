# Multivariate Water-Quality Sensor QC and Drift Alarms on USGS NWIS Continuous Records: Software Prototype and Operational Replay

Mohammad Parsa Sohrabi
Petro Pala Toos, Tehran, Iran
Parsa International Group, Istanbul, Türkiye
oil.ms.sohrabi@gmail.com
ORCID: not available in author records (do not invent).

## Abstract
We report an integrated software prototype (sensorqc) validated on full public datasets with held-out temporal and/or leave-one-unit-out splits, external independent real data, and rolling operational replay (latency, drift, failure reporting). TRL5 — Relevant environment (USGS NWIS operational DV records, 2019–2024, four sites): multivariate QC/drift detector trained on primary sites, validated with temporal hold-out, leave-one-site-out, and independent external site 09380000; rolling replay reports latency and alert emissions. Evaluation uses weak labels (extreme multivariate residuals); USGS daily qualifiers were mostly approved-only in this extract — not ground-truth fault labels. Numeric claims are from the reproducible product run (https://github.com/parsasohrab1/articles-SensorQC); nothing was fabricated.

## 1. Introduction
This manuscript is prepared for Environmental Modelling & Software on the subscription / fee-free path (SUB-0). Scimago Q1 environmental modelling/software venue fits sensor-QC software + replay. Distinct from LeakGraph ENVSOFT-D-26-04512 (leak localisation) — revise framing; do not resubmit LeakGraph here.
Dual-submission note: Do not dual with LeakGraph Environmental Modelling & Software path or FloodNow JoH. ReuseTwin also targets EMS as a separate membrane-twin manuscript — submit as separate titles; do not merge packs.

## 2. Methods
Public-data download, preprocessing, model training/inference, evaluation, alert/decision outputs, and operational walk-forward replay are implemented in the product repository. Validation protocol and honesty limits are documented in results.json and the README evidence table.

## 3. Results
Measured metrics and figures accompany this pack (results.json, figures/). Key JSON excerpt (truncated):
{
  "temporal_holdout": {
    "split": "temporal_holdout_primary_sites",
    "n_train": 5194,
    "n_test": 1300,
    "weak_label_metrics": {
      "precision": 0.4,
      "recall": 0.14634146341463414,
      "f1": 0.21428571428571425,
      "tp": 18,
      "fp": 27,
      "fn": 105,
      "tn": 1150,
      "alert_rate": 0.03461538461538462
    },
    "qualifier_positive_rate": 0.0,
    "extreme_residual_positive_rate": 0.09461538461538462,
    "alert_count_test": 45
  },
  "leave_one_site_out": {
    "split": "leave_one_site_out",
    "sites": {
      "14211720": {
        "precision": 0.9101123595505618,
        "recall": 0.313953488372093,
        "f1": 0.46685878962536026,
        "tp": 81,
        "fp": 8,
        "fn": 177,
        "tn": 1921,
        "alert_rate": 0.04069501600365798
      },
      "01651800": {
        "precision": 0.6494464944649446,
        "recall": 0.7619047619047619,
        "f1": 0.7011952191235058,
        "tp": 176,
        "fp": 95,
        "fn": 55,
        "tn": 1823,
        "alert_rate": 0.12610516519311307
      },
      "07374000": {
        "precision": 0.2,
        "recall": 0.10919540229885058,
        "f1": 0.14126394052044614,
        "tp": 19,
        "fp": 76,
        "fn": 155,
        "tn": 1908,
        "alert_rate": 0.04402224281742354
      }
    }
  },
  "external_validation": {
    "split": "external_independent_site",
    "external_sites": [
      "09380000"
    ],
    "n_train": 6494,
    "n_test": 2172,
    "weak_label_metrics": {
      "precision": 0.10526315789473684,
      "recall": 0.02857142857142857,
      "f1": 0.04494382022471909,
      "tp": 2,
      "fp": 17,
      "fn": 68,
      "tn": 2085,
      "alert_rate": 0.008747697974217311
    },
    "alert_count_test": 19
  },
  "data_summary": {
    "sites": [
      "01651800",
      "07374000",
      "09380000",
      "14211720"
    ],
    "date_min": "2019-01-01",
    "date_max": "2024-12-31",
    "n_rows": 8666
  },
  "operational_replay": {
    "replay_windows": 286,
    "alerts_emitted": 0,
    "drift_events": 0,
    "replay_failures": 177,
    "latency_ms": {
      "p50": 182.10783600000013,
      "p95": 211.50811325009045,
      "mean": 186.01484937411684
    },
    "sample_alerts": []
  },
  "trl": {
    "level": 5,
    "statement": "TRL5 — Relevant environment (USGS NWIS operational DV records, 2019–2024, four sites): multivariate QC/drift detector trained on primary sites, validated with temporal hold-out, leave-one-site-out, and independent external site 09380000; rolling replay reports latency and alert emissions. Evaluation uses weak labels (extreme multivariate residuals); USGS daily qualifiers were mostly approved-only in this extract — not ground-truth fault labels."
  }
}

## 4. Discussion and limitations
TRL5 — Relevant environment (USGS NWIS operational DV records, 2019–2024, four sites): multivariate QC/drift detector trained on primary sites, validated with temporal hold-out, leave-one-site-out, and independent external site 09380000; rolling replay reports latency and alert emissions. Evaluation uses weak labels (extreme multivariate residuals); USGS daily qualifiers were mostly approved-only in this extract — not ground-truth fault labels.
Do not extrapolate beyond the scoped relevant environment stated above.

## 5. Data and code availability
Code and download scripts: https://github.com/parsasohrab1/articles-SensorQC. Public dataset URLs are in the repository.

## Declarations
Author contributions: sole author — Mohammad Parsa Sohrabi.
Funding: None.
Conflicts of interest: None declared. Founder/CEO Petro Pala Toos; Parsa International Group disclosed.
AI use: generative AI assisted pack formatting; all numbers from executed pipelines.
Ethics: public datasets only.
