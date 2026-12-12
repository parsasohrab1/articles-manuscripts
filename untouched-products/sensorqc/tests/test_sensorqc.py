from pathlib import Path

import pandas as pd
import pytest

from sensorqc.config import PARAMETERS
from sensorqc.features import add_rolling_features, feature_matrix
from sensorqc.ingest import parse_dv_json


def test_parse_empty_json(tmp_path: Path):
    p = tmp_path / "dv_000.json"
    p.write_text('{"value": {"timeSeries": []}}', encoding="utf-8")
    assert parse_dv_json(p).empty


def test_features_shape():
    cols = list(PARAMETERS.values())
    df = pd.DataFrame(
        {
            "site": ["s"] * 40,
            "date": pd.date_range("2020-01-01", periods=40),
            "qualifier": ["A"] * 40,
            **{c: range(40) for c in cols},
        }
    )
    feat = add_rolling_features(df)
    X, names = feature_matrix(feat)
    assert len(names) > 0
    assert len(X) == 40