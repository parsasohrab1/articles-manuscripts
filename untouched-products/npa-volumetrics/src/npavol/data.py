"""OASIS-1 / OASIS-2 clinical tables (Marcus et al.).

Data are public under OASIS data-use terms and are NOT redistributed in this repo.
`fetch_oasis1()` / `fetch_oasis2()` download CSVs from public mirrors. Accept the
OASIS terms (https://sites.wustl.edu/oasisbrains/) before use and cite the papers.
"""
from __future__ import annotations

import tempfile
import urllib.request
from pathlib import Path

import pandas as pd

OASIS1_URL = (
    "https://huggingface.co/datasets/pzarzycki/mri-oasis-1-ixi-pre/resolve/main/"
    "oasis_preprocessed/oasis_cross-sectional.csv"
)
# Public mirror of the Kaggle/OASIS-2 longitudinal demographics table
# (same columns as the official OASIS-2 clinical spreadsheet).
OASIS2_URL = (
    "https://raw.githubusercontent.com/skent259/rsmatch/main/data-raw/oasis_longitudinal.csv"
)

MRI = ["eTIV", "nWBV", "ASF"]
BASE = ["age", "male"]


def _download(url: str, dest: str | None = None) -> str:
    if dest is None:
        dest = tempfile.mkstemp(suffix=".csv")[1]
    Path(dest).parent.mkdir(parents=True, exist_ok=True)
    urllib.request.urlretrieve(url, dest)
    return dest


def fetch_oasis1(path: str | None = None) -> str:
    if path:
        return path
    return _download(OASIS1_URL)


def fetch_oasis2(path: str | None = None) -> str:
    if path:
        return path
    return _download(OASIS2_URL)


# Back-compat alias used by earlier npavol.run
def fetch(path: str | None = None) -> str:
    return fetch_oasis1(path)


def _standardize(d: pd.DataFrame) -> pd.DataFrame:
    d = d.copy()
    d = d[d["CDR"].notna()].copy()
    d["y"] = (d["CDR"] > 0).astype(int)
    age_col = "Age" if "Age" in d.columns else "age"
    d["age"] = d[age_col].astype(float)
    sex_col = "M/F" if "M/F" in d.columns else "Sex"
    d["male"] = (d[sex_col].astype(str).str.upper().str.startswith("M")).astype(int)
    d["MMSE"] = pd.to_numeric(d["MMSE"], errors="coerce")
    for c in MRI:
        d[c] = pd.to_numeric(d[c], errors="coerce")
    return d.reset_index(drop=True)


def load_oasis1(path: str) -> pd.DataFrame:
    """Subjects with a CDR; y = 1 when CDR > 0."""
    d = pd.read_csv(path)
    d = _standardize(d)
    d["subject_id"] = d["ID"].astype(str).str.replace(r"_MR\d+$", "", regex=True)
    d["cohort"] = "OASIS-1"
    return d


def load_oasis2(path: str, visit: int = 1) -> pd.DataFrame:
    """First-visit (or chosen visit) rows from OASIS-2 longitudinal table."""
    d = pd.read_csv(path)
    if "Visit" in d.columns:
        d = d[d["Visit"] == visit].copy()
    d = _standardize(d)
    sid = "Subject ID" if "Subject ID" in d.columns else "ID"
    d["subject_id"] = d[sid].astype(str)
    d["cohort"] = "OASIS-2"
    return d.reset_index(drop=True)


def load(path: str) -> pd.DataFrame:
    """Load OASIS-1 schema CSV (tests / back-compat)."""
    return load_oasis1(path)
