Intelligent Analysis of Diagnostic-Kit qPCR Curves: Software Validation in a Simulated Relevant Environment with Honest Limits on Clinical TRL
Mohammad Parsa Sohrabi
Parsa International Group, Istanbul, Türkiye

Target journal: Computer Methods and Programs in Biomedicine (Scimago Q1 relevant category; hybrid subscription / no APC).
OA selection: At acceptance / rights form: choose subscription / publish under the subscription model (NOT Gold OA / NOT Open Access). Hybrid SUB-0 → USD 0 APC. Do not select Gold OA; Iran is not on Research4Life Group A/B so automatic R4L OA waiver does not apply.
Editor note: Replace SLAS Q2 plan. Keep SIMULATED validation honesty (14/14 criteria PASS). Distinct from registered persian-discharge CMPB-D-26-10836.

Corresponding author: oil.ms.sohrabi@gmail.com
Abstract
Diagnostic kit pipelines must turn raw amplification curves into Ct estimates, quality flags and calls that survive instrument and lot shift. We present barekat-Diagnostic-Kits, an open software chain from curve import through feature extraction, QC, classification and reporting. A scripted validation harness (scripts/trl5_validation.py) was re-run on 2026-12-12 against the package simulator: 14/14 pre-set acceptance criteria passed, including held-out instrument sensitivity/specificity with Wilson 95% confidence intervals and leave-one-lot-out checks. All of that evidence is SIMULATED. The pilot CSV tagged pilot_lab_anonymized is treated as synthetic unless independent lab provenance is provided. Therefore we claim TRL 4–5 for the software chain on simulated data only, and TRL 4 for any diagnostic product claim. No clinical performance is asserted.
Keywords: qPCR; diagnostic kits; quality control; software validation; open-source
1. Introduction
Laboratories need reproducible software for kit QC and calling. Prior defects found in audit (no-template curves scaled into false positives; production falling back to Ct<30; silent feature mismatch) were fixed in the public repository before this pack was built.
2. Methods
Pipeline stages: import → baseline-subtracted Ct → QC → model/registry call → report. Validation uses the package curve simulator with held-out instruments and lots. Reproduce: pip install -e . && python scripts/trl5_validation.py
3. Results (simulated)
Re-run overall: PASS on simulated data. Held-out instrument curve-model sensitivity 0.9867 [0.9758, 0.9928], specificity 0.9988 [0.9933, 0.9998]; Ct bias 0.272 cycles; stress Se 0.9048 / Sp 1.0; end-to-end agreement 1.0; latency p95 25.9–97.8 ms depending on host. Full table copied into trl5_report.md in this pack.
4. Discussion
Simulator PASS does not equal clinical TRL 5. Real instrument exports, reference-method labels, and independent criterion review remain required. Detection at 1–2 template copies is weaker and is reported, not gated away.
5. Data and code availability
https://github.com/parsasohrab1/barekat-Diagnostic-Kits — evidence docs under docs/evidence/.
Appendix — validation report excerpt
# TRL-5 validation report (simulated relevant environment)

Generated: 2026-12-12T11:55:36+00:00 | Python 3.12.3 | runtime 10.6 s

> **Data provenance:** SIMULATED (barekat_diagnostics.data.curves). No patient or instrument data.
> These results show the software chain behaves correctly under the simulator's stated assumptions. They are **not** clinical performance claims.

**Overall: PASS**

## Acceptance criteria

| ID | Observed | Criterion | Result |
|---|---|---|---|
| A1_ct_bias | 0.272 | |bias| <= 0.3 cycles | PASS |
| A1_ct_sd | 0.639 | SD <= 0.8 cycles | PASS |
| A2_clean_ntc | 0.00333 | <= 0.005 of template-free wells called amplified | PASS |
| A3_heldout_se_ci_lower | 0.9758 | Wilson 95% lower bound >= 0.9 | PASS |
| A3_heldout_sp_ci_lower | 0.9933 | Wilson 95% lower bound >= 0.95 | PASS |
| A4_lot_se_worst | 0.9869 | every held-out lot >= 0.9 | PASS |
| A4_lot_sp_worst | 0.9932 | every held-out lot >= 0.95 | PASS |
| A5_sens_ge3_copies | 0.9945 | >= 0.9 when >=3 molecules present (n=728) | PASS |
| A6_stress_se | 0.9048 | >= 0.9 at 2x noise/drift | PASS |
| A6_stress_sp | 1.0 | >= 0.95 at 2x noise/drift | PASS |
| A7_e2e_agreement | 1.0 | pipeline output == direct model output | PASS |
| A7_e2e_no_fallback | 0 | no sample served by rule-based fallback | PASS |
| A8_latency_p95_ms | 25.9 | p95 <= 100.0 ms | PASS |
| A9_reproducible | True | re-run gives identical features and predictions | PASS |

## Held-out instrument (RotorGene-Q, never seen in training)

| Classifier | Sensitivity [95% CI] | Specificity [95% CI] | FN | FP |
|---|---|---|---|---|
| Curve model (this work) | 0.9867 [0.9758, 0.9928] | 0.9988 [0.9933, 0.9998] | 10 | 1 |
| Previous production fallback (Ct < 30) | 0.5424 [0.5068, 0.5777] | 1.0 [0.9955, 1.0] | 345 | 0 |

## Detection by actual template copies (held-out instrument)

| Copies | n | Detection rate | 95% CI |
|---|---|---|---|
| 1-1 | 10 | 0.6 | [0.313, 0.832] |
| 2-2 | 16 | 0.875 | [0.64, 0.965] |
| 3-5 | 57 | 0.947 | [0.856, 0.982] |
| 6-10 | 75 | 0.987 | [0.928, 0.998] |
| 11-100 | 120 | 1.0 | [0.969, 1.0] |
| 101-inf | 476 | 1.0 | [0.992, 1.0] |

## Leave-one-lot-out

| Held-out lot | n | Se | Sp |
|---|---|---|---|
| LOT-A | 766 | 0.9969 | 0.9932 |
| LOT-B | 802 | 0.9945 | 0.9977 |
| LOT-C | 832 | 0.9869 | 1.0 |

## Other measurements

- Ct accuracy (>=100 copies, n=1147): bias 0.272, SD 0.639, max |err| 4.269 cycles
- Clean no-template wells called amplified: 0.00333 (n=1200)
- Stress (2x noise, 2x drift): Se 0.9048, Sp 1.0
- End-to-end: {'n': 250, 'agreement_with_direct_model': 1.0, 'rule_based_fallbacks': 0, 'model_version': 'curve-v1'}
- Latency (ms): {'p50': 25.18, 'p95': 25.9, 'max': 66.02, 'note': 'includes feature extraction, QC, model, report build; model unpickled once; this host, not a target device'}
- ONNX edge: {'skipped': 'onnx subprocess exited 1 (native crash importing skl2onnx/onnxruntime in this environment); edge parity NOT verified'}
- Reproducibility: {'feature_hash': 'bee2d62be3cd2463', 'identical_rerun': True}

Reproduce: `python scripts/trl5_validation.py`
