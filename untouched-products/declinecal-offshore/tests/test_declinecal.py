from pathlib import Path

import numpy as np
import pytest

from declinecal.ingest import load_sodir
from declinecal.model import DeclineConformalModel


DATA = Path(__file__).resolve().parents[1] / "data"


@pytest.fixture(scope="module")
def sodir_df():
    csv = DATA / "sodir_field_production_monthly.csv"
    if not csv.exists():
        pytest.skip("run scripts/download_data.py first")
    return load_sodir(csv)


def test_sodir_has_many_fields(sodir_df):
    assert sodir_df["field"].nunique() >= 100
    assert len(sodir_df) >= 20_000


def test_conformal_fit_synthetic():
    rng = np.random.default_rng(0)
    t = np.arange(0, 48, dtype=float)
    y = 1.2 * np.exp(-0.02 * t) + rng.normal(0, 0.02, size=len(t))
    cal_idx = np.arange(38, 48)
    m = DeclineConformalModel.fit(t, y, cal_idx, alpha=0.1)
    lo, hi = m.interval(t[30:37])
    assert np.mean((y[30:37] >= lo) & (y[30:37] <= hi)) >= 0.5