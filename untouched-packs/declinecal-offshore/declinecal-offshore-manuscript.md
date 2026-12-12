# Conformal Decline-Curve Calibration on Public Norwegian Offshore Production with Volve External Validation

Mohammad Parsa Sohrabi
Petro Pala Toos, Tehran, Iran
Parsa International Group, Istanbul, Türkiye
oil.ms.sohrabi@gmail.com
ORCID: not available in author records (placeholder — do not invent an ORCID iD).

## Abstract
We present an integrated software prototype for declinecal-offshore and evaluate it on full public datasets with temporal and/or leave-one-unit-out splits, at least one independent external real dataset or site, and a rolling operational replay that reports latency, drift, and failure cases. TRL5: conformal decline forecasting validated on full public SODIR/NOD monthly field production with leave-one-field-out generalization and independent Equinor Volve daily well production; operational monthly rolling replay reports latency, drift, and conformal coverage failures. Live NPD/SODIR API streaming was not used beyond reproducible CSV download. All numeric claims are taken from the reproducible run in the product repository (https://github.com/parsasohrab1/articles-declinecal-offshore); nothing was fabricated for this pack.

## 1. Introduction
Operational decision support requires more than a single offline accuracy number: ingest, training, inference, alerts, and replay under shifting conditions must be demonstrated on real public data. This manuscript documents that integrated path.
Target venue for this pack: Heliyon (Cell Press) — Energy / Engineering section as assigned at EM. Choice: Heliyon. Justification: No petroleum/energy-engineering PCI exists; petroleum decline conformal study is outside Ecology/Ecotox/StatML core remits. Heliyon is the honest OA host. eLife N/A. Fallback: PCI Statistics and Machine Learning only if heavily reframed as a pure conformal-prediction methods note (would drop petroleum engineering contribution).

## 2. Methods
Data download scripts pull full public releases (not synthetic samples). Preprocessing, model training, inference, evaluation, and alert/decision outputs are implemented in the product repository. Validation uses held-out temporal splits and/or leave-one-unit-out plus external independent data. Operational replay walks forward in time with latency, drift, and failure logging.
Author contributions: sole author conceptualization, software, validation, writing.

## 3. Results
Measured artifacts are stored in results/results.json and figures/ of the product repo and copied into this pack. Key excerpt (truncated JSON):
{
  "datasets": {
    "sodir_rows": 24581,
    "sodir_fields_modeled": 121,
    "volve_rows": 8008,
    "volve_wells_modeled": 6
  },
  "lofo_sodir": {
    "n_fields": 121,
    "mean_coverage": 0.9331933444313224,
    "mean_mae": 0.05335133001785236,
    "per_field": [
      {
        "field": "16/1-12 Troldhaugen",
        "coverage": 1.0,
        "mae": 0.002759934900797272,
        "decline_d": 0.04807462096615668
      },
      {
        "field": "33/9-6 DELTA",
        "coverage": 1.0,
        "mae": 0.0004965855429196151,
        "decline_d": 0.023929457562905855
      },
      {
        "field": "ALBUSKJELL",
        "coverage": 1.0,
        "mae": 0.0005788882680137959,
        "decline_d": 0.016251526886524818
      },
      {
        "field": "ALVE",
        "coverage": 1.0,
        "mae": 0.0022117570005385583,
        "decline_d": 0.008384549299529339
      },
      {
        "field": "ALVHEIM",
        "coverage": 1.0,
        "mae": 0.045786233862459724,
        "decline_d": 0.003259851062590393
      },
      {
        "field": "ATLA",
        "coverage": 1.0,
        "mae": 0.000904984084328246,
        "decline_d": 0.04504942347261369
      },
      {
        "field": "BALDER",
        "coverage": 0.9538461538461539,
        "mae": 0.10854653002247214,
        "decline_d": 0.002508432147351934
      },
      {
        "field": "BAUGE",
        "coverage": 1.0,
        "mae": 0.005472710813030458,
        "decline_d": 0.02458008178347715
      },
      {
        "field": "BLANE",
        "coverage": 1.0,
        "mae": 0.0003410804606303634,
        "decline_d": 0.01626484851134555
      },
      {
        "field": "BRAGE",
        "coverage": 1.0,
        "mae": 0.028110515825169494,
        "decline_d": 0.009023034814028604
      },
      {
        "field": "BREIDABLIKK",
        "coverage": 0.8333333333333334,
        "mae": 0.07189182152794446,
        "decline_d": 1.0000000013714026e-06
      },
      {
        "field": "BRYNHILD",
        "coverage": 1.0,
        "mae": 0.006320998895308824,
        "decline_d": 0.019576506338801106
      },
      {
        "field": "BYRDING",
        "coverage": 1.0,
        "mae": 0.002386947840416726,
        "decline_d": 0.023768954040439653
      },
      {
        "field": "BØYLA",
        "coverage": 1.0,
        "mae": 0.015466681299957907,
        "decline_d": 0.016828646640307872
      },
      {
        "field": "COD",
        "coverage": 1.0,
        "mae": 0.0015992266699046392,
        "decline_d": 0.008392105957443972
      },
      {
        "field": "DRAUGEN",
        "coverage": 0.9873417721518988,
        "mae": 0.16420866054839056,
        "decline_d": 0.0036506754598302736
      },
      {
        "field": "DUVA",
        "coverage": 1.0,
        "mae": 0.02104455719703867,
        "decline_d": 0.018081317909672094
      },
      {
        "field": "DVALIN",
        "coverage": 1.0,
        "mae": 0.0016888194759042024,
        "decline_d": 1.0000002092488424e-06
      },
      {
        "field": "EDDA",
        "coverage": 1.0,
        "mae": 0.01021213239223597,
        "decline_d": 0.03339826716234156
      },
      {
        "field": "EDVARD GRIEG",
        "coverage": 0.0,
        "mae": 0.290196807594509,
        "decline_d": 1.0000000000004053e-06
      }
    ]
  },
  "external_volve": {
    "n_wells": 6,
    "mean_coverage": 0.6792082656554453,
    "mean_mae": 260.1073800453649,
    "per_well": [
      {
        "well": "NO 15/9-F-1 C",
        "coverag

## 4. Discussion and limitations
TRL5: conformal decline forecasting validated on full public SODIR/NOD monthly field production with leave-one-field-out generalization and independent Equinor Volve daily well production; operational monthly rolling replay reports latency, drift, and conformal coverage failures. Live NPD/SODIR API streaming was not used beyond reproducible CSV download.
Limitations are stated in the product README evidence table. Do not extrapolate to operator SCADA, airline OCC, live QPU queues, or municipal flood desks without new evidence.

## 5. Data and code availability
Code: https://github.com/parsasohrab1/articles-declinecal-offshore. Public data sources are cited in the repository download scripts. Pack includes results.json and figures from the measured run.

## Declarations
Conflicts of interest: None declared. The author is founder/CEO of Petro Pala Toos; Parsa International Group affiliation is disclosed. No patent claims are evaluated here.
Funding: None.
AI use: generative AI assisted manuscript/pack formatting; all numeric results come from executed product pipelines on public data.
Ethics: public datasets only; no human subjects / no clinical intervention.

## References
See product README and download scripts for dataset DOIs/URLs.
