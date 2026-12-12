from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from sensorqc.config import FIGURES, PARAMETERS
from sensorqc.ingest import load_or_build


def plot_site_timeseries(panel: pd.DataFrame | None = None, out_dir: Path | None = None) -> list[Path]:
    panel = panel if panel is not None else load_or_build()
    out_dir = out_dir or FIGURES
    out_dir.mkdir(parents=True, exist_ok=True)
    paths = []
    temp_col = PARAMETERS["00010"]
    for site, g in panel.groupby("site"):
        if temp_col not in g.columns:
            continue
        g = g.sort_values("date")
        fig, ax = plt.subplots(figsize=(8, 3))
        ax.plot(g["date"], g[temp_col], lw=0.8)
        ax.set_title(f"USGS site {site} — water temperature (00010)")
        ax.set_xlabel("date")
        ax.set_ylabel("deg C")
        fig.autofmt_xdate()
        p = out_dir / f"timeseries_temp_{site}.png"
        fig.savefig(p, dpi=120, bbox_inches="tight")
        plt.close(fig)
        paths.append(p)
    return paths