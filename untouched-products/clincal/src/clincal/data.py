"""Download full UCI clinical tables (not samples)."""
from __future__ import annotations
import io, zipfile, urllib.request
from pathlib import Path
import numpy as np
import pandas as pd

UA = {"User-Agent": "ClinCal/0.1 (research; oil.ms.sohrabi@gmail.com)"}
HEART_URL = "https://archive.ics.uci.edu/static/public/45/heart+disease.zip"
BREAST_URL = "https://archive.ics.uci.edu/static/public/17/breast+cancer+wisconsin+diagnostic.zip"


def _get(url: str) -> bytes:
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()


def load_heart(cache_dir: str | None = None) -> pd.DataFrame:
    raw = _get(HEART_URL)
    z = zipfile.ZipFile(io.BytesIO(raw))
    # processed Cleveland: 14 cols, ? missing
    text = z.read("processed.cleveland.data").decode("utf-8", errors="replace")
    cols = ["age","sex","cp","trestbps","chol","fbs","restecg","thalach","exang","oldpeak","slope","ca","thal","num"]
    df = pd.read_csv(io.StringIO(text), header=None, names=cols, na_values="?")
    df = df.dropna().reset_index(drop=True)
    df["y"] = (df["num"] > 0).astype(int)
    df["cohort"] = "uci_heart_cleveland"
    return df


def load_breast(cache_dir: str | None = None) -> pd.DataFrame:
    raw = _get(BREAST_URL)
    z = zipfile.ZipFile(io.BytesIO(raw))
    text = z.read("wdbc.data").decode()
    # id, diagnosis, 30 features
    cols = ["id", "diagnosis"] + [f"f{i}" for i in range(30)]
    df = pd.read_csv(io.StringIO(text), header=None, names=cols)
    df["y"] = (df["diagnosis"] == "M").astype(int)
    df["cohort"] = "uci_wdbc"
    return df


def feature_matrix(df: pd.DataFrame) -> tuple[np.ndarray, np.ndarray, list[str]]:
    if "trestbps" in df.columns:
        feats = ["age","sex","cp","trestbps","chol","fbs","restecg","thalach","exang","oldpeak","slope","ca","thal"]
    else:
        feats = [f"f{i}" for i in range(30)]
    X = df[feats].to_numpy(float)
    y = df["y"].to_numpy(int)
    return X, y, feats
