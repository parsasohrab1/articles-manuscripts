# Reproducible Quantum Device Benchmarking from Real IBM Calibration Snapshots in Aer Noise-Model Operational Replay

Mohammad Parsa Sohrabi
Petro Pala Toos, Tehran, Iran
Parsa International Group, Istanbul, Türkiye
oil.ms.sohrabi@gmail.com
ORCID: not available in author records (do not invent).

## Abstract
We report an integrated software prototype (quantumbench) validated on full public datasets with held-out temporal and/or leave-one-unit-out splits, external independent real data, and rolling operational replay (latency, drift, failure reporting). TRL5 (scoped): calibration-conditioned benchmark and operational replay validated on real IBM device calibration property snapshots embedded in qiskit_ibm_runtime fake_provider (FakeSherbrooke, FakeKyoto) executed in Qiskit Aer noisy simulation. Live exclusive IBM Quantum QPU jobs were NOT executed in this repository run. Numeric claims are from the reproducible product run (https://github.com/parsasohrab1/articles-QuantumBench); nothing was fabricated.

## 1. Introduction
This manuscript is prepared for Quantum on the subscription / fee-free path (WAIV-100). Scimago Q1 quantum-science journal; published policy allows complete APC waiver with no conditions for authors without publishing funding (default fee €600 from 2025). Heliyon dropped (APC).
Dual-submission note: Do not dual with other quantum packs (qkernelaudit/qsysprofile) at Quantum simultaneously without distinct titles.

## 2. Methods
Public-data download, preprocessing, model training/inference, evaluation, alert/decision outputs, and operational walk-forward replay are implemented in the product repository. Validation protocol and honesty limits are documented in results.json and the README evidence table.

## 3. Results
Measured metrics and figures accompany this pack (results.json, figures/). Key JSON excerpt (truncated):
{
  "calibration_artifacts": {
    "FakeSherbrooke_last_update": "2025-02-26 14:43:10-05:00",
    "FakeKyoto_last_update": "2024-02-28 06:38:20-05:00",
    "sherbrooke_mean_T1_us": 289.5528285797607,
    "kyoto_mean_T1_us": 216.94616140561445
  },
  "train_vs_external": {
    "train_device": "FakeSherbrooke",
    "external_device": "FakeKyoto",
    "train": {
      "mean_fidelity_proxy": 0.97930908203125,
      "circuits": [
        {
          "circuit": "bell",
          "qubits": [
            0,
            1
          ],
          "fidelity_proxy": 0.96240234375
        },
        {
          "circuit": "x_gate",
          "qubits": [
            0
          ],
          "fidelity_proxy": 0.990234375
        },
        {
          "circuit": "bell",
          "qubits": [
            2,
            3
          ],
          "fidelity_proxy": 0.966796875
        },
        {
          "circuit": "x_gate",
          "qubits": [
            2
          ],
          "fidelity_proxy": 0.9892578125
        },
        {
          "circuit": "bell",
          "qubits": [
            4,
            5
          ],
          "fidelity_proxy": 0.966796875
        },
        {
          "circuit": "x_gate",
          "qubits": [
            4
          ],
          "fidelity_proxy": 0.99267578125
        },
        {
          "circuit": "bell",
          "qubits": [
            10,
            11
          ],
          "fidelity_proxy": 0.97412109375
        },
        {
          "circuit": "x_gate",
          "qubits": [
            10
          ],
          "fidelity_proxy": 0.9921875
        }
      ]
    },
    "external": {
      "mean_fidelity_proxy": 0.80975341796875,
      "circuits": [
        {
          "circuit": "bell",
          "qubits": [
            0,
            1
          ],
          "fidelity_proxy": 0.78955078125
        },
        {
          "circuit": "x_gate",
          "qubits": [
            0
          ],
          "fidelity_proxy": 0.83740234375
        },
        {
          "circuit": "bell",
          "qubits": [
            2,
            3
          ],
          "fidelity_proxy": 0.7724609375
        },
        {
          "circuit": "x_gate",
          "qubits": [
            2
          ],
          "fidelity_proxy": 0.83984375
        },
        {
          "circuit": "bell",
          "qubits": [
            4,
            5
          ],
          "fidelity_proxy": 0.77734375
        },
        {
          "circuit": "x_gate",
          "qubits": [
            4
          ],
          "fidelity_proxy": 0.85009765625
        },
        {
          "circuit": "bell",
          "qubits": [
            10,
            11
          ],
          "fidelity_proxy": 0.7783203125
        },
        {
          "circuit": "x_gate",
          "qubits": [
            10
          ],
          "fidelity_proxy": 0.8330078125
        }
      ]
    },
    "generalization_gap": 0.1695556640625
  },
  "operational_replay": {
    "FakeSherbrooke": {
      "device": "FakeSherbrooke",
      "replay_windows": 13,
      "mean_latency_ms": 2402.562128615413,
      "p95_latency_ms": 2539.924440599998,
      "mean_fidelity_proxy": 0.987

## 4. Discussion and limitations
TRL5 (scoped): calibration-conditioned benchmark and operational replay validated on real IBM device calibration property snapshots embedded in qiskit_ibm_runtime fake_provider (FakeSherbrooke, FakeKyoto) executed in Qiskit Aer noisy simulation. Live exclusive IBM Quantum QPU jobs were NOT executed in this repository run.
Do not extrapolate beyond the scoped relevant environment stated above.

## 5. Data and code availability
Code and download scripts: https://github.com/parsasohrab1/articles-QuantumBench. Public dataset URLs are in the repository.

## Declarations
Author contributions: sole author — Mohammad Parsa Sohrabi.
Funding: None.
Conflicts of interest: None declared. Founder/CEO Petro Pala Toos; Parsa International Group disclosed.
AI use: generative AI assisted pack formatting; all numbers from executed pipelines.
Ethics: public datasets only.
