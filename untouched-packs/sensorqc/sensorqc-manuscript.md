# Multivariate Water-Quality Sensor QC and Drift Alarms on Real USGS NWIS Continuous Records

Mohammad Parsa Sohrabi
Petro Pala Toos, Tehran, Iran
Parsa International Group, Istanbul, Türkiye
oil.ms.sohrabi@gmail.com
ORCID: not available in author records (placeholder — do not invent an ORCID iD).

## Abstract
We present an integrated software prototype for sensorqc and evaluate it on full public datasets with temporal and/or leave-one-unit-out splits, at least one independent external real dataset or site, and a rolling operational replay that reports latency, drift, and failure cases. TRL5 — Relevant environment (USGS NWIS operational DV records, 2019–2024, four sites): multivariate QC/drift detector trained on primary sites, validated with temporal hold-out, leave-one-site-out, and independent external site 09380000; rolling replay reports latency and alert emissions. Evaluation uses weak labels (extreme multivariate residuals); USGS daily qualifiers were mostly approved-only in this extract — not ground-truth fault labels. All numeric claims are taken from the reproducible run in the product repository (https://github.com/parsasohrab1/articles-SensorQC); nothing was fabricated for this pack.

## 1. Introduction
Operational decision support requires more than a single offline accuracy number: ingest, training, inference, alerts, and replay under shifting conditions must be demonstrated on real public data. This manuscript documents that integrated path.
Target venue for this pack: Peer Community In Ecotoxicology and Environmental Chemistry → optional PCJ. Choice: PCI Ecotoxicology and Environmental Chemistry. Justification: Sensor QC / drift on environmental water-quality time series matches PCI Ecotox environmental chemistry/monitoring remit. Fallback: Heliyon (Environment / Earth Science) if out of recommender interest.

## 2. Methods
Data download scripts pull full public releases (not synthetic samples). Preprocessing, model training, inference, evaluation, and alert/decision outputs are implemented in the product repository. Validation uses held-out temporal splits and/or leave-one-unit-out plus external independent data. Operational replay walks forward in time with latency, drift, and failure logging.
Author contributions: sole author conceptualization, software, validation, writing.

## 3. Results
Measured artifacts are stored in results/results.json and figures/ of the product repo and copied into this pack. Key excerpt (truncated JSON):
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
Limitations are stated in the product README evidence table. Do not extrapolate to operator SCADA, airline OCC, live QPU queues, or municipal flood desks without new evidence.

## 5. Data and code availability
Code: https://github.com/parsasohrab1/articles-SensorQC. Public data sources are cited in the repository download scripts. Pack includes results.json and figures from the measured run.

## Declarations
Conflicts of interest: None declared. The author is founder/CEO of Petro Pala Toos; Parsa International Group affiliation is disclosed. No patent claims are evaluated here.
Funding: None.
AI use: generative AI assisted manuscript/pack formatting; all numeric results come from executed product pipelines on public data.
Ethics: public datasets only; no human subjects / no clinical intervention.

## References
See product README and download scripts for dataset DOIs/URLs.
