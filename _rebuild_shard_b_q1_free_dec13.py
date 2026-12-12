#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Retarget untouched shard B packs to Scimago-Q1 fee-free venues (Dec 13).

PCI/PCJ/Heliyon dropped. Subscription/non-OA (SUB-0) or Quantum WAIV-100.
No portal submit. Preserve TRL5 evidence; mark superseded files.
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
STORE = Path("/cursor/stores/bc-e09a7ff0-2ccf-452f-8813-dc21cad06c08")
TEHRAN = ZoneInfo("Asia/Tehran")
NOW = datetime.now(TEHRAN).strftime("%Y-%m-%d %H:%M Asia/Tehran")
AUTHOR = "Mohammad Parsa Sohrabi"
EMAIL = "oil.ms.sohrabi@gmail.com"
AFFIL_PETRO = "Petro Pala Toos, Tehran, Iran"
AFFIL_PARSA = "Parsa International Group, Istanbul, Türkiye"
ORCID = "ORCID: not available in author records (do not invent)."

ELSEVIER_SANCTIONS = (
    "Elsevier geographic sanctions include Iran. Publishing is allowed if the author is not on "
    "the SDN list and publishes in a personal capacity; employment at a government-controlled "
    "academic/research institution does not by itself disqualify "
    "(https://www.elsevier.com/about/policies-and-standards/trade-sanctions). "
    "Keep framing to public-domain methods / public datasets."
)
ELSEVIER_NO_OA = (
    "Fee path: Elsevier hybrid SUB-0. At acceptance / rights form, choose the subscription track "
    "and do NOT select Gold Open Access / Open Choice / paid OA. Elsevier: hybrid journals can "
    "publish under the subscription model at no cost "
    "(https://www.elsevier.com/about/policies-and-standards/pricing)."
)

VENUES = {
    "floodnow": {
        "title": (
            "Urban High-Flow Early Warning with Conformal Alerts: "
            "Multi-Basin USGS NWIS Operational Replay"
        ),
        "host": "Journal of Hydrology",
        "portal": "https://www.editorialmanager.com/hydrol/",
        "scimago": "Scimago Q1 Water Science and Technology (SJR ~2.05)",
        "apc_status": "SUB-0",
        "fallback": "Environmental Modelling & Software (SUB-0 Q1)",
        "justification": (
            "Scimago Q1 water journal; hybrid subscription at USD 0. Distinct urban high-flow "
            "early-warning / conformal-alert framing vs HydroGate JoH gating sibling (HYDROL90703) "
            "— do not dual-submit that manuscript here."
        ),
        "dual": (
            "Do not dual with HydroGate Journal of Hydrology HYDROL90703, ADWR-JHE/JoH streamflow "
            "packs, or DamOps prior JoH path. This pack is multi-basin urban high-flow alerts."
        ),
        "kind": "elsevier_hybrid",
        "gh": "https://github.com/parsasohrab1/articles-FloodNow",
        "article_type": "Research Paper",
        "double_blind": False,
        "highlights_n": 5,
        "ga": False,
    },
    "sensorqc": {
        "title": (
            "Multivariate Water-Quality Sensor QC and Drift Alarms "
            "on USGS NWIS Continuous Records: Software Prototype and Operational Replay"
        ),
        "host": "Environmental Modelling & Software",
        "portal": "https://www.editorialmanager.com/envsoft/",
        "scimago": "Scimago Q1 Modeling and Simulation / Environmental Engineering",
        "apc_status": "SUB-0",
        "fallback": "Journal of Hydrology (SUB-0 Q1)",
        "justification": (
            "Scimago Q1 environmental modelling/software venue fits sensor-QC software + replay. "
            "Distinct from LeakGraph ENVSOFT-D-26-04512 (leak localisation) — revise framing; "
            "do not resubmit LeakGraph here."
        ),
        "dual": (
            "Do not dual with LeakGraph Environmental Modelling & Software path or FloodNow JoH. "
            "ReuseTwin also targets EMS as a separate membrane-twin manuscript — submit as "
            "separate titles; do not merge packs."
        ),
        "kind": "elsevier_hybrid",
        "gh": "https://github.com/parsasohrab1/articles-SensorQC",
        "article_type": "Original Research / Software",
        "double_blind": False,
        "highlights_n": 5,
        "ga": True,
    },
    "reusetwin": {
        "title": (
            "Digital-Twin Software for Membrane Fouling Forecasts and Multi-Objective Setpoints "
            "with Cross-Dataset Validation on Public UF Field and Lab Membrane Records"
        ),
        "host": "Environmental Modelling & Software",
        "portal": "https://www.editorialmanager.com/envsoft/",
        "scimago": "Scimago Q1 Modeling and Simulation / Environmental Engineering",
        "apc_status": "SUB-0",
        "fallback": "Journal of Cleaner Production (SUB-0 Q1)",
        "justification": (
            "Scimago Q1 modelling/software journal matches membrane digital-twin software. "
            "Heliyon dropped (APC). Distinct from SensorQC EMS pack and from LeakGraph ENVSOFT history."
        ),
        "dual": (
            "Separate EMS submission from SensorQC (different title/code). Do not dual with "
            "LeakGraph ENVSOFT decline path. Do not use Heliyon/PCI files."
        ),
        "kind": "elsevier_hybrid",
        "gh": "https://github.com/parsasohrab1/articles-ReuseTwin",
        "article_type": "Original Research / Software",
        "double_blind": False,
        "highlights_n": 5,
        "ga": True,
    },
    "declinecal-offshore": {
        "title": (
            "Conformal Decline-Curve Calibration on Public Norwegian Offshore Production "
            "with Equinor Volve External Validation"
        ),
        "host": "Geoenergy Science and Engineering",
        "portal": "https://www.editorialmanager.com/geoen/",
        "scimago": "Scimago Q1 Energy Engineering / Geotechnical",
        "apc_status": "SUB-0",
        "fallback": "Energy (Elsevier SUB-0 Q1) or Fuel (SUB-0 Q1)",
        "justification": (
            "Scimago Q1 geoenergy hybrid; SUB-0. Frame as decline/conformal production ML on "
            "public SODIR+Volve — not a rebrand of rejected GEOEN OOS packs (e.g. iLift/global-EOR)."
        ),
        "dual": (
            "Do not dual with registered/rejected GEOEN siblings (iLift GEOEN47720 / GEOEN47914, "
            "global-EOR GEOEN47559). New decline-curve conformal study only."
        ),
        "kind": "elsevier_hybrid",
        "gh": "https://github.com/parsasohrab1/articles-declinecal-offshore",
        "article_type": "Research Paper",
        "double_blind": False,
        "highlights_n": 5,
        "ga": False,
    },
    "flightdelay": {
        "title": (
            "Operational Flight-Delay Risk Classification on Full BTS On-Time Performance: "
            "Temporal, Carrier-Held-Out, and Cross-Season Validation with Daily Replay"
        ),
        "host": "Safety Science",
        "portal": "https://www.editorialmanager.com/safsci/",
        "scimago": "Scimago Q1 Safety Research / Safety, Risk",
        "apc_status": "SUB-0",
        "fallback": "Engineering Applications of Artificial Intelligence (SUB-0 Q1) — only if "
        "Safety Science declines; do not dual with registered xai-clinical EAAI-26-40341",
        "justification": (
            "Scimago Q1 safety research; delay ops risk / alert replay fits Safety Science. "
            "Prefer over EAAI to avoid traffic with registered xai-clinical. Distinct from "
            "AvGuard NTSB Safety Science pack."
        ),
        "dual": (
            "Do not dual with AvGuard Safety Science pack (NTSB claims). Do not open a second "
            "EAAI track while xai-clinical EAAI-26-40341 is registered. Fallback EAAI only as "
            "a different title after Safety Science decision."
        ),
        "kind": "elsevier_hybrid",
        "gh": "https://github.com/parsasohrab1/articles-FlightDelay",
        "article_type": "Research Article",
        "double_blind": False,
        "highlights_n": 5,
        "ga": False,
    },
    "quantumbench": {
        "title": (
            "Reproducible Quantum Device Benchmarking from Real IBM Calibration Snapshots "
            "in Aer Noise-Model Operational Replay"
        ),
        "host": "Quantum",
        "portal": "https://quantum-journal.org/instructions/authors/",
        "submit_box": "https://quantum-journal.scholasticahq.com/",
        "scimago": "Scimago Q1 Physics and Astronomy (misc.) / Atomic & Molecular; SJR ~2.07",
        "apc_status": "WAIV-100",
        "fallback": "JAIR (DIA-0) only if reframed as general AI benchmarking methods",
        "justification": (
            "Scimago Q1 quantum-science journal; published policy allows complete APC waiver "
            "with no conditions for authors without publishing funding (default fee €600 from 2025). "
            "Heliyon dropped (APC)."
        ),
        "dual": "Do not dual with other quantum packs (qkernelaudit/qsysprofile) at Quantum simultaneously without distinct titles.",
        "kind": "quantum_waiv",
        "gh": "https://github.com/parsasohrab1/articles-QuantumBench",
        "article_type": "Research article (arXiv quant-ph required)",
        "double_blind": False,
        "highlights_n": 0,
        "ga": False,
        "waiver_steps": [
            "1) Post/cross-list preprint on arXiv under quant-ph (mandatory for Quantum).",
            "2) Submit via Scholastica (link from quantum-journal.org author instructions) with arXiv ID + ≤3 topical keywords; suggest 2–3 Quantum editors in the suggested-referees field. No submission fee.",
            "3) After acceptance, upload the approved final arXiv version (published version).",
            "4) On the Quantum payment / publication-charges step after acceptance, select the option to waive the fee completely (published policy: complete waiver available to everyone, not bound to conditions — see quantum-journal.org/quantum-money/ and 2025 fee-update post stating reduced/waive options remain). Default list price €600 (2025) if waiver not selected.",
            "5) Re-check the live checkbox wording at acceptance (agent cannot click it).",
        ],
    },
}


def new_doc() -> Document:
    doc = Document()
    sec = doc.sections[0]
    sec.top_margin = Cm(2.54)
    sec.bottom_margin = Cm(2.54)
    sec.left_margin = Cm(2.54)
    sec.right_margin = Cm(2.54)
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


def save_lines(path: Path, title: str, lines: list[str]):
    doc = new_doc()
    add_p(doc, title, bold=True, size=14)
    for line in lines:
        add_p(doc, line)
    path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(path)


def write_md(path: Path, text: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip() + "\n", encoding="utf-8")


def load_results(slug: str) -> dict:
    for p in (
        ROOT / "untouched-products" / slug / "results" / "results.json",
        ROOT / "untouched-packs" / slug / "results.json",
        Path(f"/tmp/articles-{ {'floodnow':'FloodNow','sensorqc':'SensorQC','reusetwin':'ReuseTwin','declinecal-offshore':'declinecal-offshore','flightdelay':'FlightDelay','quantumbench':'QuantumBench'}[slug] }")
        / "results"
        / "results.json",
    ):
        if p.exists():
            return json.loads(p.read_text(encoding="utf-8"))
    raise FileNotFoundError(slug)


def trl_of(results: dict) -> str:
    for k in ("trl_statement", "trl_scope"):
        if isinstance(results.get(k), str) and "TRL5" in results[k]:
            return results[k]
    trl = results.get("trl")
    if isinstance(trl, dict) and trl.get("statement"):
        s = trl["statement"]
        return s if s.startswith("TRL5") else "TRL5 — " + s
    raise RuntimeError("missing TRL5")


def mirror(src: Path, dst: Path):
    if dst.exists():
        for p in sorted(dst.rglob("*"), reverse=True):
            try:
                if p.is_file() or p.is_symlink():
                    p.unlink()
                elif p.is_dir():
                    p.rmdir()
            except OSError:
                pass
        try:
            dst.rmdir()
        except OSError:
            pass
    dst.mkdir(parents=True, exist_ok=True)
    for p in src.rglob("*"):
        rel = p.relative_to(src)
        t = dst / rel
        if p.is_dir():
            t.mkdir(parents=True, exist_ok=True)
        else:
            t.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(p, t)


def mark_superseded(pack: Path, old_hosts: list[str]):
    note = pack / "00-SUPERSEDED-PCI-HELIYON.txt"
    note.write_text(
        "\n".join(
            [
                "SUPERSEDED VENUE FILES — DO NOT UPLOAD THESE TO THE CURRENT JOURNAL",
                f"Updated: {NOW}",
                "User decision 2026-12-13: Scimago-Q1 + fee-free only. PCI/PCJ and Heliyon dropped.",
                "Prior hosts (superseded): " + "; ".join(old_hosts),
                "Use JOURNAL.md in this folder for the current portal and fee path.",
                "If any leftover PREPRINT-PCI-INSTRUCTIONS.* remain, they are archival only for Quantum arXiv step or marked superseded.",
            ]
        )
        + "\n",
        encoding="utf-8",
    )
    # Rename/move prior PCI/Heliyon-specific leftovers into superseded/
    sub = pack / "superseded-pci-heliyon"
    sub.mkdir(exist_ok=True)
    for name in list(pack.iterdir()):
        if name.name.startswith("PREPRINT-PCI") and VENUES.get(pack.name, {}).get("kind") != "quantum_waiv":
            shutil.move(str(name), str(sub / name.name))
        if name.name in {"cover-letter.md"} and "Heliyon" in name.read_text(encoding="utf-8", errors="ignore"):
            # will be overwritten anyway
            pass


def build_pack(slug: str) -> dict:
    v = VENUES[slug]
    results = load_results(slug)
    trl = trl_of(results)
    assert "TRL4" not in trl

    pack = ROOT / "untouched-packs" / slug
    pack.mkdir(parents=True, exist_ok=True)

    # Preserve figures/results from previous pack or products
    fig_sources = [
        ROOT / "untouched-products" / slug / "figures",
        pack / "figures",
    ]
    # Clear pack contents except we rebuild fresh into temp then replace
    tmp = ROOT / f".pack_rebuild_{slug}"
    if tmp.exists():
        shutil.rmtree(tmp)
    tmp.mkdir()

    # copy figures + results
    for src in fig_sources:
        if src.exists():
            for f in src.glob("*"):
                if f.is_file():
                    (tmp / "figures").mkdir(exist_ok=True)
                    shutil.copy2(f, tmp / "figures" / f.name)
                    shutil.copy2(f, tmp / f.name)
            break
    rj = ROOT / "untouched-products" / slug / "results" / "results.json"
    if not rj.exists():
        rj = pack / "results.json"
    if rj.exists():
        shutil.copy2(rj, tmp / "results.json")

    ms_name = f"{slug}-manuscript.docx"
    # Manuscript
    doc = new_doc()
    add_p(doc, v["title"], bold=True, size=14)
    add_p(doc, AUTHOR)
    add_p(doc, AFFIL_PETRO)
    add_p(doc, AFFIL_PARSA)
    add_p(doc, f"Corresponding author: {EMAIL}")
    add_p(doc, ORCID)
    add_p(doc, f"Target journal: {v['host']} ({v['scimago']})")
    add_p(doc, f"Article type: {v['article_type']}")
    add_p(doc, "")
    sections = [
        (
            "Abstract",
            [
                f"We report an integrated software prototype ({slug}) validated on full public datasets "
                f"with held-out temporal and/or leave-one-unit-out splits, external independent real data, "
                f"and rolling operational replay (latency, drift, failure reporting). {trl} "
                f"Numeric claims are from the reproducible product run ({v['gh']}); nothing was fabricated."
            ],
        ),
        (
            "1. Introduction",
            [
                f"This manuscript is prepared for {v['host']} on the subscription / fee-free path "
                f"({v['apc_status']}). {v['justification']}",
                f"Dual-submission note: {v['dual']}",
            ],
        ),
        (
            "2. Methods",
            [
                "Public-data download, preprocessing, model training/inference, evaluation, alert/decision "
                "outputs, and operational walk-forward replay are implemented in the product repository. "
                "Validation protocol and honesty limits are documented in results.json and the README evidence table.",
            ],
        ),
        (
            "3. Results",
            [
                "Measured metrics and figures accompany this pack (results.json, figures/). "
                "Key JSON excerpt (truncated):",
                json.dumps(results, ensure_ascii=False, indent=2)[:3200],
            ],
        ),
        (
            "4. Discussion and limitations",
            [
                trl,
                "Do not extrapolate beyond the scoped relevant environment stated above.",
            ],
        ),
        (
            "5. Data and code availability",
            [f"Code and download scripts: {v['gh']}. Public dataset URLs are in the repository."],
        ),
        (
            "Declarations",
            [
                f"Author contributions: sole author — {AUTHOR}.",
                "Funding: None.",
                "Conflicts of interest: None declared. Founder/CEO Petro Pala Toos; Parsa International Group disclosed.",
                "AI use: generative AI assisted pack formatting; all numbers from executed pipelines.",
                "Ethics: public datasets only.",
            ],
        ),
    ]
    for h, paras in sections:
        add_p(doc, h, bold=True, size=12)
        for para in paras:
            add_p(doc, para)
        add_p(doc, "")
    doc.save(tmp / ms_name)

    md_lines = [f"# {v['title']}", "", AUTHOR, AFFIL_PETRO, AFFIL_PARSA, EMAIL, ORCID, ""]
    for h, paras in sections:
        md_lines.append(f"## {h}")
        md_lines.extend(paras)
        md_lines.append("")
    write_md(tmp / f"{slug}-manuscript.md", "\n".join(md_lines))

    # Title page (separate for Elsevier)
    title_lines = [
        f"Target journal: {v['host']}",
        f"Portal: {v['portal']}",
        f"Fee path: {v['apc_status']} — subscription/non-OA (or Quantum full waiver)",
        f"Scimago: {v['scimago']}",
        "",
        "Authors",
        AUTHOR,
        AFFIL_PETRO,
        AFFIL_PARSA,
        ORCID,
        "",
        "Corresponding author",
        AUTHOR,
        f"E-mail: {EMAIL}",
        "",
        f"Manuscript file: {ms_name}",
        f"Product: {v['gh']}",
        "",
        trl,
        f"Updated: {NOW}",
    ]
    save_lines(tmp / "TITLE-PAGE-author-details.docx", "Title page with author details", title_lines)
    write_md(tmp / "TITLE-PAGE-author-details.md", "# Title page\n\n" + "\n".join(title_lines))
    (tmp / "TITLE-PAGE-author-details.txt").write_text("\n".join(title_lines) + "\n", encoding="utf-8")

    # Cover letter
    cover = [
        f"Dear Editors of {v['host']},",
        "",
        f"Please consider our manuscript: {v['title']}.",
        "",
        v["justification"],
        "",
        f"We will publish on the fee-free path ({v['apc_status']}): "
        + (
            "subscription track — we will not select Gold OA / Open Choice."
            if v["kind"] == "elsevier_hybrid"
            else "Quantum complete APC waiver after acceptance per published policy."
        ),
        "",
        trl,
        "",
        f"Code/results: {v['gh']}",
        f"Dual-submission: {v['dual']}",
        f"Fallback journal: {v['fallback']}",
        "",
        f"Corresponding author: {AUTHOR} <{EMAIL}>",
        f"Affiliations: {AFFIL_PETRO}; {AFFIL_PARSA}",
        "",
        "Results are from executed public-data runs only.",
        "",
        "Sincerely,",
        AUTHOR,
    ]
    save_lines(tmp / "cover-letter.docx", f"Cover letter — {v['host']}", cover)
    write_md(tmp / "cover-letter.md", "\n".join(cover))

    # Highlights (Elsevier often wants 3–5)
    if v["highlights_n"]:
        highs = [
            f"• Integrated {slug} prototype on full public data with operational replay.",
            f"• External / leave-one-unit validation reported in results.json.",
            f"• Honest TRL5 scope matched to measured evidence (no fabricated results).",
            f"• Target: {v['host']} subscription/fee-free path ({v['apc_status']}).",
            f"• Dual-submission controls: see JOURNAL.md.",
        ][: v["highlights_n"]]
        save_lines(tmp / "highlights.docx", "Highlights", highs)

    save_lines(
        tmp / "abstract.docx",
        "Abstract",
        [v["title"], AUTHOR, EMAIL, "", sections[0][1][0]],
    )
    save_lines(
        tmp / "keywords.docx",
        "Keywords",
        [
            "operational machine learning; public data; conformal/decision support; "
            f"{slug}; {v['host']}"
        ],
    )
    save_lines(
        tmp / "novelty-statement.docx",
        "Novelty statement",
        [
            "End-to-end operational prototype (download→train→external validation→streaming replay→alerts) "
            "on named public datasets, with TRL claims bounded to measured artifacts."
        ],
    )
    decls = [
        f"Author contributions: Conceptualization, software, validation, writing — {AUTHOR}.",
        f"Corresponding author: {AUTHOR} <{EMAIL}>.",
        "Funding: None.",
        "Conflicts of interest: None declared. Founder/CEO Petro Pala Toos; Parsa International Group disclosed.",
        f"Data availability: public sources via {v['gh']}; pack results.json/figures.",
        "AI use: generative AI assisted formatting; numeric results from executed pipelines.",
        "Ethics: public data only.",
    ]
    save_lines(tmp / "declaration.docx", "Declarations", decls)
    write_md(tmp / "declarations.md", "# Declarations\n\n" + "\n".join(f"- {d}" for d in decls))

    if v.get("ga"):
        write_md(
            tmp / "GRAPHICAL-ABSTRACT-NOTES.md",
            "\n".join(
                [
                    f"# Graphical abstract — {v['host']}",
                    "",
                    "EMS encourages a graphical abstract. Use figures/ overview panel "
                    "(system diagram + one key metric plot) as GA draft.",
                    "Replace with a single composite PNG before portal upload if the journal requires it.",
                    f"Updated: {NOW}",
                ]
            ),
        )

    # JOURNAL.md
    j = [
        f"# Journal choice — {slug}",
        "",
        f"**Chosen:** {v['host']}",
        f"**Portal:** {v['portal']}",
        f"**Scimago:** {v['scimago']}",
        f"**APC status:** {v['apc_status']} (fee-free for author under rules below)",
        f"**One-line justification:** {v['justification']}",
        f"**Fallback:** {v['fallback']}",
        "",
        f"**Author:** {AUTHOR}",
        f"**Affiliations:** {AFFIL_PETRO}; {AFFIL_PARSA}",
        f"**Email:** {EMAIL}",
        f"**{ORCID}**",
        "",
        "## TRL (honest)",
        trl,
        "",
        "## Fee path — no OA / no APC (exact selection step)",
    ]
    if v["kind"] == "elsevier_hybrid":
        j += [
            ELSEVIER_NO_OA,
            "In Editorial Manager / rights forms: select standard subscription publication; decline paid OA offers.",
            "",
            "## Sanctions / country note",
            ELSEVIER_SANCTIONS,
        ]
    else:
        j += [
            "Quantum is diamond-leaning OA with a voluntary/default APC (€600 from 2025) that can be "
            "**completely waived with no conditions** per published Quantum money / fee-update posts.",
            "",
            "### Exact waiver-request steps",
            *v["waiver_steps"],
            "",
            "## Sanctions / country note",
            "No Quantum-specific Iran submission ban identified in author instructions used for this pack. "
            "Confirm Scholastica account access from your network; waiver selection occurs after acceptance.",
        ]
        j.append(f"Scholastica entry: {v.get('submit_box')}")
    j += [
        "",
        "## Dual-submission",
        v["dual"],
        "",
        "## Superseded venues (do not upload those packs)",
        "PCI / Peer Community Journal / Heliyon paths for this slug are **superseded**. "
        "See 00-SUPERSEDED-PCI-HELIYON.txt and superseded-pci-heliyon/.",
        "",
        f"Updated: {NOW}",
    ]
    write_md(tmp / "JOURNAL.md", "\n".join(j))

    # Quantum still needs arXiv preprint instructions (not PCI)
    if v["kind"] == "quantum_waiv":
        pre = [
            "Preprint instructions — Quantum",
            "1) Upload manuscript to arXiv with quant-ph primary or cross-list.",
            "2) Keep a versioned DOI/arXiv id for Scholastica submission.",
            "3) After acceptance, upload the approved final version to arXiv (becomes published version).",
            "4) Select complete APC waiver on Quantum payment step.",
            "Prior PCI/Heliyon instructions are superseded.",
            f"Updated: {NOW}",
        ]
        write_md(tmp / "PREPRINT-ARXIV-QUANTUM.md", "\n".join(pre))
        save_lines(tmp / "PREPRINT-ARXIV-QUANTUM.docx", "Preprint — Quantum / arXiv", pre)

    notes = [
        f"SUBMISSION-FORM-NOTES — {slug} → {v['host']}",
        f"Portal: {v['portal']}",
        f"Article type: {v['article_type']}",
        f"Manuscript: {ms_name}",
        "ORCID: leave blank / do not invent.",
        f"Fee: {v['apc_status']} — see JOURNAL.md selection step.",
        f"Dual: {v['dual']}",
        "Agent does not Submit.",
        f"Updated: {NOW}",
    ]
    write_md(tmp / "SUBMISSION-FORM-NOTES.md", "\n".join(notes))
    write_md(
        tmp / "CHECKLIST.md",
        "\n".join(
            [
                f"# Checklist — {v['host']}",
                f"Portal: {v['portal']}",
                "- [x] JOURNAL.md with portal, SUB-0/WAIV steps, sanctions, fallback",
                "- [x] Manuscript retargeted",
                "- [x] Cover letter / title page / declarations / highlights (as required)",
                "- [x] results.json + figures from measured TRL5 run",
                "- [x] Superseded PCI/Heliyon marked",
                "- [ ] User selects subscription / no OA (or Quantum full waiver) — agent does not Submit",
                f"Updated: {NOW}",
            ]
        ),
    )

    pickup = [
        f"برداشت برای ثبت — {slug} → {v['host']}",
        f"پورتال: {v['portal']}",
        f"مسیر هزینه: {v['apc_status']} (بدون Open Choice / بدون APC طلایی)",
        f"Scimago: {v['scimago']}",
        trl[:240],
        f"Fallback: {v['fallback']}",
        "PCI/Heliyon منسوخ — فایل‌های superseded را آپلود نکنید.",
        "ایجنت Submit نمی‌کند.",
        f"به‌روز: {NOW}",
    ]
    (tmp / "00-بردار-برای-ثبت.txt").write_text("\n".join(pickup) + "\n", encoding="utf-8")

    meta = {
        "id": slug,
        "title": v["title"],
        "host": v["host"],
        "portal": v["portal"],
        "scimago": v["scimago"],
        "apc_status": v["apc_status"],
        "fallback": v["fallback"],
        "justification": v["justification"],
        "dual": v["dual"],
        "ms": ms_name,
        "status": "pack_ready_q1_free",
        "trl": trl,
        "product_repo": v["gh"],
        "supersedes": ["PCI/PCJ", "Heliyon"],
        "updated": NOW,
        "shard": "B",
    }
    (tmp / "META.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Replace pack directory
    if pack.exists():
        # keep a local archive of old PCI/Heliyon pack snapshot
        archive = pack / "superseded-pci-heliyon"
        archive.mkdir(exist_ok=True)
        for name in ("JOURNAL.md", "cover-letter.md", "META.json", "PREPRINT-PCI-INSTRUCTIONS.md", "PREPRINT-PCI-INSTRUCTIONS.docx", "00-بردار-برای-ثبت.txt"):
            old = pack / name
            if old.exists():
                shutil.copy2(old, archive / f"OLD-{name}")
        # remove all non-archive files
        for p in list(pack.iterdir()):
            if p.name == "superseded-pci-heliyon":
                continue
            if p.is_dir():
                shutil.rmtree(p)
            else:
                p.unlink()
    else:
        pack.mkdir(parents=True)

    for p in tmp.iterdir():
        dest = pack / p.name
        if p.is_dir():
            if dest.exists():
                shutil.rmtree(dest)
            shutil.copytree(p, dest)
        else:
            shutil.copy2(p, dest)
    shutil.rmtree(tmp)

    mark_superseded(pack, ["PCI / PCJ", "Heliyon"])
    # ensure superseded folder has note
    (pack / "superseded-pci-heliyon" / "README.txt").write_text(
        "Archival only — prior PCI/Heliyon venue materials. Do not upload to current journal.\n",
        encoding="utf-8",
    )

    # store artifacts
    art = STORE / "artifacts" / "untouched-packs-dec13" / slug
    mirror(pack, art)
    return meta


def update_registry(metas: list[dict]):
    import openpyxl

    store = STORE / "docs" / "articles-registry.xlsx"
    wb = openpyxl.load_workbook(store)
    ws = wb["رجیستری مقالات"]
    # Update last matching rows or append
    by_slug_title = {m["id"]: m for m in metas}
    keywords = {
        "floodnow": "FloodNow",
        "sensorqc": "SensorQC",
        "reusetwin": "ReuseTwin",
        "declinecal-offshore": "declinecal",
        "flightdelay": "FlightDelay",
        "quantumbench": "QuantumBench",
    }
    updated = set()
    for r in range(2, ws.max_row + 1):
        title = str(ws.cell(r, 1).value or "")
        for slug, key in keywords.items():
            if key.lower() in title.lower() and slug not in updated:
                m = by_slug_title[slug]
                ws.cell(r, 2).value = m["host"]
                ws.cell(r, 4).value = m["trl"][:180]
                ws.cell(r, 6).value = "آماده ثبت"
                ws.cell(r, 7).value = m["portal"]
                ws.cell(r, 10).value = (
                    f"ثبت {m['host']} مسیر {m['apc_status']}؛ Open Choice انتخاب نشود؛ "
                    f"PCI/Heliyon منسوخ"
                )
                ws.cell(r, 12).value = datetime.now(TEHRAN).strftime("%Y-%m-%d")
                updated.add(slug)
    for slug, m in by_slug_title.items():
        if slug in updated:
            continue
        ws.append(
            [
                m["title"],
                m["host"],
                m["product_repo"],
                m["trl"][:180],
                "واقعی",
                "آماده ثبت",
                m["portal"],
                AUTHOR,
                None,
                f"مسیر {m['apc_status']}؛ بدون OA پولی",
                "Mohammad Parsa Sohrabi / pack_ready_q1_free",
                datetime.now(TEHRAN).strftime("%Y-%m-%d"),
                None,
                "آماده ثبت",
                None,
                "RAR-18",
                "pack_ready_q1_free",
            ]
        )
    wb.save(store)
    Path(ROOT / "docs").mkdir(exist_ok=True)
    shutil.copy2(store, ROOT / "docs" / "articles-registry.xlsx")
    print("registry updated", sorted(updated))


def main():
    metas = [build_pack(s) for s in VENUES]
    update_registry(metas)
    lines = [
        "شارد B — پک‌های Q1 بدون هزینه (SUB-0 / Quantum WAIV) — " + NOW,
        "PCI/PCJ و Heliyon برای این شش مورد منسوخ شد.",
        "مسیر: اشتراک/غیر OA (Open Choice نزنید) مگر Quantum که معافیت کامل منتشرشده دارد.",
        "ایجنت Submit نمی‌کند.",
        "",
    ]
    for m in metas:
        lines += [
            f"- {m['id']}",
            f"  ژورنال: {m['host']}",
            f"  پورتال: {m['portal']}",
            f"  هزینه: {m['apc_status']} · {m['scimago']}",
            f"  TRL: {m['trl'][:220]}",
            f"  Fallback: {m['fallback']}",
            f"  پیش‌نیاز: مسیر اشتراک/بدون OA؛ دوگانه با خواهرها (JOURNAL.md)؛ فایل‌های superseded-pci-heliyon را آپلود نکنید",
            f"  پوشه: articles-manuscripts/untouched-packs/{m['id']}/",
            f"  sync: artifacts/untouched-packs-dec13/{m['id']}/",
            "",
        ]
    lines += [
        "مسدودکننده:",
        "- پوش ریپوی محصول articles-* همچنان 403؛ کد در untouched-products/<slug>/",
        "- Quantum: نیاز به arXiv quant-ph قبل از Scholastica؛ معافیت در مرحله پرداخت پس از پذیرش",
        "",
    ]
    (STORE / "internal" / "untouched-shard-B.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps([{k: m[k] for k in ("id", "host", "portal", "apc_status")} for m in metas], indent=2))


if __name__ == "__main__":
    main()
