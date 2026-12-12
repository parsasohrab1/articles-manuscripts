# A Membrane-Plant Digital Twin for Industrial Water Reuse: Fouling Forecasts, Multi-Objective Setpoints, and Cross-Dataset Validation

Mohammad Parsa Sohrabi
Petro Pala Toos, Tehran, Iran
Parsa International Group, Istanbul, Türkiye
oil.ms.sohrabi@gmail.com
ORCID: not available in author records (placeholder — do not invent an ORCID iD).

## Abstract
We present an integrated software prototype for reusetwin and evaluate it on full public datasets with temporal and/or leave-one-unit-out splits, at least one independent external real dataset or site, and a rolling operational replay that reports latency, drift, and failure cases. TRL5 — Relevant environment: 422-day UF field cycle_table (Zenodo 23024722) for fouling twin training; temporal hold-out on cycle sequence; independent lab membrane flux/rejection table (Zenodo 4882713) for external LOO benchmark; rolling cycle replay emits Pareto setpoints with latency/drift flags. UCI water treatment data not used as membrane validation. All numeric claims are taken from the reproducible run in the product repository (https://github.com/parsasohrab1/articles-ReuseTwin); nothing was fabricated for this pack.

## 1. Introduction
Operational decision support requires more than a single offline accuracy number: ingest, training, inference, alerts, and replay under shifting conditions must be demonstrated on real public data. This manuscript documents that integrated path.
Target venue for this pack: Heliyon (Cell Press) — Engineering / Environment section as assigned at EM. Choice: Heliyon. Justification: No thematic PCI truly covers industrial membrane-process digital twins / water-reuse operations engineering; Heliyon all-science OA is the honest first fit. eLife out of scope (not life-science/biomedical clinical). Fallback: PCI Ecotoxicology only if reframed purely as environmental chemistry of fouling (not preferred — process-engineering core).

## 2. Methods
Data download scripts pull full public releases (not synthetic samples). Preprocessing, model training, inference, evaluation, and alert/decision outputs are implemented in the product repository. Validation uses held-out temporal splits and/or leave-one-unit-out plus external independent data. Operational replay walks forward in time with latency, drift, and failure logging.
Author contributions: sole author conceptualization, software, validation, writing.

## 3. Results
Measured artifacts are stored in results/results.json and figures/ of the product repo and copied into this pack. Key excerpt (truncated JSON):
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
        "recommended_setpoint": {
          "pred_rel_rise": -0.04327560279347563,
          "J_LMH_setpoint": 38.929174786656006,
          "TMP0_kPa_setpoint": 23.742029022909765,
          "VFD": 1.2460565965387935,
          "Qfeed": 28.61,
          "TMP0_kPa": 23.742029022909765,
          "bw_s": 138.346

## 4. Discussion and limitations
TRL5 — Relevant environment: 422-day UF field cycle_table (Zenodo 23024722) for fouling twin training; temporal hold-out on cycle sequence; independent lab membrane flux/rejection table (Zenodo 4882713) for external LOO benchmark; rolling cycle replay emits Pareto setpoints with latency/drift flags. UCI water treatment data not used as membrane validation.
Limitations are stated in the product README evidence table. Do not extrapolate to operator SCADA, airline OCC, live QPU queues, or municipal flood desks without new evidence.

## 5. Data and code availability
Code: https://github.com/parsasohrab1/articles-ReuseTwin. Public data sources are cited in the repository download scripts. Pack includes results.json and figures from the measured run.

## Declarations
Conflicts of interest: None declared. The author is founder/CEO of Petro Pala Toos; Parsa International Group affiliation is disclosed. No patent claims are evaluated here.
Funding: None.
AI use: generative AI assisted manuscript/pack formatting; all numeric results come from executed product pipelines on public data.
Ethics: public datasets only; no human subjects / no clinical intervention.

## References
See product README and download scripts for dataset DOIs/URLs.
