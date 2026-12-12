# Auditing Quantum-Inspired Fidelity Kernels Against Classical RBF on Real UCI Tables with Operational Alignment Replay

Target venue: Heliyon (primary) — optional PCI AI scope probe; not eLife

Mohammad Parsa Sohrabi
Parsa International Group, Istanbul, Turkey
Petro Pala Toos, Tehran, Iran
oil.ms.sohrabi@gmail.com
ORCID: not available in author records (do not invent)

## Abstract

Integrated TRL5 prototype: Auditing Quantum-Inspired Fidelity Kernels Against Classical RBF on Real UCI Tables with Operational Alignment Replay. Full public datasets, held-out/temporal/unit protocols, second independent real dataset, operational replay. Claim: TRL5: integrated kernel-audit prototype (classical RBF vs amplitude-encoding fidelity kernel, classical simulation) validated on real UCI Wine with external real UCI Banknote and operational-replay alignment/alert stream. No QPU hardware access — simulation audit only.

## Keywords

quantum-inspired kernel, fidelity kernel, kernel alignment, UCI Wine, classical simulation

## 1. Introduction

Kernel-audit with alignment drift replay on two full UCI sets — not device calibration profiling. Differentiated from neuropredict / readmitcal / cisesi-caldrift.

## 2. Methods

See product README + results.json for downloads, splits, conformal rules, ops-replay.

## 3. Results

Evidence from results/results.json:
{
  "primary": {
    "dataset": "UCI Wine full",
    "n": 178,
    "rbf": {
      "auc": 1.0,
      "ece": 0.0889079579731479
    },
    "fidelity_qinspired": {
      "auc": 0.8435374149659864,
      "ece": 0.20336240655018578
    },
    "kernel_alignment_rbf_vs_fidelity": 0.6230616400021258,
    "delta_auc_fidelity_minus_rbf": -0.15646258503401356
  },
  "external": {
    "dataset": "UCI Banknote Authentication full",
    "n": 1372,
    "rbf": {
      "auc": 1.0,
      "ece": 0.04154925882456225
    },
    "fidelity_qinspired": {
      "auc": 0.7827715355805244,
      "ece": 0.10909723853081608
    },
    "kernel_alignment_rbf_vs_fidelity": 0.4393220122619364,
    "delta_auc_fidelity_minus_rbf": -0.21722846441947563
  },
  "ops_replay": {
    "n_stream": 495,
    "mean_latency_ms": 0.19855387647054407,
    "p95_latency_ms": 0.22859984000054573,
    "wall_s": 0.09728371299991068,
    "empirical_coverage": 0.7272727272727273,
    "decision_counts": {
      "clear": 276,
      "flag_positive": 143,
      "abstain_audit": 76
    },
    "failure_cases_n": 0,
    "kernel_alignment_drift": [
      0.10066493786861119,
      0.06982522644964195,
      0.07260682417204074,
      0.023770810926842037,
      0.09834258240848777,
      0.14816824216453814,
      0.07141301734107014,
      0.053756216437576006,
      0.021925233474900822,
      0.051267224372735315,
      0.03447640610040397,
      0.024184509559755908,
      0.038776155416332676,
      0.048464511734200785,
      0.018425753536841078,
      0.08913221289299936,
      0.06402148190511919
    ]
  },
  "trl_claim": "TRL5: integrated kernel-audit prototype (classical RBF vs amplitude-encoding fidelity kernel, classical simulation) validated on real UCI Wine with external real UCI Banknote and operational-replay alignment/alert stream. No QPU hardware access \u2014 simulation audit only.",
  "hardware_note": "No IBM QPU job was executed; fidelity kernel is a classical quantum-inspired baseline.",
  "differentiation": "Not qsysprofile (device calibration); not cisesi-caldrift (not IBM drift product framing)."
}

## 4. Discussion and limits

TRL5: integrated kernel-audit prototype (classical RBF vs amplitude-encoding fidelity kernel, classical simulation) validated on real UCI Wine with external real UCI Banknote and operational-replay alignment/alert stream. No QPU hardware access — simulation audit only. Public-data operational replay — not live hospital/QPU deployment.

## 5. Declarations

Author: Mohammad Parsa Sohrabi. Affiliations: Parsa International Group, Istanbul, Turkey; Petro Pala Toos, Tehran, Iran. Funding: none. COI: none beyond affiliation. Ethics: public de-identified data. AI: editorial packaging only; numbers from executed pipelines.

## Data and code availability

Code: articles-manuscripts/untouched-products/qkernelaudit/. Datasets via download scripts; not redistributed.
