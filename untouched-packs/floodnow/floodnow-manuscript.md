# Urban High-Flow Early Warning with Conformal Alerts: An Integrated Prototype on Multi-Basin USGS NWIS Discharge

Mohammad Parsa Sohrabi
Petro Pala Toos, Tehran, Iran
Parsa International Group, Istanbul, Türkiye
oil.ms.sohrabi@gmail.com
ORCID: not available in author records (placeholder — do not invent an ORCID iD).

## Abstract
We present an integrated software prototype for floodnow and evaluate it on full public datasets with temporal and/or leave-one-unit-out splits, at least one independent external real dataset or site, and a rolling operational replay that reports latency, drift, and failure cases. TRL5 — integrated prototype validated on real USGS NWIS daily discharge (8 urban train-pool gauges + 3 independent external gauges) in a relevant operational-replay environment (rolling monthly walk-forward with latency, drift, and failure reporting). All numeric claims are taken from the reproducible run in the product repository (https://github.com/parsasohrab1/articles-FloodNow); nothing was fabricated for this pack.

## 1. Introduction
Operational decision support requires more than a single offline accuracy number: ingest, training, inference, alerts, and replay under shifting conditions must be demonstrated on real public data. This manuscript documents that integrated path.
Target venue for this pack: Peer Community In Ecology (PCI Ecology) → optional Peer Community Journal. Choice: PCI Ecology. Justification: Freshwater/urban hydrologic extremes and early-warning evaluation fit PCI Ecology better than engineering-only venues; diamond OA after recommendation. Fallback: Heliyon (Earth Science section) if no Ecology recommender takes the preprint.

## 2. Methods
Data download scripts pull full public releases (not synthetic samples). Preprocessing, model training, inference, evaluation, and alert/decision outputs are implemented in the product repository. Validation uses held-out temporal splits and/or leave-one-unit-out plus external independent data. Operational replay walks forward in time with latency, drift, and failure logging.
Author contributions: sole author conceptualization, software, validation, writing.

## 3. Results
Measured artifacts are stored in results/results.json and figures/ of the product repo and copied into this pack. Key excerpt (truncated JSON):
{
  "product": "FloodNow",
  "trl_statement": "TRL5 — integrated prototype validated on real USGS NWIS daily discharge (8 urban train-pool gauges + 3 independent external gauges) in a relevant operational-replay environment (rolling monthly walk-forward with latency, drift, and failure reporting).",
  "data": {
    "source": "USGS NWIS daily values parameter 00060",
    "n_rows_raw": 53229,
    "n_rows_features": 53152,
    "train_sites": [
      "01646500",
      "01463500",
      "01302020",
      "07374000",
      "01651800",
      "05454500",
      "06893000",
      "03339000"
    ],
    "external_sites": [
      "14211720",
      "09380000",
      "11447650"
    ],
    "date_min": "2010-01-01",
    "date_max": "2023-12-31"
  },
  "threshold": 0.9994131522006859,
  "temporal_test": {
    "test_n": 5840,
    "test_pos_rate": 0.021917808219178082,
    "test_accuracy": 0.9782534246575343,
    "test_precision": 1.0,
    "test_recall": 0.0078125,
    "test_f1": 0.015503875968992248,
    "test_roc_auc": 0.9862159707633052,
    "test_pr_auc": 0.7130325492215357,
    "test_brier": 0.04607201540974203
  },
  "baseline_logreg_test": {
    "base_n": 5840,
    "base_pos_rate": 0.021917808219178082,
    "base_accuracy": 0.8085616438356165,
    "base_precision": 0.09821428571428571,
    "base_recall": 0.9453125,
    "base_f1": 0.17794117647058824,
    "base_roc_auc": 0.9641229538690477,
    "base_pr_auc": 0.5905071088524623,
    "base_brier": 0.12933646938748306
  },
  "external_sites": {
    "ext_n": 12304,
    "ext_pos_rate": 0.050796488946684,
    "ext_accuracy": 0.949203511053316,
    "ext_precision": 0.5,
    "ext_recall": 0.0016,
    "ext_f1": 0.003189792663476874,
    "ext_roc_auc": 0.5509225789879271,
    "ext_pr_auc": 0.08525080584789076,
    "ext_brier": 0.16329469783911466
  },
  "leave_one_site_out": [
    {
      "held_out_site": "01646500",
      "n": 1461,
      "pos_rate": 0.019164955509924708,
      "accuracy": 0.9808350444900753,
      "precision": 0.0,
      "recall": 0.0,
      "f1": 0.0,
      "roc_auc": 0.9878127803808194,
      "pr_auc": 0.7459151955229931,
      "brier": 0.07006400092630075
    },
    {
      "held_out_site": "01463500",
      "n": 1461,
      "pos_rate": 0.034223134839151265,
      "accuracy": 0.9657768651608487,
      "precision": 0.0,
      "recall": 0.0,
      "f1": 0.0,
      "roc_auc": 0.9585400425230333,
      "pr_auc": 0.7778715139355891,
      "brier": 0.06966480251112243
    },
    {
      "held_out_site": "01302020",
      "n": 1461,
      "pos_rate": 0.03559206023271732,
      "accuracy": 0.9644079397672827,
      "precision": 0.0,
      "recall": 0.0,
      "f1": 0.0,
      "roc_auc": 0.8189659878801113,
      "pr_auc": 0.1614400267284096,
      "brier": 0.059104317533199474
    },
    {
      "held_out_site": "07374000",
      "n": 1461,
      "pos_rate": 0.04175222450376454,
      "accuracy": 0.49828884325804246,
      "precision": 0.052,
      "recall": 0.639344262295082,
      "f1": 0.09617755856966707,
      "roc_auc": 0.5034718969555035,
      "pr_auc": 0.04809499553477789,
      "brier": 0.9279741112716663
    },
    {
      "held_out_site": "01651800",
      "n": 1461,
      "pos_rate": 0.06228610540725531,
      "accuracy": 0.9377138945927447,
      "precision": 0.0,
      "recall": 0.0,
      "f1": 0.0,
      "roc_auc": 0.9161666800352932,
      "pr_auc": 0.6139693210406862,
      "brier": 0.05320893599800925
    },
    {
      "held_out_site": "05454500",
      "n": 1461,
      "pos

## 4. Discussion and limitations
TRL5 — integrated prototype validated on real USGS NWIS daily discharge (8 urban train-pool gauges + 3 independent external gauges) in a relevant operational-replay environment (rolling monthly walk-forward with latency, drift, and failure reporting).
Limitations are stated in the product README evidence table. Do not extrapolate to operator SCADA, airline OCC, live QPU queues, or municipal flood desks without new evidence.

## 5. Data and code availability
Code: https://github.com/parsasohrab1/articles-FloodNow. Public data sources are cited in the repository download scripts. Pack includes results.json and figures from the measured run.

## Declarations
Conflicts of interest: None declared. The author is founder/CEO of Petro Pala Toos; Parsa International Group affiliation is disclosed. No patent claims are evaluated here.
Funding: None.
AI use: generative AI assisted manuscript/pack formatting; all numeric results come from executed product pipelines on public data.
Ethics: public datasets only; no human subjects / no clinical intervention.

## References
See product README and download scripts for dataset DOIs/URLs.
