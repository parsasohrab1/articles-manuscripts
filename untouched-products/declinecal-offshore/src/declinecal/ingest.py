"""Load and normalize SODIR monthly field production and Volve daily well production."""
from __future__ import annotations

import io
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

SODIR_COLS = {
    "prfInformationCarrier": "field",
    "prfYear": "year",
    "prfMonth": "month",
    "prfPrdOilNetMillSm3": "oil_mm3",
}


def load_sodir(path: Path) -> pd.DataFrame:
    raw = pd.read_csv(path, encoding="utf-8", low_memory=False)
    raw = raw.rename(columns=SODIR_COLS)
    need = list(SODIR_COLS.values())
    df = raw[need].copy()
    df["year"] = pd.to_numeric(df["year"], errors="coerce").astype("Int64")
    df["month"] = pd.to_numeric(df["month"], errors="coerce").astype("Int64")
    df["oil_mm3"] = pd.to_numeric(df["oil_mm3"], errors="coerce")
    df = df.dropna(subset=["field", "year", "month", "oil_mm3"])
    df = df[df["oil_mm3"] > 0]
    df["date"] = pd.to_datetime(
        df["year"].astype(int).astype(str) + "-" + df["month"].astype(int).astype(str).str.zfill(2) + "-01"
    )
    df = df.sort_values(["field", "date"]).reset_index(drop=True)
    df["t_month"] = df.groupby("field").cumcount()
    return df


def _volve_daily_parquet_bytes(zpath: Path) -> bytes:
    with zipfile.ZipFile(zpath) as zf:
        name = next(n for n in zf.namelist() if n.endswith("Daily_Production_Data.parquet"))
        return zf.read(name)


def load_volve_daily(zpath: Path) -> pd.DataFrame:
    """Parquet uses generic c0..c23; true header is row 0 inside the file."""
    buf = _volve_daily_parquet_bytes(zpath)
    raw = pd.read_parquet(io.BytesIO(buf))
    header = raw.iloc[0, 1:].astype(str).tolist()
    body = raw.iloc[1:].copy()
    body.columns = ["row"] + header
    body["DATEPRD"] = pd.to_datetime(body["DATEPRD"], errors="coerce")
    for col in ("BORE_OIL_VOL", "ON_STREAM_HRS"):
        body[col] = pd.to_numeric(body[col], errors="coerce")
    body = body.dropna(subset=["DATEPRD", "WELL_BORE_CODE", "BORE_OIL_VOL"])
    body = body[body["BORE_OIL_VOL"] > 0]
    body = body.sort_values(["WELL_BORE_CODE", "DATEPRD"]).reset_index(drop=True)
    body["t_day"] = body.groupby("WELL_BORE_CODE").cumcount()
    return body


def field_series(df: pd.DataFrame, unit: str) -> dict[str, tuple[np.ndarray, np.ndarray, np.ndarray]]:
    """Return unit -> (t, y, dates)."""
    out: dict[str, tuple[np.ndarray, np.ndarray, np.ndarray]] = {}
    tcol = "t_month" if unit == "field" else "t_day"
    gcol = "field" if unit == "field" else "WELL_BORE_CODE"
    dcol = "date" if unit == "field" else "DATEPRD"
    for key, g in df.groupby(gcol):
        if len(g) < 12:
            continue
        t = g[tcol].to_numpy(dtype=float)
        y = g["oil_mm3" if unit == "field" else "BORE_OIL_VOL"].to_numpy(dtype=float)
        dates = g[dcol].to_numpy()
        out[str(key)] = (t, y, dates)
    return out