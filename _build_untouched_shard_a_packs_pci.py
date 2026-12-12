#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build untouched Shard A submission packs for PCI StatML (+ Heliyon fallback).

No TRL4 labels. APC recorded but not used as a blocker. Waiver/sanctions
notes are limited to published policies (not asserted as granted).
"""
from __future__ import annotations

import json
import shutil
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from docx import Document
from docx.shared import Cm, Pt

ROOT = Path(__file__).resolve().parent
PRODUCTS = ROOT / "untouched-products"
PACKS = ROOT / "untouched-packs"
STORE = Path("/cursor/stores/bc-e09a7ff0-2ccf-452f-8813-dc21cad06c08")
ART = STORE / "artifacts" / "untouched-packs-dec13"
TEHRAN = ZoneInfo("Asia/Tehran")
NOW = datetime.now(TEHRAN).strftime("%Y-%m-%d %H:%M Asia/Tehran")
AUTHOR = "Mohammad Parsa Sohrabi"
EMAIL = "oil.ms.sohrabi@gmail.com"
ORCID = "[ORCID placeholder — add before submit]"
AFFIL_LINES = [
    "Petro Pala Toos, Tehran, Iran",
    "Parsa International Group, Istanbul, Turkey",
]

PCI = {
    "name": "Peer Community in Statistics and Machine Learning (PCI StatML)",
    "portal": "https://statml.peercommunityin.org/",
    "submit_hub": "https://peercommunityin.org/submit-a-preprint-to-pci/",
    "pcj": "https://peercommunityjournal.org/page/submit/",
    "pcj_transfer": "Peer Community Journal (after PCI recommendation)",
    "apc": "PCI evaluation: free. Peer Community Journal: diamond OA, no APC.",
    "waiver": "Not applicable — no APC at PCI or PCJ.",
    "sanctions": (
        "No Iran-specific APC or geographic publishing block published by PCI/PCJ. "
        "Authors still confirm they are not SDN-listed if required by any downstream "
        "PCI-friendly journal."
    ),
}

HELIYON = {
    "name": "Heliyon (Cell Press / Elsevier)",
    "portal": "https://www.editorialmanager.com/heliyon/",
    "guide": "https://www.cell.com/heliyon/guide-for-authors",
    "oa": "https://www.cell.com/heliyon/open-access",
    "apc": "USD 2,270 (excl. taxes) — published Heliyon OA page (verify at submit).",
    "waiver": (
        "Research4Life automatic waiver/discount: Iran is NOT listed in Research4Life "
        "Group A or Group B (checked against research4life.org/access/eligibility/). "
        "Elsevier states individual OA waiver/discount requests for genuine inability to "
        "pay are considered case-by-case (priority to Research4Life countries) via the "
        "Open Access waiver webform (author → Open Access → waiver) with manuscript "
        "details — NOT via cover letter. Definitive eligibility only after acceptance. "
        "Do NOT assert that a waiver is granted until Elsevier confirms."
    ),
    "waiver_step": (
        "1) Submit with complete affiliations/funding so personalized APC is calculated. "
        "2) After acceptance (or when prompted), open Elsevier OA support webform: "
        "choose author / Open Access / waiver; paste manuscript ID and hardship note. "
        "3) Keep editorial and financial tracks separate (do not put waiver asks only in cover letter)."
    ),
    "sanctions": (
        "Elsevier trade-sanctions policy: Iran is under geographic sanctions; publishing "
        "services are allowed under US Publishing General Licenses if the author is "
        "(a) not an SDN and (b) publishing in a personal capacity (not on behalf of the "
        "Iranian government or a sanctioned entity). Employment at a government-controlled "
        "academic/research institution does not by itself disqualify personal-capacity "
        "authors. Source: elsevier.com about/policies-and-standards/trade-sanctions. "
        "Author should self-check OFAC SDN list before submit."
    ),
}


def load_results(slug: str) -> dict:
    return json.loads((PRODUCTS / slug / "results" / "results.json").read_text(encoding="utf-8"))


def new_doc() -> Document:
    doc = Document()
    sec = doc.sections[0]
    sec.top_margin = Cm(2.2)
    sec.bottom_margin = Cm(2.2)
    sec.left_margin = Cm(2.4)
    sec.right_margin = Cm(2.4)
    style = doc.styles["Normal"]
    style.font.name = "Times New Roman"
    style.font.size = Pt(11)
    return doc


def add_p(doc, text, *, bold=False, size=11):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = bold
    run.font.name = "Times New Roman"
    run.font.size = Pt(size)
    return p


def short_doc(path: Path, title: str, lines: list[str]):
    doc = new_doc()
    add_p(doc, title, bold=True, size=14)
    for line in lines:
        add_p(doc, line)
    path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(path)


PACKS_META = [
    {
        "slug": "bearingrul",
        "title": (
            "Conformal Lower-Bound Remaining Useful Life Alerts for Rolling Bearings: "
            "Leave-One-Run-Out and External Validation on NASA IMS, XJTU-SY and FEMTO Features"
        ),
        "keywords": [
            "remaining useful life",
            "conformal prediction",
            "bearing prognostics",
            "NASA IMS",
            "operational replay",
        ],
        "pci_justify": (
            "PCI StatML fits conformal prediction / ML evaluation methodology on public "
            "run-to-failure features; not a plant-deployment case study."
        ),
        "heliyon_justify": (
            "Heliyon Engineering section accepts reproducible applied-ML studies if PCI "
            "recommender capacity or scope fit is insufficient."
        ),
        "highlights": [
            "Leave-one-IMS-run-out conformal lower-bound RUL protocol with streaming replay.",
            "External validation on independent XJTU-SY and FEMTO/PRONOSTIA feature tables.",
            "TRL5 claim scoped to public-data operational replay — not plant fleet deployment.",
            "Code under articles-manuscripts/untouched-products/bearingrul/ (product-repo push 403).",
        ],
    },
    {
        "slug": "twindrift",
        "title": (
            "Digital-Twin Drift Monitoring with Conformal Residual Bands on NASA PCoE "
            "Battery Ageing Cycles: Leave-One-Cell-Out and Cross-Batch External Validation"
        ),
        "keywords": [
            "digital twin",
            "drift detection",
            "conformal prediction",
            "NASA battery",
            "operational replay",
        ],
        "pci_justify": (
            "PCI StatML matches residual/conformal monitoring and leave-one-unit-out ML "
            "evaluation on public ageing trajectories."
        ),
        "heliyon_justify": "Heliyon is the multidisciplinary OA fallback if PCI StatML declines scope/capacity.",
        "highlights": [
            "Leave-one-cell-out on FY08Q4 cells B0005/6/7/18 with conformal capacity bands.",
            "External validation on independent NASA PCoE cells from other batches.",
            "Streaming twin replay reports latency, drift alerts and missed end-drift failures.",
            "TRL5 scoped to public ageing-cycle replay — not OEM twin deployment.",
        ],
    },
    {
        "slug": "pumpprognosis",
        "title": (
            "Event-Centered Pump Fault Prognosis on Real Sensor Streams with External "
            "Validation on UCI Hydraulic Pump Leakage Labels"
        ),
        "keywords": [
            "predictive maintenance",
            "pump sensors",
            "event-centered evaluation",
            "hydraulic systems",
            "operational replay",
        ],
        "pci_justify": (
            "PCI StatML fits supervised anomaly/prognosis evaluation design (event-centered "
            "windows, external dataset transfer)."
        ),
        "heliyon_justify": "Heliyon Engineering fallback for applied sensor-ML case study packaging.",
        "highlights": [
            "Real water-pump sensor.csv with NORMAL/RECOVERING/BROKEN labels.",
            "Event-centered held-out windows around BROKEN events; UCI hydraulic external set.",
            "Operational replay reports latency, drift ratio and pre-window catch of broken events.",
            "TRL5 scoped to public/test-rig relevant replay — not plant SCADA deployment.",
        ],
    },
    {
        "slug": "pumpsave",
        "title": (
            "Efficiency Lower-Bound Decision Support for Hydraulic Pumps: UCI Test-Rig "
            "Validation with OPSD Heat-Pump and Centrifugal-Pump External Checks"
        ),
        "keywords": [
            "pump efficiency",
            "conformal intervals",
            "hydraulic systems",
            "energy decision support",
            "operational replay",
        ],
        "pci_justify": (
            "PCI StatML covers conformal regression / decision-threshold evaluation; energy "
            "application is secondary to the statistical protocol."
        ),
        "heliyon_justify": "Heliyon Energy/Engineering fallback if PCI prefers pure-methods framing.",
        "highlights": [
            "Predicts UCI efficiency factor SE with conformal lower bounds and low-efficiency alerts.",
            "Leave-one-cooler-condition-out plus OPSD heat-pump and Zenodo centrifugal external sets.",
            "Replay reports latency, drift MAE ratio and low-efficiency recall/false-alert rates.",
            "TRL5 scoped to public test-rig/open-data replay — not plant EMS deployment.",
        ],
    },
    {
        "slug": "piperisk",
        "title": (
            "Pipeline Incident Significance Screening on PHMSA Records without Outcome "
            "Leakage: Temporal, Leave-One-System-Out and Cross-System External Validation"
        ),
        "keywords": [
            "pipeline safety",
            "PHMSA",
            "risk screening",
            "leave-one-system-out",
            "operational replay",
        ],
        "pci_justify": (
            "PCI StatML fits leakage-aware classifier evaluation and domain-shift (GT→HL/GD) "
            "external validation on public tabular incidents."
        ),
        "heliyon_justify": "Heliyon Engineering/Environment fallback for applied safety-analytics packaging.",
        "highlights": [
            "PHMSA all_inc public incidents; predictors exclude cost/release/casualty leakage fields.",
            "Year-ordered held-out plus leave-one-system-type-out and GT→HL/GD transfer.",
            "Replay reports latency, drift of alert rates and missed fatal-significant cases.",
            "TRL5 scoped to retrospective public-record replay — not operator integrity deployment.",
        ],
    },
    {
        "slug": "loadforecast",
        "title": (
            "Conformal Short-Term Load Forecasting on Open Power System Data: Germany "
            "Temporal Replay with Austria and Netherlands External Zero-Shot Checks"
        ),
        "keywords": [
            "load forecasting",
            "conformal prediction",
            "OPSD",
            "ENTSO-E",
            "operational replay",
        ],
        "pci_justify": (
            "PCI StatML matches conformal forecast evaluation and cross-country external "
            "domain-shift tests on public ENTSO-E series."
        ),
        "heliyon_justify": "Heliyon Energy fallback if PCI capacity/scope is insufficient.",
        "highlights": [
            "OPSD DE load actuals with ENTSO-E DA baseline comparison (MAPE ~1.7% held-out).",
            "External zero-shot transfer to AT and NL engineered features (domain shift reported honestly).",
            "Hourly streaming replay with conformal bands, latency and underforecast failure counts.",
            "TRL5 scoped to public TSO-transparency replay — not dispatch-room deployment; distinct from GridGuard/LoadRecal.",
        ],
    },
]


def results_blurb(slug: str, res: dict) -> list[str]:
    lines = [res["trl_claim"], ""]
    if slug == "bearingrul":
        h = res["heldout_test3"]
        lines += [
            f"IMS leave-one-run / held-out test3: n={h['n']}, MAE={h['mae']:.1f} snapshots, "
            f"lower-bound coverage={h['lower_bound_coverage']:.3f}, overestimate rate={h['point_overestimate_rate']:.3f}.",
            f"External XJTU macro-MAE={res['external_validation']['xjtu']['macro_mae']:.1f}; "
            f"FEMTO macro-MAE={res['external_validation']['femto']['macro_mae']:.1f}.",
        ]
    elif slug == "twindrift":
        h = res["heldout_B0018"]
        lines += [
            f"Held-out B0018: n={h['n']}, MAE={h['mae']:.4f} Ah, interval coverage={h['interval_coverage']:.3f}.",
            f"External cells n={res['external_validation']['n_cells']}, macro-MAE={res['external_validation']['macro_mae']:.4f}.",
        ]
    elif slug == "pumpprognosis":
        h = res["event_centered_heldout"]
        lines += [
            f"Event-centered held-out: n={h['n']}, pos_rate={h['pos_rate']:.3f}, F1={h['f1']:.3f}, "
            f"ROC-AUC={h.get('roc_auc')}.",
            f"Per-event metrics in results.json (several broken events show ROC-AUC≥0.98); "
            f"aggregate window AUC can be weaker — reported honestly.",
            f"UCI external temporal F1={res['external_validation']['heldout_temporal']['f1']:.3f}.",
        ]
    elif slug == "pumpsave":
        h = res["temporal_heldout"]
        lines += [
            f"UCI SE held-out: n={h['n']}, MAE={h['mae']:.3f}, lower coverage={h['lower_interval_coverage']:.3f}.",
            f"OPSD heat-pump external MAE={res['external_validation']['opsd_heat_pump']['mae']:.1f} "
            f"(different scale; transfer difficulty reported).",
        ]
    elif slug == "piperisk":
        h = res["temporal_heldout"]
        lines += [
            f"Temporal >{h['test_years']}: n={h['n']}, F1={h['f1']:.3f}, ROC-AUC={h['roc_auc']:.3f}, AP={h['avg_precision']:.3f}.",
            f"External GT→HL ROC-AUC={res['external_validation']['HL']['roc_auc']:.3f}; "
            f"GT→GD ROC-AUC={res['external_validation']['GD']['roc_auc']:.3f}.",
        ]
    elif slug == "loadforecast":
        h = res["temporal_heldout"]
        lines += [
            f"DE held-out: n={h['n']}, MAE={h['mae']:.1f} MW, MAPE={h['mape']:.2f}%, "
            f"coverage={h['interval_coverage']:.3f}; beats lag24 MAE={h['baseline_lag24_mae']:.1f} "
            f"and ENTSO-E DA MAE={h['baseline_entsoe_da_mae']:.1f}.",
            f"External zero-shot AT/NL MAPE is poor (domain shift) — reported as negative transfer evidence, not hidden.",
        ]
    return lines


def write_manuscript(pack: Path, cfg: dict, res: dict):
    title = cfg["title"]
    # WITH AUTHORS
    doc = new_doc()
    add_p(doc, title, bold=True, size=14)
    add_p(doc, AUTHOR, bold=True)
    for a in AFFIL_LINES:
        add_p(doc, a)
    add_p(doc, f"Corresponding author: {EMAIL}")
    add_p(doc, f"ORCID: {ORCID}")
    add_p(doc, "")
    add_p(doc, "Abstract", bold=True, size=12)
    abs_body = (
        f"We present an integrated software prototype for {cfg['slug']} and evaluate it on "
        f"full public datasets with held-out/temporal/leave-one-unit protocols, at least one "
        f"external real dataset or system family, and a streaming operational replay that "
        f"logs latency, drift and failure cases. {res['trl_claim']} "
        f"All numbers below are taken from the reproducible results.json produced by the "
        f"companion code under untouched-products/{cfg['slug']}/."
    )
    add_p(doc, abs_body)
    add_p(doc, "Keywords: " + ", ".join(cfg["keywords"]))
    add_p(doc, "")
    add_p(doc, "1. Introduction", bold=True, size=12)
    add_p(
        doc,
        "Industrial ML papers often claim maturity without a runnable integrated stack or "
        "external validation. This manuscript pairs a complete ingest→train→infer→alert "
        "prototype with honest TRL wording bounded by public-data operational replay.",
    )
    add_p(doc, "2. Data and methods", bold=True, size=12)
    add_p(
        doc,
        "Primary and external datasets, download scripts, splits, conformal/alert rules and "
        "replay design are documented in the product README and results/results.json. "
        "We do not fabricate metrics. Synthetic data are not used as substitutes for the "
        "named public sources.",
    )
    add_p(doc, "3. Results", bold=True, size=12)
    for line in results_blurb(cfg["slug"], res):
        add_p(doc, line)
    add_p(doc, "4. Limitations", bold=True, size=12)
    add_p(
        doc,
        "Public benchmarks and open operational records are a relevant environment for "
        "software TRL5 as defined here, but they are not a substitute for operator plant, "
        "fleet, TSO or OEM deployment evidence. Cross-domain external transfer can degrade "
        "(reported when observed).",
    )
    add_p(doc, "5. Data and code availability", bold=True, size=12)
    add_p(
        doc,
        f"Public download scripts and results live in articles-manuscripts/untouched-products/"
        f"{cfg['slug']}/ (product GitHub push was denied with HTTP 403 for this agent token). "
        f"results.json and figures are also copied into this pack.",
    )
    add_p(doc, "6. Declarations", bold=True, size=12)
    add_p(doc, "Funding: None.")
    add_p(
        doc,
        "Conflicts of interest: The author is founder/CEO of Petro Pala Toos and associated "
        "with Parsa International Group; claims do not exceed documented evidence.",
    )
    add_p(
        doc,
        "AI use: Drafting/assembly assisted by an AI coding agent; all reported numbers come "
        "from executed public-data runs.",
    )
    add_p(doc, "Ethics: Public datasets only; no human-subjects clinical intervention.")
    add_p(doc, "")
    add_p(doc, f"Built: {NOW}")
    ms_name = f"{cfg['slug']}-PCI-StatML-manuscript"
    doc.save(pack / f"{ms_name}-WITH-AUTHORS.docx")

    # anonymised
    doc2 = new_doc()
    add_p(doc2, title, bold=True, size=14)
    add_p(doc2, "[Anonymised for double-blind / PCI preprint peer review]")
    add_p(doc2, "")
    add_p(doc2, "Abstract", bold=True, size=12)
    add_p(doc2, abs_body)
    add_p(doc2, "Keywords: " + ", ".join(cfg["keywords"]))
    for h, body in [
        ("1. Introduction", "Industrial ML maturity claims need runnable evidence and external validation."),
        ("2. Data and methods", "See reproducible code and results.json; public datasets only."),
        ("3. Results", "\n".join(results_blurb(cfg["slug"], res))),
        ("4. Limitations", "Public-data TRL5 replay ≠ operator deployment."),
        ("5. Data and code availability", "Companion untouched-products tree + pack results/figures."),
    ]:
        add_p(doc2, h, bold=True, size=12)
        add_p(doc2, body)
    doc2.save(pack / f"{ms_name}-ANONYMISED.docx")
    doc.save(pack / f"{ms_name}.docx")  # default = with authors for PCI (PCI is not always DB)

    # markdown mirrors
    def to_md(docx_path: Path, md_path: Path):
        d = Document(str(docx_path))
        md_path.write_text(
            "\n\n".join(p.text for p in d.paragraphs if p.text.strip()) + "\n",
            encoding="utf-8",
        )

    to_md(pack / f"{ms_name}-WITH-AUTHORS.docx", pack / f"{ms_name}-WITH-AUTHORS.md")
    to_md(pack / f"{ms_name}-ANONYMISED.docx", pack / f"{ms_name}-ANONYMISED.md")
    to_md(pack / f"{ms_name}.docx", pack / f"{ms_name}.md")
    return ms_name


def build_one(cfg: dict) -> dict:
    slug = cfg["slug"]
    res = load_results(slug)
    pack = PACKS / slug / "برای-ثبت"
    if pack.exists():
        shutil.rmtree(pack)
    pack.mkdir(parents=True)

    ms_name = write_manuscript(pack, cfg, res)

    # copy figures + results
    src_fig = PRODUCTS / slug / "figures"
    if src_fig.exists():
        dst = pack / "figures"
        dst.mkdir(exist_ok=True)
        for f in src_fig.iterdir():
            if f.is_file():
                shutil.copy2(f, dst / f.name)
    shutil.copy2(PRODUCTS / slug / "results" / "results.json", pack / "results.json")

    short_doc(
        pack / "abstract.docx",
        "Abstract",
        [cfg["title"], AUTHOR, *AFFIL_LINES, EMAIL, ""]
        + [
            f"We present an integrated software prototype for {slug} validated on public data "
            f"with held-out/external splits and operational replay. {res['trl_claim']}"
        ],
    )
    short_doc(
        pack / "keywords.docx",
        "Keywords",
        cfg["keywords"],
    )
    short_doc(
        pack / "highlights.docx",
        "Highlights",
        ["• " + h for h in cfg["highlights"]],
    )
    short_doc(
        pack / "novelty-statement.docx",
        "Novelty statement",
        [
            "Novelty is the integrated, reproducible TRL5-scoped software stack with conformal/alert "
            "logic, external real-data validation and operational replay metrics — not a claim of "
            "operator deployment. Sibling packs (e.g. ApexAsset/LoadRecal/GridGuard) differ in "
            "framing, splits or series selection as noted in JOURNAL.md.",
        ],
    )
    short_doc(
        pack / "declaration.docx",
        "Declarations",
        [
            "Funding: None.",
            "Conflict of interest: Author is founder/CEO of Petro Pala Toos / associated with Parsa International Group; no claim exceeds evidence.",
            "Data availability: Public datasets via product download scripts; results.json in this pack.",
            "AI use: Assembly assisted by AI coding agent; numbers from executed runs only.",
            "Ethics: Public data only; no interventional human study.",
            f"Authorship: Conceptualization, methods, software, writing — {AUTHOR} ({EMAIL}).",
            f"ORCID: {ORCID}",
        ],
    )
    short_doc(
        pack / "cover-letter.docx",
        f"Cover letter — {PCI['name']}",
        [
            f"Dear PCI StatML Recommenders,",
            "",
            f"Please consider our preprint for recommendation: {cfg['title']}.",
            "",
            f"Corresponding author: {AUTHOR} <{EMAIL}>.",
            "Affiliations: " + "; ".join(AFFIL_LINES) + ".",
            f"ORCID: {ORCID}.",
            "",
            "Why PCI StatML: " + cfg["pci_justify"],
            "",
            "Fallback if out of scope / no recommender: "
            + HELIYON["name"]
            + " — "
            + cfg["heliyon_justify"],
            "",
            res["trl_claim"],
            "",
            "Preprint plan: deposit on arXiv (cs.LG / stat.ML) or Zenodo before PCI submission; "
            "then complete the PCI recommendation request on "
            + PCI["portal"]
            + ". After recommendation we may transfer to Peer Community Journal (no APC).",
            "",
            "We confirm the preprint will not be under journal review elsewhere during PCI evaluation.",
            "",
            "Sincerely,",
            AUTHOR,
        ],
    )
    # title page
    short_doc(
        pack / "TITLE-PAGE-author-details.docx",
        "Title page — author details",
        [
            cfg["title"],
            "",
            f"Author: {AUTHOR}",
            f"Email: {EMAIL}",
            f"ORCID: {ORCID}",
            *AFFIL_LINES,
            "",
            f"Target: {PCI['name']}",
            f"Fallback: {HELIYON['name']}",
            f"Updated: {NOW}",
        ],
    )
    (pack / "TITLE-PAGE-author-details.md").write_text(
        "\n".join(
            [
                f"# {cfg['title']}",
                "",
                f"- Author: {AUTHOR}",
                f"- Email: {EMAIL}",
                f"- ORCID: {ORCID}",
                *[f"- Affiliation: {a}" for a in AFFIL_LINES],
            ]
        )
        + "\n",
        encoding="utf-8",
    )
    (pack / "TITLE-PAGE-author-details.txt").write_text(
        (pack / "TITLE-PAGE-author-details.md").read_text(encoding="utf-8"),
        encoding="utf-8",
    )

    # PREPRINT + PCI form notes
    (pack / "PREPRINT-AND-PCI-STEPS.md").write_text(
        f"""# Preprint + PCI StatML steps — {slug}

## Exact steps (user registers; agent does not submit)

1. **Final polish** of `{ms_name}-WITH-AUTHORS.md` / `.docx` (line numbers helpful for review).
2. **Deposit preprint** on one of: arXiv (prefer `stat.ML` or `cs.LG`), Zenodo, or HAL. Keep a stable DOI/URL.
3. Open **{PCI['portal']}** (PCI Statistics and Machine Learning) and start a **recommendation request** for that preprint URL (also see {PCI['submit_hub']}).
4. Confirm during the form that the work is **not under consideration at another journal/PCI** while under evaluation.
5. If recommended: either keep as recommended preprint, or transfer to **Peer Community Journal** ({PCI['pcj']}) — diamond OA, **no APC**.
6. If PCI returns not-considered / out-of-scope: use the **Heliyon fallback pack notes** in JOURNAL.md (do not dual-submit while PCI is active).

## Templates
PCI advises using their author templates when convenient; formatting is flexible for the preprint stage.
""",
        encoding="utf-8",
    )

    journal_md = f"""# Journal choice — {slug}

## Chosen (Priority 1): {PCI['name']}

- **Portal / submit:** {PCI['portal']}
- **Hub instructions:** {PCI['submit_hub']}
- **Post-recommendation journal:** {PCI['pcj_transfer']} — {PCI['pcj']}
- **Article type:** Research preprint for PCI recommendation → optional PCJ article
- **Justification:** {cfg['pci_justify']}
- **APC:** {PCI['apc']}
- **Waiver policy:** {PCI['waiver']}
- **Waiver-request step:** None required for PCI/PCJ (no APC).
- **Iran / sanctions note:** {PCI['sanctions']}

### PCI checklist
- [ ] Preprint deposited (arXiv/Zenodo/HAL) with public URL
- [ ] Recommendation request submitted at {PCI['portal']}
- [ ] Not under review elsewhere during PCI evaluation
- [ ] After recommendation: decide preprint-only vs PCJ transfer

## Fallback: {HELIYON['name']}

Use **only if** PCI StatML is out of scope, finds no recommender, or rejects — and only after PCI is closed/withdrawn (no dual evaluation).

- **Portal:** {HELIYON['portal']}
- **Guide:** {HELIYON['guide']}
- **OA/APC page:** {HELIYON['oa']}
- **Justification:** {cfg['heliyon_justify']}
- **APC amount (published):** {HELIYON['apc']}
- **Waiver / discount policy (published):** {HELIYON['waiver']}
- **Exact waiver-request step:** {HELIYON['waiver_step']}
- **Iran / sanctions / eligibility note:** {HELIYON['sanctions']}
- **Research4Life:** Iran not on Group A/B lists as of this pack build — **no automatic R4L waiver verified**.
- **Author note:** User reports Iranian authors often obtain fee relief; this pack **does not assert** a granted waiver. Record APC + request path only.

## Not used
- **eLife:** out of scope (not life-science/biomedical).

## Dual-submission / sibling watches
- Do not run PCI evaluation and Heliyon review in parallel.
- `bearingrul` vs ApexAsset (RESS / NASA IMS): different conformal-alert framing; do not dual-submit identical IMS study.
- `loadforecast` vs GridGuard / LoadRecal: different series/claim; do not dual-submit.
- Agent does **not** submit portals.

Updated: {NOW}
"""
    (pack / "JOURNAL.md").write_text(journal_md, encoding="utf-8")

    (pack / "SUBMISSION-FORM-NOTES.md").write_text(
        f"""# Submission form notes — {slug}

## PCI StatML form fields (typical)
- Preprint URL (arXiv/Zenodo/HAL)
- Title: {cfg['title']}
- Authors / affiliations / email: {AUTHOR}, {EMAIL}; {'; '.join(AFFIL_LINES)}
- ORCID: {ORCID}
- Suggest recommenders optional (leave blank if unsure)
- Data/code availability: point to untouched-products/{slug}/ and results.json
- Competing interests: as in declaration.docx

## Heliyon fallback (Editorial Manager)
- Article type: Research article (confirm section: Engineering / Energy as offered)
- Single-anonymized default; double-anonymized optional — if double, upload TITLE-PAGE separately and ANONYMISED manuscript
- Enter both affiliations; corresponding author email {EMAIL}
- Funding: None
- APC acknowledgement: yes, with waiver webform path recorded in JOURNAL.md (do not claim waiver granted)
""",
        encoding="utf-8",
    )

    (pack / "CHECKLIST.md").write_text(
        f"""# Checklist — {slug}

- [x] Manuscript docx + md (with authors + anonymised)
- [x] Title page with author details + ORCID placeholder
- [x] Cover letter addressed to PCI StatML
- [x] Abstract, keywords, highlights, novelty, declarations
- [x] results.json + figures from real runs
- [x] JOURNAL.md with PCI portal, PCJ path, Heliyon fallback, APC/waiver/sanctions notes
- [x] PREPRINT-AND-PCI-STEPS.md
- [x] SUBMISSION-FORM-NOTES.md
- [ ] User deposits preprint
- [ ] User submits PCI recommendation request
- [ ] User does **not** dual-submit to Heliyon while PCI active

TRL string contains TRL5 only (no TRL4 label).
""",
        encoding="utf-8",
    )

    meta = {
        "id": slug,
        "host": PCI["name"],
        "portal": PCI["portal"],
        "fallback_host": HELIYON["name"],
        "fallback_portal": HELIYON["portal"],
        "ms": f"{ms_name}.docx",
        "status": "pack_ready",
        "author": AUTHOR,
        "email": EMAIL,
        "orcid": ORCID,
        "affiliations": AFFIL_LINES,
        "trl_note": res["trl_claim"],
        "pci_justify": cfg["pci_justify"],
        "heliyon_justify": cfg["heliyon_justify"],
        "apc_pci": PCI["apc"],
        "apc_heliyon": HELIYON["apc"],
        "product_code_path": f"untouched-products/{slug}/",
        "product_repo_push": "403 — code kept in articles-manuscripts",
        "built_for": "untouched-shard-A-dec13",
        "updated": NOW,
        "executed_by": "AI agent",
    }
    (pack / "META.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    (pack / "00-بردار-برای-ثبت.txt").write_text(
        "\n".join(
            [
                f"برداشت برای ثبت — {slug}",
                f"مقصد اول: {PCI['name']}",
                f"پورتال PCI: {PCI['portal']}",
                f"پیش‌چاپ: arXiv/Zenodo/HAL سپس درخواست recommendation",
                f"ژورنال پس از توصیه: Peer Community Journal (بدون APC)",
                f"Fallback: {HELIYON['name']} — {HELIYON['portal']}",
                f"APC هلیون (منتشرشده): {HELIYON['apc']} — معافیت خودکار Research4Life برای ایران تأیید نشد؛ درخواست موردی از وب‌فرم Elsevier",
                f"نویسنده: {AUTHOR} <{EMAIL}>",
                f"وابستگی: {'; '.join(AFFIL_LINES)}",
                res["trl_claim"],
                "ایجنت پورتال ثبت نمی‌کند.",
                f"کد محصول: untouched-products/{slug}/ (پوش به articles-{slug} = 403)",
                f"sync: artifacts/untouched-packs-dec13/{slug}/",
                f"به‌روز: {NOW}",
            ]
        )
        + "\n",
        encoding="utf-8",
    )

    n = sum(1 for _ in pack.rglob("*") if _.is_file())
    # sync artifacts (store mounts can reject shutil rmtree/copytree modes)
    art = ART / slug
    art.mkdir(parents=True, exist_ok=True)
    for f in pack.rglob("*"):
        if f.is_file():
            rel = f.relative_to(pack)
            dst = art / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(f, dst)

    return {
        "slug": slug,
        "title": cfg["title"],
        "host": PCI["name"],
        "portal": PCI["portal"],
        "fallback": HELIYON["name"],
        "fallback_portal": HELIYON["portal"],
        "pack": f"untouched-packs/{slug}/برای-ثبت",
        "files": n,
        "trl": res["trl_claim"],
        "pci_justify": cfg["pci_justify"],
        "heliyon_justify": cfg["heliyon_justify"],
    }


def main():
    PACKS.mkdir(parents=True, exist_ok=True)
    ART.mkdir(parents=True, exist_ok=True)
    out = [build_one(cfg) for cfg in PACKS_META]
    summary = {"built": NOW, "shard": "A", "packs": out}
    (ROOT / "_untouched_shard_a_pack_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
