#!/usr/bin/env python3
"""Fetch SODIR field production CSV and Equinor Volve production archive."""
from __future__ import annotations

import argparse
import shutil
import zipfile
from pathlib import Path

import requests

SODIR_URL = (
    "https://factpages.sodir.no/public?/Factpages/external/tableview/"
    "field_production_monthly&rs:Command=Render&rc:Toolbar=false&rc:Parameters=f"
    "&IpAddress=not_used&CultureCode=en&rs:Format=CSV&Top100=false"
)
VOLVE_URL = "https://zenodo.org/records/24270845/files/volve-production.zip?download=1"
DEFAULT_SHARD = Path("/tmp/shardB-data")


def fetch(url: str, dest: Path, timeout: int = 600) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() and dest.stat().st_size > 0:
        print(f"skip (exists): {dest}")
        return
    print(f"download {url} -> {dest}")
    with requests.get(url, stream=True, timeout=timeout) as r:
        r.raise_for_status()
        with open(dest, "wb") as f:
            for chunk in r.iter_content(chunk_size=1 << 20):
                if chunk:
                    f.write(chunk)


def materialize(shard: Path, data_dir: Path) -> None:
    data_dir.mkdir(parents=True, exist_ok=True)
    sodir_src = shard / "sodir_field_production_monthly.csv"
    volve_src = shard / "volve-production.zip"
    fetch(SODIR_URL, sodir_src)
    fetch(VOLVE_URL, volve_src)

    sodir_dst = data_dir / "sodir_field_production_monthly.csv"
    if not sodir_dst.exists():
        shutil.copy2(sodir_src, sodir_dst)

    volve_dst = data_dir / "volve-production.zip"
    if not volve_dst.exists():
        shutil.copy2(volve_src, volve_dst)

    extract_dir = data_dir / "volve"
    marker = extract_dir / ".extracted"
    if not marker.exists():
        extract_dir.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(volve_dst) as zf:
            zf.extractall(extract_dir)
        marker.write_text("ok\n", encoding="utf-8")


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--shard", type=Path, default=DEFAULT_SHARD)
    p.add_argument("--data-dir", type=Path, default=Path(__file__).resolve().parents[1] / "data")
    args = p.parse_args()
    materialize(args.shard, args.data_dir)


if __name__ == "__main__":
    main()