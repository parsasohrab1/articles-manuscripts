#!/usr/bin/env python3
"""Bibliometric synthesis of polymer–nucleic-acid delivery literature via OpenAlex.

Uses only the public OpenAlex API (CC0 metadata). No wet-laboratory measurements are generated.
"""
from __future__ import annotations

import json
import time
import urllib.parse
import urllib.request
from collections import defaultdict
from pathlib import Path

import shutil

import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent
FIG = ROOT / "figures"
FIG.mkdir(exist_ok=True)

OPENALEX = "https://api.openalex.org/works"
QUERIES = {
    "PBAE": "poly beta-amino ester mRNA transfection",
    "PEI": "polyethylenimine mRNA transfection",
    "PAMAM": "PAMAM dendrimer mRNA transfection",
    "Chitosan": "chitosan mRNA transfection",
    "PLGA": "PLGA mRNA transfection",
}


def fetch_count(filter_query: str) -> tuple[int, list[int]]:
    """Return total works and per-year counts (2015–2025)."""
    per_year: list[int] = []
    for year in range(2015, 2026):
        params = {
            "search": filter_query,
            "filter": f"publication_year:{year}",
            "per_page": 1,
        }
        url = OPENALEX + "?" + urllib.parse.urlencode(params)
        with urllib.request.urlopen(url, timeout=60) as resp:
            data = json.load(resp)
        per_year.append(int(data.get("meta", {}).get("count", 0)))
        time.sleep(0.15)
    params = {"search": filter_query, "per_page": 1}
    url = OPENALEX + "?" + urllib.parse.urlencode(params)
    with urllib.request.urlopen(url, timeout=60) as resp:
        data = json.load(resp)
    return int(data.get("meta", {}).get("count", 0)), per_year


def fetch_top_venues(polymer_key: str, filter_query: str, n: int = 5) -> list[dict]:
    params = {
        "search": filter_query,
        "per_page": 50,
        "sort": "cited_by_count:desc",
    }
    url = OPENALEX + "?" + urllib.parse.urlencode(params)
    with urllib.request.urlopen(url, timeout=60) as resp:
        data = json.load(resp)
    venue_counts: dict[str, int] = defaultdict(int)
    for work in data.get("results", []):
        for loc in work.get("locations", []) or []:
            src = loc.get("source") or {}
            name = src.get("display_name")
            if name:
                venue_counts[name] += 1
    top = sorted(venue_counts.items(), key=lambda x: -x[1])[:n]
    return [{"polymer": polymer_key, "venue": v, "count": c} for v, c in top]


def main() -> None:
    years = list(range(2015, 2026))
    summary: dict = {
        "api": "https://api.openalex.org",
        "accessed": time.strftime("%Y-%m-%d"),
        "queries": QUERIES,
        "families": {},
        "notes": (
            "OpenAlex work counts for Boolean search strings; not experimental transfection "
            "measurements. Useful for quantifying publication emphasis by polymer class."
        ),
    }
    totals = []
    for key, q in QUERIES.items():
        total, per_year = fetch_count(q)
        summary["families"][key] = {
            "total_works": total,
            "per_year_2015_2025": {str(y): c for y, c in zip(years, per_year)},
            "top_venues_sample": fetch_top_venues(key, q),
        }
        totals.append((key, total))
        time.sleep(0.2)

    totals.sort(key=lambda x: -x[1])
    summary["ranking_by_total_works"] = [{"family": k, "total_works": v} for k, v in totals]
    pbae_share = summary["families"]["PBAE"]["total_works"] / max(
        1, sum(summary["families"][k]["total_works"] for k in QUERIES)
    )
    summary["pbae_fraction_of_five_family_total"] = float(pbae_share)

    # Figure 1: bar chart of totals
    fig, ax = plt.subplots(figsize=(6, 4))
    labels = [k for k, _ in totals]
    vals = [v for _, v in totals]
    ax.bar(labels, vals, color="#2c5aa0")
    ax.set_ylabel("OpenAlex works (search count)")
    ax.set_title("Indexed literature volume by polymer class (OpenAlex)")
    fig.tight_layout()
    fig.savefig(FIG / "fig1_openalex_totals.png", dpi=150)
    plt.close(fig)

    # Figure 2: yearly trends
    fig, ax = plt.subplots(figsize=(7, 4))
    for key in QUERIES:
        ydict = summary["families"][key]["per_year_2015_2025"]
        ax.plot(years, [ydict[str(yr)] for yr in years], marker="o", label=key, ms=4)
    ax.set_xlabel("Publication year")
    ax.set_ylabel("Works per year")
    ax.legend(fontsize=8)
    ax.set_title("Publication velocity 2015–2025 (OpenAlex)")
    fig.tight_layout()
    fig.savefig(FIG / "fig2_openalex_years.png", dpi=150)
    plt.close(fig)

    # Figure 3: stacked yearly shares
    mat = np.array(
        [
            [summary["families"][k]["per_year_2015_2025"][str(yr)] for yr in years]
            for k in QUERIES
        ],
        dtype=float,
    )
    row_sums = mat.sum(axis=0)
    row_sums[row_sums == 0] = 1
    shares = mat / row_sums
    fig, ax = plt.subplots(figsize=(7, 4))
    bottom = np.zeros(len(years))
    for i, key in enumerate(QUERIES):
        ax.bar(years, shares[i], bottom=bottom, label=key)
        bottom += shares[i]
    ax.set_ylabel("Share of five-family works")
    ax.set_xlabel("Year")
    ax.legend(fontsize=7, ncol=2)
    ax.set_title("Relative emphasis among polymer classes")
    fig.tight_layout()
    fig.savefig(FIG / "fig3_openalex_shares.png", dpi=150)
    plt.close(fig)

    out = ROOT / "results.json"
    out.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    pack_results = Path(
        "/cursor/stores/bc-e09a7ff0-2ccf-452f-8813-dc21cad06c08/docs/articles/6-RESUB-DEC21/mrna-delivery/results.json"
    )
    if pack_results.parent.exists():
        pack_results.write_text(out.read_text(encoding="utf-8"), encoding="utf-8")
        fig_pack = pack_results.parent / "figures"
        fig_pack.mkdir(exist_ok=True)
        for name in ["fig1_openalex_totals.png", "fig2_openalex_years.png", "fig3_openalex_shares.png"]:
            shutil.copy2(FIG / name, fig_pack / name)
    print(json.dumps({"families": {k: v["total_works"] for k, v in summary["families"].items()}}, indent=2))


if __name__ == "__main__":
    main()