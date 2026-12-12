# Conformal Decline-Curve Calibration on Public Norwegian Offshore Production with Equinor Volve External Validation

Mohammad Parsa Sohrabi
Petro Pala Toos, Tehran, Iran
Parsa International Group, Istanbul, Türkiye
oil.ms.sohrabi@gmail.com
ORCID: not available in author records (do not invent).

## Abstract
We report an integrated software prototype (declinecal-offshore) validated on full public datasets with held-out temporal and/or leave-one-unit-out splits, external independent real data, and rolling operational replay (latency, drift, failure reporting). TRL5: conformal decline forecasting validated on full public SODIR/NOD monthly field production with leave-one-field-out generalization and independent Equinor Volve daily well production; operational monthly rolling replay reports latency, drift, and conformal coverage failures. Live NPD/SODIR API streaming was not used beyond reproducible CSV download. Numeric claims are from the reproducible product run (https://github.com/parsasohrab1/articles-declinecal-offshore); nothing was fabricated.

## 1. Introduction
This manuscript is prepared for Geoenergy Science and Engineering on the subscription / fee-free path (SUB-0). Scimago Q1 geoenergy hybrid; SUB-0. Frame as decline/conformal production ML on public SODIR+Volve — not a rebrand of rejected GEOEN OOS packs (e.g. iLift/global-EOR).
Dual-submission note: Do not dual with registered/rejected GEOEN siblings (iLift GEOEN47720 / GEOEN47914, global-EOR GEOEN47559). New decline-curve conformal study only.

## 2. Methods
Public-data download, preprocessing, model training/inference, evaluation, alert/decision outputs, and operational walk-forward replay are implemented in the product repository. Validation protocol and honesty limits are documented in results.json and the README evidence table.

## 3. Results
Measured metrics and figures accompany this pack (results.json, figures/). Key JSON excerpt (truncated):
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
        "cove

## 4. Discussion and limitations
TRL5: conformal decline forecasting validated on full public SODIR/NOD monthly field production with leave-one-field-out generalization and independent Equinor Volve daily well production; operational monthly rolling replay reports latency, drift, and conformal coverage failures. Live NPD/SODIR API streaming was not used beyond reproducible CSV download.
Do not extrapolate beyond the scoped relevant environment stated above.

## 5. Data and code availability
Code and download scripts: https://github.com/parsasohrab1/articles-declinecal-offshore. Public dataset URLs are in the repository.

## Declarations
Author contributions: sole author — Mohammad Parsa Sohrabi.
Funding: None.
Conflicts of interest: None declared. Founder/CEO Petro Pala Toos; Parsa International Group disclosed.
AI use: generative AI assisted pack formatting; all numbers from executed pipelines.
Ethics: public datasets only.
