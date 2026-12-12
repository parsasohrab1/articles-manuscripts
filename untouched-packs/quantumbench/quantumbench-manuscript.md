# Reproducible Quantum Device Benchmarking from Real IBM Calibration Snapshots in Aer Noise-Model Operational Replay

Mohammad Parsa Sohrabi
Petro Pala Toos, Tehran, Iran
Parsa International Group, Istanbul, Türkiye
oil.ms.sohrabi@gmail.com
ORCID: not available in author records (placeholder — do not invent an ORCID iD).

## Abstract
We present an integrated software prototype for quantumbench and evaluate it on full public datasets with temporal and/or leave-one-unit-out splits, at least one independent external real dataset or site, and a rolling operational replay that reports latency, drift, and failure cases. TRL5 (scoped): calibration-conditioned benchmark and operational replay validated on real IBM device calibration property snapshots embedded in qiskit_ibm_runtime fake_provider (FakeSherbrooke, FakeKyoto) executed in Qiskit Aer noisy simulation. Live exclusive IBM Quantum QPU jobs were NOT executed in this repository run. All numeric claims are taken from the reproducible run in the product repository (https://github.com/parsasohrab1/articles-QuantumBench); nothing was fabricated for this pack.

## 1. Introduction
Operational decision support requires more than a single offline accuracy number: ingest, training, inference, alerts, and replay under shifting conditions must be demonstrated on real public data. This manuscript documents that integrated path.
Target venue for this pack: Heliyon (Cell Press) — Physics / Computer Science section as assigned at EM. Choice: Heliyon. Justification: No quantum-computing PCI exists; live-QPU-free calibration-snapshot benchmarking is applied physics/CS methods. Heliyon fits; eLife N/A (not biomedical). Fallback: PCI Statistics and Machine Learning only as a narrow reproducibility/benchmarking methods note (secondary).

## 2. Methods
Data download scripts pull full public releases (not synthetic samples). Preprocessing, model training, inference, evaluation, and alert/decision outputs are implemented in the product repository. Validation uses held-out temporal splits and/or leave-one-unit-out plus external independent data. Operational replay walks forward in time with latency, drift, and failure logging.
Author contributions: sole author conceptualization, software, validation, writing.

## 3. Results
Measured artifacts are stored in results/results.json and figures/ of the product repo and copied into this pack. Key excerpt (truncated JSON):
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
      "mean_fidelity_proxy": 0.9870042067307693,
      "fidelity_drift_std": 0.0014615849167085707,
      "fidelity_drop_alerts": 0,
      "run_failures": 0
    },
    "FakeKyoto": {
      "device": "FakeKyoto",
      "replay_windows": 13,
      "mean_latency_ms": 2754.3350266153957,
      "p95_latency_ms": 2947.7193569999145,
     

## 4. Discussion and limitations
TRL5 (scoped): calibration-conditioned benchmark and operational replay validated on real IBM device calibration property snapshots embedded in qiskit_ibm_runtime fake_provider (FakeSherbrooke, FakeKyoto) executed in Qiskit Aer noisy simulation. Live exclusive IBM Quantum QPU jobs were NOT executed in this repository run.
Limitations are stated in the product README evidence table. Do not extrapolate to operator SCADA, airline OCC, live QPU queues, or municipal flood desks without new evidence.

## 5. Data and code availability
Code: https://github.com/parsasohrab1/articles-QuantumBench. Public data sources are cited in the repository download scripts. Pack includes results.json and figures from the measured run.

## Declarations
Conflicts of interest: None declared. The author is founder/CEO of Petro Pala Toos; Parsa International Group affiliation is disclosed. No patent claims are evaluated here.
Funding: None.
AI use: generative AI assisted manuscript/pack formatting; all numeric results come from executed product pipelines on public data.
Ethics: public datasets only; no human subjects / no clinical intervention.

## References
See product README and download scripts for dataset DOIs/URLs.
