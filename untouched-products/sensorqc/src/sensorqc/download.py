"""Fetch USGS NWIS daily values (DV) for configured sites and parameters."""

from __future__ import annotations

import json
import time
from pathlib import Path
from typing import Iterable

import requests

from sensorqc.config import DATA_RAW, END_DATE, PARAMETERS, START_DATE, SITES_EXTERNAL, SITES_PRIMARY, USGS_DV_URL


def all_sites() -> list[str]:
    return list(dict.fromkeys(SITES_PRIMARY + SITES_EXTERNAL))


def download_site_dv(
    site: str,
    dest_dir: Path | None = None,
    session: requests.Session | None = None,
) -> Path:
    dest_dir = dest_dir or DATA_RAW
    dest_dir.mkdir(parents=True, exist_ok=True)
    out = dest_dir / f"dv_{site}.json"
    if out.exists() and out.stat().st_size > 1000:
        return out

    sess = session or requests.Session()
    params = {
        "sites": site,
        "parameterCd": ",".join(PARAMETERS.keys()),
        "startDT": START_DATE,
        "endDT": END_DATE,
        "format": "json",
    }
    for attempt in range(4):
        resp = sess.get(USGS_DV_URL, params=params, timeout=120)
        if resp.status_code == 200:
            data = resp.json()
            out.write_text(json.dumps(data), encoding="utf-8")
            return out
        time.sleep(2**attempt)
    resp.raise_for_status()
    raise RuntimeError(f"download failed for site {site}")


def download_all(sites: Iterable[str] | None = None) -> list[Path]:
    sites = list(sites) if sites is not None else all_sites()
    paths: list[Path] = []
    with requests.Session() as sess:
        for site in sites:
            paths.append(download_site_dv(site, session=sess))
            time.sleep(0.5)
    return paths


if __name__ == "__main__":
    download_all()
    print("downloaded", len(all_sites()), "sites")