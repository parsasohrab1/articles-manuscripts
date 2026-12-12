#!/usr/bin/env python3
"""Download USGS NWIS daily values for configured sites."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from sensorqc.download import download_all  # noqa: E402

if __name__ == "__main__":
    paths = download_all()
    print(f"OK: {len(paths)} site files in data/raw/")