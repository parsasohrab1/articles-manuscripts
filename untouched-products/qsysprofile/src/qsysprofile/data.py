"""Extract real IBM calibration snapshots from Qiskit fake backends (published device properties)."""
from __future__ import annotations
import pandas as pd

def backend_frame(fake_cls):
    b = fake_cls()
    props = b.properties()
    rows = []
    for i, q in enumerate(props.qubits):
        d = {nd.name: nd.value for nd in q}
        d["qubit"] = i
        d["backend"] = b.name
        d["last_update"] = str(props.last_update_date)
        rows.append(d)
    df = pd.DataFrame(rows)
    # health label: readout_error above median OR T1 below median → "degraded"
    df["y"] = ((df["readout_error"] > df["readout_error"].median()) | (df["T1"] < df["T1"].median())).astype(int)
    return df

def load_primary():
    from qiskit_ibm_runtime.fake_provider import FakeSherbrooke
    return backend_frame(FakeSherbrooke)

def load_external():
    from qiskit_ibm_runtime.fake_provider import FakeTorino
    return backend_frame(FakeTorino)

def load_third():
    from qiskit_ibm_runtime.fake_provider import FakeKyiv
    return backend_frame(FakeKyiv)

FEATS = ["T1", "T2", "readout_error", "readout_length", "prob_meas0_prep1", "prob_meas1_prep0"]
