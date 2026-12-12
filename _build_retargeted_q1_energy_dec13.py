# -*- coding: utf-8 -*-
"""Rebuild energy/water packs for Scimago-Q1 SUB-0 (no APC) journals — 13 Dec 2026.

Slugs: adwr-jhe, adwr-streamflow, eign-methanol, spe-routing, global-eor,
       stratguard-reliability, ccus (+ journal-change mirrors).

No portal Submit. Honest TRL only. Author: Mohammad Parsa Sohrabi.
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
TEHRAN = ZoneInfo("Asia/Tehran")
NOW = datetime.now(TEHRAN).strftime("%Y-%m-%d %H:%M Asia/Tehran")
AUTHOR = "Mohammad Parsa Sohrabi"
EMAIL = "oil.ms.sohrabi@gmail.com"
AFFIL_ENERGY = "Petro Pala Toos, Tehran, Iran"
STORE_ART = Path(
    "/cursor/stores/bc-e09a7ff0-2ccf-452f-8813-dc21cad06c08/artifacts/retargeted-q1-dec13"
)
BUILT_FOR = "retargeted-q1-dec13"

SANCTIONS = (
    "Elsevier geographic sanctions include Iran. Publishing allowed if author is not SDN "
    "and publishes in personal capacity; employment at a government-controlled academic/"
    "research institution does not by itself disqualify (elsevier.com trade-sanctions)."
)
OA_STEP = (
    "At acceptance / rights form: choose subscription / publish under the subscription "
    "model (NOT Gold OA / NOT Open Access). Hybrid SUB-0 → USD 0 APC. Do not select "
    "Gold OA; Iran is not on Research4Life Group A/B so automatic R4L OA waiver does not apply."
)

PACKS = [
    {
        "slug": "adwr-jhe",
        "title": (
            "Where Do Conformal Streamflow Forecast Intervals Fail? "
            "Gauge-Level and Flow-State Coverage on 120 USGS Gauges"
        ),
        "host": "Journal of Hydrology",
        "portal": "https://www.editorialmanager.com/hydrol/",
        "guide": "https://www.sciencedirect.com/journal/journal-of-hydrology/publish/guide-for-authors",
        "peer_review": "single anonymized",
        "anonymised_required": False,
        "fallback": "ASCE Journal of Water Resources Planning and Management (Q1 Civil) or Environmental Modelling & Software",
        "prior": "Advances in Water Resources · ADWR-D-26-02170; planned ASCE JHE (Scimago Q2)",
        "ms_stem": "ADWR-JoH-streamflow-coverage-manuscript",
        "source_upload": "adwr-jhe-upload/برای-ثبت",
        "source_ms": "ADWR-JHE-streamflow-coverage-manuscript.docx",
        "source_md": "ADWR-JHE-streamflow-coverage-manuscript.md",
        "trl_note": (
            "TRL4 — public USGS daily discharge (120 gauges); empirical coverage numbers from "
            "prior ADWR-D-26-02170 retained. Not a deployed flood-warning system."
        ),
        "justify": (
            "Scimago Q1 Water Science & Technology; Elsevier hybrid SUB-0. Applied conformal "
            "coverage diagnostics on public USGS networks with hydrologic impact framing distinct "
            "from HydroGate hydrograph-state gating (HYDROL90703)."
        ),
        "pre_steps": (
            "MUTEX: do not also submit adwr-streamflow (same study family). Do not dual with "
            "HydroGate HYDROL90703. Do not resubmit ADWR or ASCE JHE. Confirm JoH EM login."
        ),
        "gaps": "Optional precip/snow forcing and LSTM baseline in a follow-up.",
        "keywords": [
            "streamflow forecasting",
            "conformal prediction",
            "prediction intervals",
            "USGS",
            "flow regimes",
            "hydrologic uncertainty",
        ],
        "highlights": [
            "Split-conformal 90% intervals tested on 120 USGS gauges",
            "Mean coverage 0.894; 7% of gauges below 0.85",
            "High-flow origin coverage falls vs low-flow states",
            "Learned models do not clearly beat persistence at 7-day",
            "Report coverage by flow state next to marginal coverage",
        ],
        "novelty": None,
        "figures_glob": None,
        "journal_change_slugs": ["adwr-jhe"],
        "supersede": [
            "adwr-jhe-upload",
            "journal-change/adwr-jhe",
        ],
        "framing_note": (
            "ADWR-D-26-02170 declined this applied empirical study as outside a fundamental remit. "
            "ASCE JHE is Scimago Q2 and is superseded here by Journal of Hydrology (Scimago Q1, "
            "hybrid subscription / no APC). Sibling HydroGate (hydrograph-state gating) is a "
            "different study already at Journal of Hydrology (HYDROL90703) — do not dual-submit."
        ),
    },
    {
        "slug": "adwr-streamflow",
        "title": (
            "Where Do Conformal Streamflow Forecast Intervals Fail? "
            "Gauge-Level and Flow-State Coverage on 120 USGS Gauges"
        ),
        "host": "Journal of Water Resources Planning and Management (ASCE)",
        "portal": "https://ascelibrary.org/journal/jwrmd5",
        "portal_em": "https://www.editorialmanager.com/JRNWRENG/",
        "guide": "https://ascelibrary.org/journal/jwrmd5",
        "peer_review": "single anonymized",
        "anonymised_required": False,
        "fallback": "Environmental Modelling & Software (Elsevier Q1 SUB-0)",
        "prior": "ADWR applied reject family; planned ASCE JHE (Scimago Q2)",
        "ms_stem": "ADWR-Streamflow-JWRPM-manuscript",
        "source_upload": "adwr-streamflow-upload/برای-ثبت",
        "source_ms": "ADWR-Streamflow-JHE-manuscript.docx",
        "source_md": None,
        "trl_note": (
            "TRL4 — USGS public gauges; conformal coverage measured; not field flood-warning deployment."
        ),
        "justify": (
            "ASCE JWRPM is Scimago Q1 Civil/Structural; hybrid OA optional (decline OA → no APC). "
            "Planning/management audience for where forecast intervals fail across a gauge network. "
            "Mutually exclusive with adwr-jhe → Journal of Hydrology."
        ),
        "pre_steps": (
            "MUTEX vs adwr-jhe (same conformal USGS study — register only ONE). Do not dual with "
            "HydroGate HYDROL90703 or DamOps JWRPM pack. Confirm ASCE Editorial Manager login. "
            "Unverified residual ASCE page charges: check acceptance invoice; OA APC is optional only."
        ),
        "gaps": "ASCE non-OA page charges not confirmed on a 2026 invoice sample.",
        "keywords": [
            "streamflow forecasting",
            "conformal prediction",
            "water resources planning",
            "USGS gauges",
            "forecast reliability",
            "coverage diagnostics",
        ],
        "highlights": [
            "Network-scale conformal coverage on 120 USGS gauges",
            "Gauge-level coverage ranges 0.73–0.95 at 90% nominal",
            "High-flow states show lower interval coverage",
            "Supports planning use of coverage diagnostics",
            "Honest TRL4 — public data only; no flood ops claim",
        ],
        "novelty": None,
        "figures_glob": ["f1.png", "f2.png", "f3.png", "f4.png", "f5.png", "f6.png"],
        "journal_change_slugs": ["adwr-streamflow-jhe"],
        "supersede": [
            "adwr-streamflow-upload",
            "journal-change/adwr-streamflow-jhe",
        ],
        "framing_note": (
            "Rewritten from the ADWR applied reject for water-resources planning and management. "
            "ASCE JHE (Scimago Q2) is replaced by ASCE JWRPM (Scimago Q1 Civil). Distinct from "
            "HydroGate JoH HYDROL90703 gating paper. MUTEX with adwr-jhe JoH pack."
        ),
    },
    {
        "slug": "eign-methanol",
        "title": (
            "Predictive Monitoring of Reformer Tube Creep and Methanol Catalyst Degradation: "
            "Generic Methods for Natural Gas to Methanol Plants"
        ),
        "host": "Chemical Engineering Journal",
        "portal": "https://www.editorialmanager.com/cej/",
        "guide": "https://www.sciencedirect.com/journal/chemical-engineering-journal/publish/guide-for-authors",
        "peer_review": "single anonymized",
        "anonymised_required": False,
        "fallback": "Fuel or Journal of Cleaner Production (both Q1 SUB-0)",
        "prior": "Chemical Engineering Research and Design (Scimago Q2)",
        "ms_stem": "EIGN-Methanol-CEJ-manuscript",
        "source_upload": "eign-methanol-upload/برای-ثبت",
        "source_ms": "EIGN-Methanol-creep-catalyst-manuscript.docx",
        "source_md": "EIGN-Methanol-creep-catalyst-manuscript.md",
        "trl_note": (
            "TRL3 — design/methods on simulated single-train data only; MAPE/warning numbers are "
            "design targets, not plant-measured. No client-confidential Apadana data disclosed."
        ),
        "justify": (
            "CEJ is Scimago Q1 Chem Eng / Industrial Mfg; Elsevier hybrid SUB-0. Fits process "
            "monitoring / digital-twin methods for methanol plants at a higher bar than ChERD (Q2)."
        ),
        "pre_steps": (
            "VERIFY EIGN-2027 conference manuscript/abstract status before journal full-paper "
            "submit. Confirm CEJ EM portal on journal homepage if EM shows site-under-development. "
            "Choose subscription / no Gold OA."
        ),
        "gaps": "Needs ≥2 years plant UT/catalyst history before TRL4/5 claims.",
        "keywords": [
            "methanol synthesis",
            "reformer tube creep",
            "catalyst degradation",
            "digital twin",
            "process monitoring",
            "TRL 3",
        ],
        "highlights": [
            "Integrated twin for reformer creep and catalyst life",
            "Larson–Miller + composition-based activity tracking",
            "Generic single-train methods; no client data disclosed",
            "Design targets only — MAPE/warnings not plant-validated",
            "Early-warning architecture for single-train methanol plants",
        ],
        "novelty": (
            "This paper presents a TRL 3 design for an integrated digital-twin monitoring "
            "architecture that jointly predicts reformer-tube remaining creep life and "
            "methanol-synthesis catalyst remaining activity from continuous DCS signals in a "
            "generic single-train natural-gas-to-methanol plant. Relative to periodic UT surveys "
            "and rule-based catalyst hour estimates, the design couples heat-transfer-based tube "
            "metal temperature, Barlow stress, and Larson–Miller damage with composition-derived "
            "activity and Arrhenius-type sintering/poisoning kinetics, feeding shared early-warning "
            "logic. Contribution is methodological/architectural. It does not introduce a new "
            "constitutive creep law, does not report plant-measured accuracy, and does not claim "
            "deployment; stated MAPE, correlation, and warning lead times are design targets."
        ),
        "figures_glob": None,
        "journal_change_slugs": [],
        "supersede": ["eign-methanol-upload"],
        "framing_note": (
            "Retargeted from Chemical Engineering Research and Design (Scimago Q2) to Chemical "
            "Engineering Journal (Scimago Q1, hybrid subscription / no APC)."
        ),
    },
    {
        "slug": "spe-routing",
        "title": (
            "Adaptive Multi-Criteria Data Routing for Heterogeneous Oil & Gas Field Telecom: "
            "A Design Study"
        ),
        "host": "Geoenergy Science and Engineering",
        "portal": "https://www.editorialmanager.com/geoen/",
        "guide": "https://www.sciencedirect.com/journal/geoenergy-science-and-engineering/publish/guide-for-authors",
        "peer_review": "single anonymized",
        "anonymised_required": False,
        "fallback": "Energy (Elsevier Q1 SUB-0)",
        "prior": "Journal of Petroleum Exploration and Production Technology (Scimago Q2)",
        "ms_stem": "SPE-Routing-Geoenergy-manuscript",
        "source_upload": "spe-routing-upload/برای-ثبت",
        "source_ms": "SPE-Routing-og-telecom-design-manuscript.docx",
        "source_md": "SPE-Routing-og-telecom-design-manuscript.md",
        "trl_note": (
            "TRL3 — architecture/design. Abstract uptime/cost figures are design targets / "
            "unverified abstract text only (product repo has README; no runnable simulator packaged)."
        ),
        "justify": (
            "Geoenergy S&E is Scimago Q1 Energy Eng./Geotech; hybrid SUB-0. Petroleum digitalisation "
            "design study for field telecom routing. Avoids JPEPT (Q2)."
        ),
        "pre_steps": (
            "VERIFY SPE Offshore Europe 2027 abstract status. Do not claim 99.97% uptime / 40% cost "
            "cut as measured Results. Some GEOEN packs were rejected for rebranding OOS — keep "
            "telecom/digitalisation framing explicit. Choose subscription / no Gold OA."
        ),
        "gaps": "Runnable simulator + public/synthetic link traces with CIs required for TRL4.",
        "keywords": [
            "oil and gas telecom",
            "multi-criteria routing",
            "Fuzzy AHP",
            "failover",
            "digitalisation",
            "TRL3",
        ],
        "highlights": [
            "Criticality-aware routing design for field telecom",
            "Fuzzy-AHP path utility across heterogeneous links",
            "Event-driven failover for critical streams specified",
            "Honest TRL3 — no field-measured uptime claimed",
            "Design targets only until runnable evaluation exists",
        ],
        "novelty": (
            "Design contribution: integrates continuous link monitoring, criticality classification, "
            "Fuzzy-AHP multi-criteria utility, and dual-mode failover for heterogeneous oil & gas "
            "field telecom. No new radio PHY. No measured field results in this pack."
        ),
        "figures_glob": None,
        "journal_change_slugs": [],
        "supersede": ["spe-routing-upload"],
        "framing_note": (
            "Retargeted from JPEPT (Scimago Q2) to Geoenergy Science and Engineering (Scimago Q1, "
            "hybrid subscription / no APC). Framed as petroleum digitalisation / field systems design."
        ),
    },
    {
        "slug": "global-eor",
        "title": (
            "AI-Based Optimization of Gas, Chemical, and Steam Injection for Enhanced Oil Recovery: "
            "Reservoir Simulation Design Study"
        ),
        "host": "Fuel",
        "portal": "https://www.editorialmanager.com/jfue/",
        "guide": "https://www.sciencedirect.com/journal/fuel/publish/guide-for-authors",
        "peer_review": "single anonymized",
        "anonymised_required": False,
        "fallback": "Energy (Elsevier Q1 SUB-0)",
        "prior": "GEOEN47559 OOS rebranding reject → planned JPEPT (Scimago Q2)",
        "ms_stem": "iEOR-Fuel-Optimization-Design-manuscript",
        "source_upload": "global-eor-upload/برای-ثبت",
        "source_ms": "iEOR-Optimization-Design-manuscript.docx",
        "source_md": None,
        "trl_note": (
            "TRL3–4 design study — simulated/design framing only; 12–15% recovery targets are "
            "design targets, not field-measured."
        ),
        "justify": (
            "Fuel is Scimago Q1 Fuel Technology / Energy Eng.; hybrid SUB-0. EOR injection "
            "optimization framed as fuel/energy production methods. Prefer Fuel over returning to "
            "Geoenergy S&E after GEOEN47559 'Out of Scope due to rebranding' reject."
        ),
        "pre_steps": (
            "No dual with EGYR-D-26-05440 EORScreen. VERIFY Global Energy Show concurrent-journal "
            "rules. Do not resubmit Geoenergy or JPEPT for this family. Choose subscription / no Gold OA."
        ),
        "gaps": "No executed closed-loop simulation or history-matched field case; cannot claim TRL5.",
        "keywords": [
            "enhanced oil recovery",
            "injection optimization",
            "reservoir simulation",
            "gas and chemical EOR",
            "steam injection",
            "TRL3",
        ],
        "highlights": [
            "Design of AI-assisted EOR injection optimization loop",
            "Gas, chemical, and steam modes in one design study",
            "Recovery gains stated as design targets only",
            "No field-measured results claimed in this pack",
            "Fuel-science framing after GEOEN OOS rebranding reject",
        ],
        "novelty": (
            "Design study for an AI-assisted multi-mode EOR injection optimization architecture "
            "(gas/chemical/steam) with explicit TRL honesty. Does not claim field-validated recovery "
            "uplift; 12–15% figures are design targets pending simulation/field evidence."
        ),
        "figures_glob": None,
        "journal_change_slugs": ["global-eor-jpept"],
        "supersede": [
            "global-eor-upload",
            "journal-change/global-eor-jpept",
        ],
        "framing_note": (
            "Prior Geoenergy S&E (GEOEN47559) rejected for rebranding OOS; JPEPT is Scimago Q2. "
            "Retargeted to Fuel (Scimago Q1, hybrid subscription / no APC) with fuel/energy-production framing."
        ),
    },
    {
        "slug": "stratguard-reliability",
        "title": (
            "How Reliable Are Conformal Facies Sets? Well-by-Well Coverage and Certified "
            "Reservoir-Fraction Bounds on SEG 2016 and FORCE 2020 Well Logs"
        ),
        "host": "Geoenergy Science and Engineering",
        "portal": "https://www.editorialmanager.com/geoen/",
        "guide": "https://www.sciencedirect.com/journal/geoenergy-science-and-engineering/publish/guide-for-authors",
        "peer_review": "single anonymized",
        "anonymised_required": False,
        "fallback": "Computers & Geosciences family (quartile re-verify before use)",
        "prior": "Petroleum Geoscience (Scimago Q2)",
        "ms_stem": "StratGuard-Facies-Reliability-Geoenergy-manuscript",
        "source_upload": "stratguard-reliability-upload/برای-ثبت",
        "source_ms": "StratGuard-Facies-Reliability-manuscript.docx",
        "source_md": None,
        "trl_note": (
            "TRL4–5 on public SEG 2016 / FORCE 2020 wells; reliability tables/figures measured. "
            "Not a field pilot."
        ),
        "justify": (
            "Geoenergy S&E Scimago Q1; hybrid SUB-0. Facies reliability / subsurface ML fits energy "
            "geoscience audience better than Petroleum Geoscience (Q2)."
        ),
        "pre_steps": (
            "Check textual overlap with CAGEO-D-26-02428 StratGuard before submit — different "
            "framing (reliability vs primary facies paper) but same product family. Choose "
            "subscription / no Gold OA."
        ),
        "gaps": "Per-facies coverage; more basins; field pilot not done.",
        "keywords": [
            "facies interpretation",
            "well logs",
            "conformal prediction",
            "reservoir fraction",
            "local recalibration",
            "uncertainty",
        ],
        "highlights": [
            "Well-by-well conformal facies set reliability on public logs",
            "SEG 2016 and FORCE 2020 hold-out wells evaluated",
            "Certified reservoir-fraction bounds reported",
            "Local recalibration effects quantified honestly",
            "TRL4–5 public-data evidence; no field pilot claimed",
        ],
        "novelty": (
            "Empirical reliability study of conformal facies prediction sets with well-wise "
            "coverage and certified reservoir-fraction bounds on two public log datasets. "
            "Distinct framing from the registered StratGuard CAGEO methods paper."
        ),
        "figures_glob": [
            "fig1.png",
            "fig2.png",
            "fig3.png",
            "fig4.png",
            "fig5.png",
            "fig6.png",
            "fig7.png",
        ],
        "extra_copy": ["results.json", "results_local_cal.json", "figure_specs.json"],
        "journal_change_slugs": [],
        "supersede": ["stratguard-reliability-upload"],
        "framing_note": (
            "Retargeted from Petroleum Geoscience (Scimago Q2) to Geoenergy Science and Engineering "
            "(Scimago Q1, hybrid subscription / no APC)."
        ),
        "affiliation": "Petro Pala Toos, Tehran, Iran · Parsa International Group, Istanbul, Türkiye",
    },
    {
        "slug": "ccus",
        "title": "An Intelligent Energy and Carbon Management Platform for Petrochemical Plants",
        "host": "Journal of Cleaner Production",
        "portal": "https://www.editorialmanager.com/jclepro/",
        "guide": "https://www.sciencedirect.com/journal/journal-of-cleaner-production/publish/guide-for-authors",
        "peer_review": "single anonymized",
        "anonymised_required": False,
        "fallback": "Applied Energy or Fuel (both Q1 SUB-0)",
        "prior": "Carbon Capture Science & Technology (gold OA APC ~USD 2–2.3k)",
        "ms_stem": "iEMS-JCP-CCUS-manuscript",
        "source_upload": "ccus-upload/برای-ثبت",
        "source_ms": "iEMS-CCST-manuscript.docx",
        "source_md": None,
        "trl_note": (
            "TRL 3–4 design paper (same iEMS product family as applied-energy-petro). "
            "Carbon-accounting / cleaner-production angle; not a capture-process pilot."
        ),
        "justify": (
            "JCP is Scimago Q1 Industrial Mfg / Sustainability; hybrid SUB-0. Cleaner production / "
            "carbon management platform framing replaces CCST gold-OA APC venue."
        ),
        "pre_steps": (
            "MUTEX with applied-energy-petro (same iEMS manuscript family already aimed at JCP) — "
            "register ONLY ONE. Check Asia Pacific CCUS 2027 abstract dual-publication rules. "
            "Do not claim field CCUS capture performance. Choose subscription / no Gold OA."
        ),
        "gaps": "Same underlying manuscript family as applied-energy-petro; no measured capture rates.",
        "keywords": [
            "cleaner production",
            "carbon accounting",
            "energy forecasting",
            "virtual sample generation",
            "petrochemical",
            "system design",
        ],
        "highlights": [
            "Cleaner-production framing for petrochemical energy/carbon platform",
            "Virtual sample generation addresses small operational datasets",
            "Design-stage MAPE targets — not plant-measured results",
            "MUTEX with applied-energy-petro — submit only one JCP paper",
            "Subscription track — decline Gold OA / APC",
        ],
        "novelty": (
            "Design of an intelligent energy and carbon management platform for petrochemical units "
            "using virtual sample generation under small-data constraints, framed for cleaner "
            "production. Overlaps applied-energy-petro — only one full paper should be registered."
        ),
        "figures_glob": None,
        "extra_dirs": ["supplementary"],
        "journal_change_slugs": [],
        "supersede": ["ccus-upload"],
        "framing_note": (
            "Retargeted from Carbon Capture Science & Technology (gold OA + APC) to Journal of "
            "Cleaner Production (Scimago Q1, hybrid subscription / no APC). MUTEX with "
            "applied-energy-petro JCP pack."
        ),
    },
]


def new_doc() -> Document:
    doc = Document()
    sec = doc.sections[0]
    sec.top_margin = Cm(2.2)
    sec.bottom_margin = Cm(2.2)
    sec.left_margin = Cm(2.4)
    sec.right_margin = Cm(2.4)
    style = doc.styles["Normal"]
    style.font.name = "Times New Roman"
    style.font.size = Pt(12)
    return doc


def add_p(doc: Document, text: str, *, bold: bool = False, size: int = 12):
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


def write_text(path: Path, text: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text if text.endswith("\n") else text + "\n", encoding="utf-8")


def paras_from_docx(path: Path) -> list[str]:
    try:
        doc = Document(str(path))
        return [p.text.strip() for p in doc.paragraphs if p.text.strip()]
    except Exception:
        return []


def abstract_from_paras(paras: list[str]) -> list[str]:
    out: list[str] = []
    capture = False
    for t in paras:
        low = t.lower()
        if low.startswith("abstract"):
            capture = True
            if len(t.split()) > 3:
                out.append(t)
            continue
        if capture:
            if low.startswith(("keywords", "1.", "1 ", "introduction", "i.")):
                break
            out.append(t)
            if len(out) >= 10:
                break
    return out or paras[1:5]


def clip_highlight(s: str, n: int = 85) -> str:
    s = s.strip()
    if len(s) <= n:
        return s
    return s[: n - 1].rstrip() + "…"


def build_manuscript(cfg: dict, pack: Path, body_paras: list[str]) -> str:
    """Write WITH-AUTHORS manuscript + optional anonymised; return ms filename."""
    affil = cfg.get("affiliation", AFFIL_ENERGY)
    stem = cfg["ms_stem"]
    ms_name = f"{stem}.docx"
    md_name = f"{stem}.md"

    # Drop old title/author/journal preamble noise; rebuild clean front matter
    cleaned: list[str] = []
    skip_prefixes = (
        "mohammad parsa",
        "petro pala",
        "parsa international",
        "corresponding author",
        "orcid",
        "advances in water",
        "manuscript number",
        "note for editors",
        "iran, islamic",
        "hydrological uncertainty",
    )
    started = False
    for t in body_paras:
        low = t.lower().strip()
        if not started:
            if low.startswith("abstract") or low.startswith("1.") or low.startswith("introduction"):
                started = True
            elif cfg["title"].lower() in low or low == cfg["title"].lower():
                continue
            elif any(low.startswith(p) for p in skip_prefixes):
                continue
            elif "journal of hydrologic" in low or "asce" == low:
                continue
            else:
                # keep early scientific content that isn't identity noise
                if len(t) > 40 and "sohrabi" not in low:
                    started = True
                else:
                    continue
        if started:
            # rewrite JHE/ChERD/JPEPT/CCST mentions lightly
            t2 = t
            t2 = t2.replace("Journal of Hydrologic Engineering", cfg["host"])
            t2 = t2.replace("Chemical Engineering Research and Design", cfg["host"])
            t2 = t2.replace(
                "Journal of Petroleum Exploration and Production Technology", cfg["host"]
            )
            t2 = t2.replace("Carbon Capture Science & Technology", cfg["host"])
            t2 = t2.replace("Carbon Capture Science and Technology", cfg["host"])
            t2 = t2.replace("Petroleum Geoscience", cfg["host"])
            cleaned.append(t2)

    lines_md = [
        f"# {cfg['title']}",
        "",
        cfg["title"],
        "",
        f"{AUTHOR}",
        affil,
        f"Corresponding author: {EMAIL}",
        "",
        f"Editor note: {cfg['framing_note']}",
        "",
        f"Target journal: {cfg['host']} (Scimago Q1 relevant category; hybrid subscription / no APC).",
        f"OA selection: {OA_STEP}",
        "",
    ]
    if cleaned:
        lines_md.extend(cleaned)
    else:
        lines_md.append(cfg["trl_note"])

    write_text(pack / md_name, "\n".join(lines_md))

    doc = new_doc()
    add_p(doc, cfg["title"], bold=True, size=14)
    add_p(doc, AUTHOR)
    add_p(doc, affil)
    add_p(doc, f"Corresponding author: {EMAIL}")
    add_p(doc, "")
    add_p(doc, f"Editor note: {cfg['framing_note']}")
    add_p(doc, f"Target journal: {cfg['host']} — choose subscription / no Gold OA at acceptance.")
    add_p(doc, "")
    for t in cleaned:
        add_p(doc, t)
    doc.save(pack / ms_name)

    # Anonymised companion (always ship for portals that offer dual-anonymous option)
    anon_name = f"{stem}-ANONYMISED.docx"
    anon_md = f"{stem}-ANONYMISED.md"
    anon_lines = [
        f"# {cfg['title']} (anonymised)",
        "",
        cfg["title"],
        "",
        "[Author details removed for anonymised review file]",
        "",
        f"Target journal: {cfg['host']}",
        "",
    ]
    for t in cleaned:
        low = t.lower()
        if "sohrabi" in low or "petro pala" in low or EMAIL.lower() in low:
            continue
        anon_lines.append(t)
    write_text(pack / anon_md, "\n".join(anon_lines))
    adoc = new_doc()
    add_p(adoc, cfg["title"], bold=True, size=14)
    add_p(adoc, "[Author details removed for anonymised review file]")
    add_p(adoc, "")
    for t in anon_lines[6:]:
        add_p(adoc, t)
    adoc.save(pack / anon_name)

    return ms_name


def write_journal_md(cfg: dict, pack: Path):
    em_extra = ""
    if cfg.get("portal_em"):
        em_extra = f"\n**Editorial Manager (ASCE):** {cfg['portal_em']}\n"
    text = f"""# Journal choice — {cfg['slug']}

**Prior / replaced plan:** {cfg['prior']}

**Chosen:** {cfg['host']}

**Portal / submission URL:** {cfg['portal']}
{em_extra}**Guide for authors:** {cfg['guide']}

**Peer review:** {cfg['peer_review']}

**APC / OA track:** SUB-0 hybrid — publish under **subscription / no OA** at no APC.
**Selection step:** {OA_STEP}

**Fallback:** {cfg['fallback']}

**Author:** {AUTHOR}
**Affiliation:** {cfg.get('affiliation', AFFIL_ENERGY)}
**Email:** {EMAIL}

## Why this journal (Q1 + fee-free)
{cfg['justify']}

## Framing note
{cfg['framing_note']}

## Dual-submission / conflict
{cfg['pre_steps']}

## Sanctions note
{SANCTIONS}

## TRL (honest)
{cfg['trl_note']}

## Remaining gaps
{cfg['gaps']}

## Status
`pack_ready` — agent does **not** Submit / Withdraw / Delete in any portal.

**Pre-steps for user:**
- {cfg['pre_steps']}
- Confirm portal URL on journal homepage before upload.
- Upload title page, cover letter, highlights, declarations, manuscript (+ anonymised if portal asks).

Updated: {NOW}
"""
    write_text(pack / "JOURNAL.md", text)


def write_title_page(cfg: dict, pack: Path, word_count: int):
    affil = cfg.get("affiliation", AFFIL_ENERGY)
    lines = [
        f"Target journal: {cfg['host']}",
        f"Peer review: {cfg['peer_review']}",
        "",
        cfg["title"],
        "",
        "Authors",
        AUTHOR,
        affil,
        "ORCID: not available in author records (do not invent).",
        "",
        "Corresponding author",
        AUTHOR,
        affil,
        f"E-mail: {EMAIL}",
        "",
        "Keywords",
        "; ".join(cfg["keywords"]),
        "",
        f"Approximate manuscript word count (body): {word_count}.",
        "",
        "Funding",
        "This research did not receive any specific grant from funding agencies in the public, commercial, or not-for-profit sectors.",
        "",
        "Declarations",
        f"CRediT: Conceptualization, Methodology, Writing — original draft, Writing — review & editing: {AUTHOR} (sole author).",
        "Competing interests: None declared beyond the stated institutional affiliation.",
        "Generative AI: used only for editorial packaging of this registration pack; scientific claims limited to documented evidence.",
        "Ethics: No human-subject or identifiable patient data.",
        "",
        f"Manuscript file: {cfg['ms_stem']}.docx",
        f"OA step: {OA_STEP}",
        f"Pack updated: {NOW}",
    ]
    short_doc(pack / "TITLE-PAGE-author-details.docx", "Title page with author details", lines)
    write_text(pack / "TITLE-PAGE-author-details.md", "# Title page with author details\n\n" + "\n".join(lines))
    write_text(pack / "TITLE-PAGE-author-details.txt", "\n".join(lines))


def finish_support(cfg: dict, pack: Path, ms_name: str, abs_lines: list[str], word_count: int):
    affil = cfg.get("affiliation", AFFIL_ENERGY)
    short_doc(
        pack / "abstract.docx",
        "Abstract",
        [cfg["title"], AUTHOR, affil, EMAIL, ""] + abs_lines,
    )
    short_doc(
        pack / "keywords.docx",
        "Keywords",
        ["; ".join(cfg["keywords"])],
    )
    short_doc(
        pack / "cover-letter.docx",
        f"Cover letter — {cfg['host']}",
        [
            f"Dear Editors of {cfg['host']},",
            "",
            f"Please consider the manuscript entitled: {cfg['title']}.",
            "",
            f"Corresponding author: {AUTHOR} <{EMAIL}>.",
            f"Affiliation: {affil}.",
            "",
            "Journal choice:",
            cfg["justify"],
            "",
            cfg["framing_note"],
            "",
            cfg["trl_note"],
            "",
            "Article Publishing Charge: we intend to publish under the subscription model "
            "(no Gold Open Access). Please route the manuscript as a non-OA / subscription article.",
            "",
            f"Conflicts / dual-submission notes: {cfg['pre_steps']}",
            "",
            SANCTIONS,
            "",
            "AI-use declaration: drafting/assembly assisted by an AI coding agent; all reported "
            "numbers are from cited product evidence or explicitly labelled design targets.",
            "",
            "Sincerely,",
            AUTHOR,
        ],
    )
    short_doc(
        pack / "declaration.docx",
        "Declarations",
        [
            "Funding: None.",
            "Conflicts of interest: The author is founder/CEO of Petro Pala Toos / Parsa "
            "International Group; no competing product claim exceeds the evidence in this pack.",
            "Data availability: As stated in the manuscript / pack META.",
            "AI use: Manuscript assembly assisted by an AI coding agent; scientific claims limited "
            "to documented evidence.",
            f"Authorship / CRediT: Conceptualization, methodology, writing — {AUTHOR} ({EMAIL}).",
            "Ethics: No human participants / no identifiable clinical data in this pack.",
            f"Publishing model: subscription / non-OA requested ({OA_STEP})",
        ],
    )
    hi = ["Highlights (≤85 characters each):"] + [
        f"• {clip_highlight(h)}" for h in cfg["highlights"]
    ]
    short_doc(pack / "highlights.docx", "Highlights", hi)
    write_text(pack / "highlights.txt", "\n".join(hi))

    if cfg.get("novelty"):
        short_doc(pack / "novelty-statement.docx", "Novelty statement", [cfg["novelty"]])
        write_text(pack / "NOVELTY-STATEMENT.txt", cfg["novelty"])

    write_text(
        pack / "TRL.md",
        f"# TRL — {cfg['slug']}\n\n{cfg['trl_note']}\n\nGaps: {cfg['gaps']}\n\nUpdated: {NOW}\n",
    )
    write_text(
        pack / "CHECKLIST.md",
        "\n".join(
            [
                f"# Checklist — {cfg['slug']} → {cfg['host']}",
                "",
                "- [ ] Confirm portal URL on journal homepage",
                "- [ ] Upload manuscript (+ anonymised if asked)",
                "- [ ] Title page, cover letter, highlights, abstract, keywords, declarations",
                "- [ ] Select subscription / NO Gold OA (SUB-0)",
                f"- [ ] Pre-steps: {cfg['pre_steps']}",
                "- [ ] Agent does not Submit",
                f"- Updated: {NOW}",
                "",
            ]
        ),
    )
    write_title_page(cfg, pack, word_count)
    write_journal_md(cfg, pack)

    meta = {
        "id": cfg["slug"],
        "title": cfg["title"],
        "host": cfg["host"],
        "portal": cfg["portal"],
        "portal_em": cfg.get("portal_em"),
        "guide": cfg["guide"],
        "ms": ms_name,
        "status": "pack_ready",
        "affiliation": affil,
        "author": AUTHOR,
        "email": EMAIL,
        "trl_note": cfg["trl_note"],
        "justify": cfg["justify"],
        "pre_steps": cfg["pre_steps"],
        "gaps": cfg["gaps"],
        "fallback": cfg["fallback"],
        "oa_track": "subscription_SUB-0_no_APC",
        "oa_selection_step": OA_STEP,
        "sanctions_note": SANCTIONS,
        "prior": cfg["prior"],
        "built_for": BUILT_FOR,
        "pack_path": f"retargeted-q1/{cfg['slug']}/برای-ثبت",
        "updated": NOW,
        "executed_by": "AI agent",
        "do_not_submit_portal": True,
    }
    write_text(pack / "META.json", json.dumps(meta, ensure_ascii=False, indent=2))

    write_text(
        pack / "00-بردار-برای-ثبت.txt",
        "\n".join(
            [
                f"برداشت برای ثبت — {cfg['slug']} → {cfg['host']}",
                f"فایل اصلی: {ms_name}",
                f"پورتال: {cfg['portal']}",
                f"نویسنده: {AUTHOR} · {EMAIL}",
                f"وابستگی: {affil}",
                "مسیر APC: اشتراک / بدون Gold OA (SUB-0 — بدون APC)",
                cfg["trl_note"],
                f"پیش‌نیاز: {cfg['pre_steps']}",
                f"شکاف: {cfg['gaps']}",
                "ایجنت پورتال ثبت نمی‌کند.",
                f"پوشه معتبر: retargeted-q1/{cfg['slug']}/برای-ثبت",
                f"به‌روز: {NOW}",
            ]
        ),
    )
    write_text(
        pack / "SUBMISSION-FORM-NOTES.md",
        "\n".join(
            [
                f"# Submission form notes — {cfg['slug']}",
                "",
                f"- Journal: {cfg['host']}",
                f"- Portal: {cfg['portal']}",
                "- Article type: Full Length Article / Research Paper (confirm on form)",
                "- Open access: **No** / subscription",
                f"- Peer review: {cfg['peer_review']}",
                f"- Corresponding author email: {EMAIL}",
                f"- Affiliation: {affil}",
                f"- TRL honesty: {cfg['trl_note']}",
                f"- Dual notes: {cfg['pre_steps']}",
                "",
            ]
        ),
    )


def mark_superseded(cfg: dict):
    new_rel = f"retargeted-q1/{cfg['slug']}/برای-ثبت"
    body = (
        f"SUPERSEDED — do not upload this pack.\n"
        f"Replaced {NOW} by Q1 fee-free retarget.\n"
        f"Use instead: {new_rel}\n"
        f"Also mirrored at store: artifacts/retargeted-q1-dec13/{cfg['slug']}/\n"
        f"New journal: {cfg['host']}\n"
        f"Portal: {cfg['portal']}\n"
        f"Reason: planned venue was Scimago Q2 and/or APC-bearing; user requires Scimago-Q1 SUB-0.\n"
    )
    for rel in cfg["supersede"]:
        base = ROOT / rel
        # mark folder root and برای-ثبت if present
        for target in [base, base / "برای-ثبت"]:
            if target.exists():
                write_text(target / "SUPERSEDED.txt", body)


def sync_store(cfg: dict, pack: Path):
    dst = STORE_ART / cfg["slug"]
    STORE_ART.mkdir(parents=True, exist_ok=True)
    dst.mkdir(parents=True, exist_ok=True)
    # Fuse-backed store: avoid shutil.copytree (chmod/attrs → EPERM); copy file-by-file.
    for src in pack.rglob("*"):
        rel = src.relative_to(pack)
        target = dst / rel
        if src.is_dir():
            target.mkdir(parents=True, exist_ok=True)
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, target)


def mirror_journal_change(cfg: dict, pack: Path):
    for jc in cfg.get("journal_change_slugs") or []:
        base = ROOT / "journal-change" / jc
        for target in [base, base / "برای-ثبت"]:
            if target.exists():
                write_text(
                    target / "SUPERSEDED.txt",
                    (
                        f"SUPERSEDED — do not upload this journal-change pack.\n"
                        f"Use: retargeted-q1/{cfg['slug']}/برای-ثبت\n"
                        f"Store: artifacts/retargeted-q1-dec13/{cfg['slug']}/\n"
                        f"New journal: {cfg['host']} · {cfg['portal']}\n"
                        f"Updated: {NOW}\n"
                    ),
                )


def build_one(cfg: dict):
    pack = ROOT / "retargeted-q1" / cfg["slug"] / "برای-ثبت"
    if pack.exists():
        shutil.rmtree(pack)
    pack.mkdir(parents=True)

    src_dir = ROOT / cfg["source_upload"]
    src_ms = src_dir / cfg["source_ms"]
    body: list[str] = []
    if cfg.get("source_md") and (src_dir / cfg["source_md"]).exists():
        md = (src_dir / cfg["source_md"]).read_text(encoding="utf-8")
        body = [ln.strip() for ln in md.splitlines() if ln.strip() and not ln.startswith("# ")]
    else:
        body = paras_from_docx(src_ms)

    # copy figures / extras
    for name in cfg.get("figures_glob") or []:
        sp = src_dir / name
        if sp.exists():
            shutil.copy2(sp, pack / name)
    for name in cfg.get("extra_copy") or []:
        sp = src_dir / name
        if sp.exists():
            shutil.copy2(sp, pack / name)
    for dname in cfg.get("extra_dirs") or []:
        sp = src_dir / dname
        if sp.exists():
            shutil.copytree(sp, pack / dname)

    # also copy jc streamflow figures from journal-change if missing
    if cfg["slug"] == "adwr-streamflow":
        jc = ROOT / "journal-change/adwr-streamflow-jhe/برای-ثبت"
        for name in cfg.get("figures_glob") or []:
            if not (pack / name).exists() and (jc / name).exists():
                shutil.copy2(jc / name, pack / name)

    ms_name = build_manuscript(cfg, pack, body)
    abs_lines = abstract_from_paras(body)
    word_count = sum(len(t.split()) for t in body)
    finish_support(cfg, pack, ms_name, abs_lines, word_count)
    mark_superseded(cfg)
    mirror_journal_change(cfg, pack)
    sync_store(cfg, pack)
    return {
        "slug": cfg["slug"],
        "host": cfg["host"],
        "portal": cfg["portal"],
        "pack": str(pack),
        "files": sorted(p.name for p in pack.iterdir()),
    }


def main():
    STORE_ART.mkdir(parents=True, exist_ok=True)
    results = [build_one(cfg) for cfg in PACKS]
    index = {
        "updated": NOW,
        "built_for": BUILT_FOR,
        "rule": "Scimago Q1 + SUB-0 / no APC",
        "packs": {
            r["slug"]: {"host": r["host"], "portal": r["portal"], "n_files": len(r["files"])}
            for r in results
        },
        "mutex": [
            "adwr-jhe XOR adwr-streamflow (same conformal USGS study)",
            "ccus XOR applied-energy-petro (same iEMS family at JCP)",
            "adwr-* must not dual HydroGate HYDROL90703",
            "global-eor must not dual EGYR-D-26-05440 EORScreen",
            "spe-routing / stratguard-reliability both at Geoenergy — different topics OK",
        ],
    }
    write_text(ROOT / "retargeted-q1/INDEX.json", json.dumps(index, ensure_ascii=False, indent=2))
    write_text(STORE_ART / "INDEX.json", json.dumps(index, ensure_ascii=False, indent=2))
    print(json.dumps(results, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
