# Multi-Site IBM Calibration Snapshot Profiling with Conformal Qubit-Health Alerts and Operational Replay

Target venue: Heliyon (primary) — optional PCI AI probe; not eLife

Mohammad Parsa Sohrabi
Parsa International Group, Istanbul, Turkey
Petro Pala Toos, Tehran, Iran
oil.ms.sohrabi@gmail.com
ORCID: not available in author records (do not invent)

## Abstract

Integrated TRL5 prototype: Multi-Site IBM Calibration Snapshot Profiling with Conformal Qubit-Health Alerts and Operational Replay. Full public datasets, held-out/temporal/unit protocols, second independent real dataset, operational replay. Claim: TRL5: integrated device-calibration profiling prototype validated on real IBM property snapshots (FakeSherbrooke) with external real site FakeTorino (+FakeKyiv) and operational-replay qubit-health alerts. Snapshots are published device calibrations — not a live exclusive QPU contract.

## Keywords

IBM Quantum, calibration, T1 T2 readout, qubit health, conformal alerts

## 1. Introduction

Multi-site real IBM snapshots with conformal qubit-health ops replay — not CalDrift framing. Differentiated from neuropredict / readmitcal / cisesi-caldrift.

## 2. Methods

See product README + results.json for downloads, splits, conformal rules, ops-replay.

## 3. Results

Evidence from results/results.json:
{
  "primary": {
    "backend": "fake_sherbrooke",
    "n_qubits": 127,
    "last_update": "2025-02-26 14:43:10-05:00",
    "source": "FakeSherbrooke real IBM property snapshot via qiskit-ibm-runtime"
  },
  "models": {
    "sherbrooke|logit": {
      "auc": 0.9368686868686869,
      "ci": [
        0.8529033613445378,
        0.98989898989899
      ],
      "ece": 0.09265286875867842,
      "n": 127
    },
    "sherbrooke|rf": {
      "auc": 0.9848484848484849,
      "ci": [
        0.9495546218487395,
        1.0
      ],
      "ece": 0.12267097162097165,
      "n": 127
    }
  },
  "external": {
    "backend": "fake_torino",
    "n": 133,
    "auc": 0.9814356435643564,
    "ci": [
      0.9608730561189993,
      0.995365087040619
    ],
    "ece": 0.17542942095903202,
    "source": "qiskit_ibm_runtime.fake_provider.FakeTorino real device property snapshot"
  },
  "third_site": {
    "backend": "fake_kyiv",
    "n": 127,
    "auc": 0.9497153700189754
  },
  "ops_replay": {
    "n_stream": 107,
    "mean_latency_ms": 1.5258497886888125,
    "p95_latency_ms": 3.999905693756034,
    "wall_s": 0.16732245799994416,
    "empirical_coverage": 0.8691588785046729,
    "decision_counts": {
      "abstain_recalibrate": 7,
      "alert_degraded_qubit": 100
    },
    "failure_cases_n": 0,
    "drift_windows": [
      {
        "start": 0,
        "coverage": 0.875,
        "mean_readout_error": 0.01153564453125
      },
      {
        "start": 8,
        "coverage": 0.5,
        "mean_readout_error": 0.013397216796875
      },
      {
        "start": 16,
        "coverage": 0.75,
        "mean_readout_error": 0.015350341796875
      },
      {
        "start": 24,
        "coverage": 0.5,
        "mean_readout_error": 0.017578125
      },
      {
        "start": 32,
        "coverage": 0.75,
        "mean_readout_error": 0.02044677734375
      },
      {
        "start": 40,
        "coverage": 0.875,
        "mean_readout_error": 0.0247802734375
      },
      {
        "start": 48,
        "coverage": 1.0,
        "mean_readout_error": 0.031097412109375
      },
      {
        "start": 56,
        "coverage": 1.0,
        "mean_readout_error": 0.037445068359375
      },
      {
        "start": 64,
        "coverage": 1.0,
        "mean_readout_error": 0.04388427734375
      },
      {
        "start": 72,
        "coverage": 1.0,
        "mean_readout_error": 0.05255126953125
      },
      {
        "start": 80,
        "coverage": 1.0,
        "mean_readout_error": 0.07537841796875
      },
      {
        "start": 88,
        "coverage": 1.0,
        "mean_readout_error": 0.111907958984375
      },
      {
        "start": 96,
        "coverage": 1.0,
        "mean_readout_error": 0.1607666015625
      },
      {
        "start": 104,
        "coverage": 1.0,
        "mean_readout_error": 0.362548828125
      }
    ]
  },
  "trl_claim": "TRL5: integrated device-calibration profiling prototype validated on real IBM property snapshots (FakeSherbrooke) with external real site FakeTorino (+FakeKyiv) and operational-replay qubit-health alerts. Snapshots are published device calibrations \u2014 not a live exclusive QPU contract.",
  "differentiation": "Not cisesi-caldrift (different metric/framing: qubit-health conformal alerts on multi-site snapshots)."
}

## 4. Discussion and limits

TRL5: integrated device-calibration profiling prototype validated on real IBM property snapshots (FakeSherbrooke) with external real site FakeTorino (+FakeKyiv) and operational-replay qubit-health alerts. Snapshots are published device calibrations — not a live exclusive QPU contract. Public-data operational replay — not live hospital/QPU deployment.

## 5. Declarations

Author: Mohammad Parsa Sohrabi. Affiliations: Parsa International Group, Istanbul, Turkey; Petro Pala Toos, Tehran, Iran. Funding: none. COI: none beyond affiliation. Ethics: public de-identified data. AI: editorial packaging only; numbers from executed pipelines.

## Data and code availability

Code: articles-manuscripts/untouched-products/qsysprofile/. Datasets via download scripts; not redistributed.
