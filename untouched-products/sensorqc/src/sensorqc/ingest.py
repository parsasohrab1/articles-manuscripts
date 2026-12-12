"""Parse USGS DV JSON into unified daily panel per site."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

from sensorqc.config import DATA_PROC, DATA_RAW, PARAMETERS


def parse_dv_json(path: Path) -> pd.DataFrame:
    payload = json.loads(path.read_text(encoding="utf-8"))
    series_list = payload.get("value", {}).get("timeSeries", [])
    if not series_list:
        return pd.DataFrame()

    site = Path(path).stem.replace("dv_", "")
    long_rows = []
    for ts in series_list:
        var_info = ts.get("variable", {})
        pcode = var_info.get("variableCode", [{}])[0].get("value", "")
        if pcode not in PARAMETERS:
            continue
        col = PARAMETERS[pcode]
        values = ts.get("values", [{}])[0].get("value", [])
        for v in values:
            qual = v.get("qualifiers", [""])
            q = qual[0] if qual else ""
            try:
                val = float(v["value"])
            except (ValueError, KeyError, TypeError):
                continue
            long_rows.append(
                {
                    "date": pd.to_datetime(v["dateTime"]).normalize(),
                    col: val,
                    "qualifier": q,
                }
            )

    if not long_rows:
        return pd.DataFrame()

    wide = pd.DataFrame(long_rows)
    # combine qualifiers: any non-A on a day marks suspect
    qual_agg = wide.groupby("date")["qualifier"].apply(lambda s: "".join(sorted(set(s.dropna().astype(str)))))
    param_cols = [c for c in wide.columns if c in PARAMETERS.values()]
    wide = wide.groupby("date", as_index=False)[param_cols].mean()
    wide["qualifier"] = wide["date"].map(qual_agg)
    wide["site"] = site
    return wide.sort_values("date")


def load_all_sites(raw_dir: Path | None = None) -> pd.DataFrame:
    raw_dir = raw_dir or DATA_RAW
    parts = []
    for p in sorted(raw_dir.glob("dv_*.json")):
        df = parse_dv_json(p)
        if len(df) > 0:
            parts.append(df)
    if not parts:
        raise FileNotFoundError(f"No DV JSON in {raw_dir}; run download first.")
    panel = pd.concat(parts, ignore_index=True)
    value_cols = list(PARAMETERS.values())
    for c in value_cols:
        if c not in panel.columns:
            panel[c] = np.nan
    panel = panel.sort_values(["site", "date"]).reset_index(drop=True)
    return panel


def save_processed(panel: pd.DataFrame, path: Path | None = None) -> Path:
    path = path or (DATA_PROC / "site_daily_panel.csv")
    path.parent.mkdir(parents=True, exist_ok=True)
    panel.to_csv(path, index=False)
    return path


def flag_suspect_qualifiers(panel: pd.DataFrame) -> pd.Series:
    """Weak supervision from non-approved USGS qualifier codes on holdout evaluation."""
    q = panel["qualifier"].fillna("").astype(str)
    suspect = q.str.contains(r"[eEiIdD]", regex=True) | (q == "P")
    return suspect


def load_or_build(raw_dir: Path | None = None) -> pd.DataFrame:
    proc = DATA_PROC / "site_daily_panel.csv"
    if proc.exists():
        return pd.read_csv(proc, parse_dates=["date"])
    panel = load_all_sites(raw_dir)
    save_processed(panel)
    return panel