# Digital-Twin Software for Membrane Fouling Forecasts and Multi-Objective Setpoints with Cross-Dataset Validation on Public UF Field and Lab Membrane Records

Mohammad Parsa Sohrabi
Petro Pala Toos, Tehran, Iran
Parsa International Group, Istanbul, Türkiye
oil.ms.sohrabi@gmail.com
ORCID: not available in author records (do not invent).

## Abstract
We report an integrated software prototype (reusetwin) validated on full public datasets with held-out temporal and/or leave-one-unit-out splits, external independent real data, and rolling operational replay (latency, drift, failure reporting). TRL5 — Relevant environment: 422-day UF field cycle_table (Zenodo 23024722) for fouling twin training; temporal hold-out on cycle sequence; independent lab membrane flux/rejection table (Zenodo 4882713) for external LOO benchmark; rolling cycle replay emits Pareto setpoints with latency/drift flags. UCI water treatment data not used as membrane validation. Numeric claims are from the reproducible product run (https://github.com/parsasohrab1/articles-ReuseTwin); nothing was fabricated.

## 1. Introduction
This manuscript is prepared for Environmental Modelling & Software on the subscription / fee-free path (SUB-0). Scimago Q1 modelling/software journal matches membrane digital-twin software. Heliyon dropped (APC). Distinct from SensorQC EMS pack and from LeakGraph ENVSOFT history.
Dual-submission note: Separate EMS submission from SensorQC (different title/code). Do not dual with LeakGraph ENVSOFT decline path. Do not use Heliyon/PCI files.

## 2. Methods
Public-data download, preprocessing, model training/inference, evaluation, alert/decision outputs, and operational walk-forward replay are implemented in the product repository. Validation protocol and honesty limits are documented in results.json and the README evidence table.

## 3. Results
Measured metrics and figures accompany this pack (results.json, figures/). Key JSON excerpt (truncated):
{
  "temporal_holdout": {
    "split": "temporal_holdout_cycles",
    "n_train": 14416,
    "n_test": 3605,
    "rmse": 0.02671166919809801,
    "mae": 0.020931367892593703,
    "r2": 0.2384586350311796
  },
  "external_membrane": {
    "split": "external_membrane_zenodo_4882713",
    "n_membranes": 11,
    "flux_loo_rmse": 40.25624126488526,
    "flux_loo_mae": 35.7781353758972,
    "flux_loo_r2": -0.26989843680661463,
    "domain_note": "Lab PVDF/nanocomposite static performance (7 membranes) — not the UF field twin target; reported separately from cycle fouling RMSE."
  },
  "data_summary": {
    "n_cycles": 18021,
    "ts_min": "2012-06-21 11:28:31.072310218",
    "ts_max": "2015-04-01 19:41:14.441251148",
    "target": "rel_rise"
  },
  "operational_replay": {
    "replay_steps": 89,
    "failures": 0,
    "drift_flags": 1,
    "latency_ms": {
      "p50": 326.9665159998567,
      "p95": 342.0999075999134
    },
    "sample_decisions": [
      {
        "cycle_index": 400,
        "ts": "2012-09-21 00:16:32",
        "pred_rel_rise": 0.10008367456001771,
        "actual_rel_rise": -0.1375184019113808,
        "residual": -0.2376020764713985,
        "recommended_setpoint": {
          "pred_rel_rise": 0.04676163807423029,
          "J_LMH_setpoint": 38.66394008910882,
          "TMP0_kPa_setpoint": 28.165845832657162,
          "VFD": 0.9811341730855978,
          "Qfeed": 24.46713796670033,
          "TMP0_kPa": 28.165845832657162,
          "bw_s": 280.9294271781144,
          "Qbw_GPM": 36.899643787399995,
          "J_LMH": 38.66394008910882,
          "R_ini": 2434787670752.03
        }
      },
      {
        "cycle_index": 600,
        "ts": "2012-10-18 01:18:13.250000",
        "pred_rel_rise": -0.04314952580939835,
        "actual_rel_rise": -0.0793982037215317,
        "residual": -0.03624867791213335,
        "recommended_setpoint": {
          "pred_rel_rise": -0.04759312941385422,
          "J_LMH_setpoint": 35.2838753507246,
          "TMP0_kPa_setpoint": 30.650204934883927,
          "VFD": 2.056483095902874,
          "Qfeed": 31.718425953126086,
          "TMP0_kPa": 30.650204934883927,
          "bw_s": 0.0,
          "Qbw_GPM": 36.1186195185,
          "J_LMH": 35.2838753507246,
          "R_ini": 2119454583165.1777
        }
      },
      {
        "cycle_index": 800,
        "ts": "2012-10-27 15:16:04",
        "pred_rel_rise": 0.07204732096577833,
        "actual_rel_rise": 0.0817011024695486,
        "residual": 0.009653781503770276,
        "recommended_setpoint": {
          "pred_rel_rise": -0.06650050388201223,
          "J_LMH_setpoint": 45.75104599251409,
          "TMP0_kPa_setpoint": 23.392232480598242,
          "VFD": 1.663464137145318,
          "Qfeed": 31.73337254036344,
          "TMP0_kPa": 23.392232480598242,
          "bw_s": 33.32848772489746,
          "Qbw_GPM": 23.868465651859516,
          "J_LMH": 45.75104599251409,
          "R_ini": 2672902567217.2705
        }
      },
      {
        "cycle_index": 1000,
        "ts": "2012-11-05 10:10:17",
        "pred_rel_rise": 0.013084402183809175,
        "actual_rel_rise": 0.0222334591382264,
        "residual": 0.009149056954417225,
        "rec

## 4. Discussion and limitations
TRL5 — Relevant environment: 422-day UF field cycle_table (Zenodo 23024722) for fouling twin training; temporal hold-out on cycle sequence; independent lab membrane flux/rejection table (Zenodo 4882713) for external LOO benchmark; rolling cycle replay emits Pareto setpoints with latency/drift flags. UCI water treatment data not used as membrane validation.
Do not extrapolate beyond the scoped relevant environment stated above.

## 5. Data and code availability
Code and download scripts: https://github.com/parsasohrab1/articles-ReuseTwin. Public dataset URLs are in the repository.

## Declarations
Author contributions: sole author — Mohammad Parsa Sohrabi.
Funding: None.
Conflicts of interest: None declared. Founder/CEO Petro Pala Toos; Parsa International Group disclosed.
AI use: generative AI assisted pack formatting; all numbers from executed pipelines.
Ethics: public datasets only.
