#!/usr/bin/env python3
"""Download NASA PCoE battery ageing cycle table (multi-cell)."""
from pathlib import Path
import urllib.request
DEST = Path(__file__).resolve().parents[1] / "data"
DEST.mkdir(parents=True, exist_ok=True)
URL = "https://lemonergy.com/data/ageing/nasa-pcoe/cycles.csv"
path = DEST / "cycles.csv"
if path.exists() and path.stat().st_size > 1000:
    print("skip", path)
else:
    req = urllib.request.Request(URL, headers={"User-Agent": "twindrift-research/1.0"})
    with urllib.request.urlopen(req, timeout=120) as r, open(path, "wb") as w:
        w.write(r.read())
print("done", path, path.stat().st_size)
