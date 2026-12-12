import json

import numpy as np
import pandas as pd
import pytest

from npavol import data, evaluate as ev, ops_replay, run


def make_csv(path, n=120, seed=0, with_young=True):
    """Synthetic table in the OASIS-1 schema (unit tests only — not used for results)."""
    rng = np.random.default_rng(seed)
    age = rng.integers(33 if with_young else 60, 95, n)
    cdr = np.where(rng.random(n) < 0.4, 0.5, 0.0)
    nwbv = 0.83 - 0.003 * (age - 60) - 0.04 * (cdr > 0) + rng.normal(0, 0.02, n)
    d = pd.DataFrame(
        {
            "ID": [f"OAS1_{i:04d}_MR1" for i in range(n)],
            "M/F": rng.choice(["M", "F"], n),
            "Hand": "R",
            "Age": age,
            "Educ": 3,
            "SES": 2,
            "MMSE": np.where(cdr > 0, 24, 29) + rng.integers(-1, 2, n),
            "CDR": cdr,
            "eTIV": rng.normal(1450, 120, n),
            "nWBV": nwbv,
            "ASF": rng.normal(1.2, 0.1, n),
            "Delay": "N/A",
        }
    )
    d.loc[:9, ["CDR", "MMSE"]] = np.nan
    d.to_csv(path, index=False)
    return str(path)


def make_oasis2_csv(path, n=80, seed=1):
    rng = np.random.default_rng(seed)
    age = rng.integers(60, 95, n)
    cdr = np.where(rng.random(n) < 0.45, 0.5, 0.0)
    nwbv = 0.82 - 0.003 * (age - 60) - 0.05 * (cdr > 0) + rng.normal(0, 0.02, n)
    d = pd.DataFrame(
        {
            "Subject ID": [f"OAS2_{i:04d}" for i in range(n)],
            "MRI ID": [f"OAS2_{i:04d}_MR1" for i in range(n)],
            "Group": np.where(cdr > 0, "Demented", "Nondemented"),
            "Visit": 1,
            "MR Delay": 0,
            "M/F": rng.choice(["M", "F"], n),
            "Hand": "R",
            "Age": age,
            "EDUC": 14,
            "SES": 2.0,
            "MMSE": np.where(cdr > 0, 24, 29).astype(float),
            "CDR": cdr,
            "eTIV": rng.normal(1500, 100, n),
            "nWBV": nwbv,
            "ASF": rng.normal(1.15, 0.08, n),
        }
    )
    d.to_csv(path, index=False)
    return str(path)


@pytest.fixture
def csv(tmp_path):
    return make_csv(tmp_path / "oasis.csv")


@pytest.fixture
def csv2(tmp_path):
    return make_oasis2_csv(tmp_path / "oasis2.csv")


def test_load_labels_and_filters(csv):
    d = data.load(csv)
    assert len(d) == 110 and set(d["y"]) == {0, 1} and (d["y"] == (d["CDR"] > 0)).all()


def test_fetch_local_and_download(monkeypatch, tmp_path):
    assert data.fetch("x.csv") == "x.csv"
    import urllib.request

    monkeypatch.setattr(urllib.request, "urlretrieve", lambda u, p: open(p, "w").write("ID\n"))
    assert data.fetch().endswith(".csv")
    assert data.fetch_oasis2("y.csv") == "y.csv"


def test_cv_predictions_are_out_of_fold_probabilities(csv):
    d = data.load(csv)
    p = ev.cv_predictions(d[["age", "nWBV"]].to_numpy(), d["y"].to_numpy(), "logit", n_repeats=2)
    assert p.shape == (len(d),) and ((p >= 0) & (p <= 1)).all()


def test_auc_ci_and_paired_diff():
    y = np.r_[np.zeros(60), np.ones(60)]
    good = np.r_[np.linspace(0, 0.5, 60), np.linspace(0.5, 1, 60)]
    rnd = np.random.default_rng(0).random(120)
    a, lo, hi = ev.auc_ci(y, good, n_boot=200)
    assert 0.95 <= a <= 1 and lo <= a <= hi
    d, dl, dh = ev.paired_auc_diff(y, good, rnd, n_boot=200)
    assert d > 0.3 and dl <= d <= dh


def test_ece_reliability_and_subgroups():
    y = np.r_[np.zeros(50), np.ones(50)]
    assert ev.ece(y, y.astype(float)) == 0.0
    r = ev.reliability(y, np.linspace(0, 1, 100), 5)
    assert len(r) == 5
    s2 = ev.subgroup_auc(y, np.linspace(0, 1, 100), np.tile([0, 1], 50))
    assert all(v is not None and 0.9 <= v <= 1 for v in s2.values())


def test_conformal_sets_contain_true_label_often():
    rng = np.random.default_rng(1)
    y = rng.integers(0, 2, 400)
    p = np.clip(0.5 + (y - 0.5) * 0.5 + rng.normal(0, 0.2, 400), 0.01, 0.99)
    sets = ev.conformal_sets(p[:200], y[:200], p[200:], 0.1)
    assert sets.shape == (200, 2) and ev.set_coverage(sets, y[200:]) >= 0.8


def test_ops_replay_and_external(csv, csv2):
    tr = data.load_oasis1(csv)
    te = data.load_oasis2(csv2)
    rep = ops_replay.replay(tr, te, batch_size=8, seed=0)
    assert rep["n_stream"] == len(te.dropna(subset=ops_replay.COLS))
    assert "mean_latency_ms_per_subject" in rep
    assert "decision_counts" in rep
    ext = run.external_oasis2(tr, csv2, n_boot=100)
    assert ext["status"] == "ok"
    assert "age+sex+volumes" in ext["models"]


def test_study_and_main(csv, csv2, tmp_path):
    res, ctx = run.study(csv, n_repeats=2, n_boot=100)
    assert res["n"] == 110 and "age+sex|logit" in res["models"]
    out, figs = tmp_path / "r.json", tmp_path / "f"
    run.main(["--csv", csv, "--oasis2", csv2, "--out", str(out), "--figs", str(figs), "--n-repeats", "2", "--n-boot", "100"])
    got = json.load(open(out))
    assert got["n"] == 110
    assert got["external_oasis2"]["status"] == "ok"
    assert "ops_replay" in got
    assert "TRL5" in got["trl_claim"]
    assert (figs / "f1.png").exists() and (figs / "f8.png").exists()
