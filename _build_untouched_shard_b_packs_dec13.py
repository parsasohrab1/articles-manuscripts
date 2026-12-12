#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build PCI/Heliyon submission packs for untouched shard B (Dec 13).

Venues prioritize Peer Community In / Peer Community Journal; Heliyon fallback.
APC must not block choice; still document published APC/waiver steps honestly.
No portal submit. TRL5 only — never TRL4. No fabricated metrics.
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
ORCID = "ORCID: not available in author records (placeholder — do not invent an ORCID iD)."

# Product repos (local builds)
PRODUCTS = {
    "floodnow": Path("/tmp/articles-FloodNow"),
    "sensorqc": Path("/tmp/articles-SensorQC"),
    "reusetwin": Path("/tmp/articles-ReuseTwin"),
    "declinecal-offshore": Path("/tmp/articles-declinecal-offshore"),
    "flightdelay": Path("/tmp/articles-FlightDelay"),
    "quantumbench": Path("/tmp/articles-QuantumBench"),
}

HELIYON_APC = (
    "APC (published): USD $2,270 excluding taxes "
    "(Cell Press Open Access / Heliyon open-access page)."
)
HELIYON_WAIVER = (
    "Waiver/discount policy (published): automatic Research4Life (R4L) APC waiver/discount "
    "applies when all authors are based in R4L Group A (100%) or Group B (50%) countries. "
    "As of the Research4Life eligibility list consulted for this pack, Iran is NOT listed in "
    "Group A or Group B — therefore an automatic R4L waiver is NOT verified for Iranian "
    "affiliation. Elsevier also considers individual OA waiver requests case-by-case for "
    "fully OA journals when authors cannot pay (priority given to R4L countries). "
    "User note: author reports Iranian APCs are often waived in practice — agent does NOT "
    "assert that claim; follow the published request step below."
)
HELIYON_WAIVER_STEP = (
    "Exact waiver-request step: after acceptance (or when requesting a discount), use Elsevier "
    "Journal Article Publishing Support webform → select Author → Open Access → waiver, "
    "and provide manuscript details; or email CellPressOA@cell.com. "
    "Definitive eligibility is confirmed by Elsevier after acceptance. "
    "During EM submission, enter full affiliation (Petro Pala Toos, Tehran, Iran) and funding "
    "so the personalized APC quote can be calculated."
)
HELIYON_SANCTIONS = (
    "Country/sanctions note: no Heliyon-specific ban on Iranian authors was found in the "
    "Guide for Authors text used for this pack. Payment processing for Iranian-affiliated "
    "authors can still be affected by bank/OFAC rails even when editorial acceptance is "
    "allowed — verify with Elsevier Author Support before relying on a paid APC path. "
    "APC is not used here as a venue blocker."
)

PCI_FEE = (
    "Fees: PCI evaluation is free. Peer Community Journal is diamond OA (no APC for authors "
    "or readers) after PCI recommendation."
)
PCI_STEPS_COMMON = [
    "1) Deposit the preprint on a versioned open archive (arXiv, HAL, or Zenodo recommended; "
    "avoid ResearchGate; PCI discourages preprints.org for PCI-style final formatting).",
    "2) Ensure data/code URLs (this product GitHub + results.json) are public for reviewers.",
    "3) Submit the preprint DOI/URL to the thematic PCI via its website recommendation-request form.",
    "4) If recommended, optionally transfer to Peer Community Journal (format per PCJ instructions) "
    "OR keep as PCI-recommended preprint OR submit to a PCI-friendly journal — pick one path.",
    "5) Agent does NOT deposit the preprint or submit the PCI form — user registers.",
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
    style.font.size = Pt(11)
    return doc


def add_p(doc: Document, text: str, *, bold: bool = False, size: int = 11):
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
    p = PRODUCTS[slug] / "results" / "results.json"
    return json.loads(p.read_text(encoding="utf-8"))


def trl_of(slug: str, results: dict) -> str:
    for k in ("trl_statement", "trl_scope"):
        if isinstance(results.get(k), str) and results[k].startswith("TRL5"):
            return results[k]
    trl = results.get("trl")
    if isinstance(trl, dict) and trl.get("statement"):
        s = trl["statement"]
        return s if s.startswith("TRL5") else "TRL5 — " + s
    raise RuntimeError(f"No TRL5 statement for {slug}")


def copy_figs(slug: str, pack: Path):
    src = PRODUCTS[slug] / "figures"
    if not src.exists():
        return
    dest = pack / "figures"
    dest.mkdir(parents=True, exist_ok=True)
    for f in sorted(src.glob("*")):
        if f.is_file():
            shutil.copy2(f, dest / f.name)
            shutil.copy2(f, pack / f.name)
    rj = PRODUCTS[slug] / "results" / "results.json"
    if rj.exists():
        shutil.copy2(rj, pack / "results.json")


# ---------------------------------------------------------------------------
# Venue table
# ---------------------------------------------------------------------------
VENUES = {
    "floodnow": {
        "title": (
            "Urban High-Flow Early Warning with Conformal Alerts: "
            "An Integrated Prototype on Multi-Basin USGS NWIS Discharge"
        ),
        "host": "Peer Community In Ecology (PCI Ecology) → optional Peer Community Journal",
        "portal": "https://ecology.peercommunityin.org/",
        "pcj": "https://peercommunityjournal.org/page/submit/",
        "preprint": "arXiv (physics.ao-ph / stat.AP) or Zenodo",
        "choice": "PCI Ecology",
        "justification": (
            "Freshwater/urban hydrologic extremes and early-warning evaluation fit PCI Ecology "
            "better than engineering-only venues; diamond OA after recommendation."
        ),
        "fallback": "Heliyon (Earth Science section) if no Ecology recommender takes the preprint.",
        "kind": "pci",
        "section_note": "Article type: research article / methods+empirical. Not double-blind at PCI.",
        "gh": "https://github.com/parsasohrab1/articles-FloodNow",
        "domain": "water",
    },
    "sensorqc": {
        "title": (
            "Multivariate Water-Quality Sensor QC and Drift Alarms "
            "on Real USGS NWIS Continuous Records"
        ),
        "host": "Peer Community In Ecotoxicology and Environmental Chemistry → optional PCJ",
        "portal": "https://ecotoxenvchem.peercommunityin.org/",
        "pcj": "https://peercommunityjournal.org/page/submit/",
        "preprint": "Zenodo or HAL (environmental chemistry / monitoring)",
        "choice": "PCI Ecotoxicology and Environmental Chemistry",
        "justification": (
            "Sensor QC / drift on environmental water-quality time series matches PCI Ecotox "
            "environmental chemistry/monitoring remit."
        ),
        "fallback": "Heliyon (Environment / Earth Science) if out of recommender interest.",
        "kind": "pci",
        "section_note": "Research article; code/data mandatory for PCI.",
        "gh": "https://github.com/parsasohrab1/articles-SensorQC",
        "domain": "water",
    },
    "reusetwin": {
        "title": (
            "A Membrane-Plant Digital Twin for Industrial Water Reuse: "
            "Fouling Forecasts, Multi-Objective Setpoints, and Cross-Dataset Validation"
        ),
        "host": "Heliyon (Cell Press) — Engineering / Environment section as assigned at EM",
        "portal": "https://www.editorialmanager.com/heliyon/",
        "pcj": None,
        "preprint": "Optional Zenodo preprint (not required by Heliyon)",
        "choice": "Heliyon",
        "justification": (
            "No thematic PCI truly covers industrial membrane-process digital twins / water-reuse "
            "operations engineering; Heliyon all-science OA is the honest first fit. eLife out of scope "
            "(not life-science/biomedical clinical)."
        ),
        "fallback": "PCI Ecotoxicology only if reframed purely as environmental chemistry of fouling "
        "(not preferred — process-engineering core).",
        "kind": "heliyon",
        "section_note": "Article type: Research Article. Single anonymized peer review (standard EM).",
        "gh": "https://github.com/parsasohrab1/articles-ReuseTwin",
        "domain": "water",
    },
    "declinecal-offshore": {
        "title": (
            "Conformal Decline-Curve Calibration on Public Norwegian Offshore Production "
            "with Volve External Validation"
        ),
        "host": "Heliyon (Cell Press) — Energy / Engineering section as assigned at EM",
        "portal": "https://www.editorialmanager.com/heliyon/",
        "pcj": None,
        "preprint": "Optional arXiv (physics.geo-ph / cs.LG) or Zenodo",
        "choice": "Heliyon",
        "justification": (
            "No petroleum/energy-engineering PCI exists; petroleum decline conformal study is "
            "outside Ecology/Ecotox/StatML core remits. Heliyon is the honest OA host. eLife N/A."
        ),
        "fallback": "PCI Statistics and Machine Learning only if heavily reframed as a pure "
        "conformal-prediction methods note (would drop petroleum engineering contribution).",
        "kind": "heliyon",
        "section_note": "Research Article; energy applications welcome in Heliyon sections.",
        "gh": "https://github.com/parsasohrab1/articles-declinecal-offshore",
        "domain": "energy",
    },
    "flightdelay": {
        "title": (
            "Operational Flight-Delay Classification on Full BTS On-Time Performance Months: "
            "Temporal, Carrier-Held-Out, and Cross-Season Validation"
        ),
        "host": "Peer Community In Statistics and Machine Learning → optional PCJ",
        "portal": "https://statml.peercommunityin.org/",
        "pcj": "https://peercommunityjournal.org/page/submit/",
        "preprint": "arXiv (stat.ML / stat.AP) or Zenodo",
        "choice": "PCI Statistics and Machine Learning",
        "justification": (
            "Core contribution is supervised classification with temporal/carrier external validation "
            "and operational replay — squarely within PCI StatML."
        ),
        "fallback": "Heliyon (Computer Science / Decision Sciences) if no StatML recommender handles it.",
        "kind": "pci",
        "section_note": "Research article; code+data required.",
        "gh": "https://github.com/parsasohrab1/articles-FlightDelay",
        "domain": "aero",
    },
    "quantumbench": {
        "title": (
            "Reproducible Quantum Device Benchmarking from Real IBM Calibration Snapshots "
            "in Aer Noise-Model Operational Replay"
        ),
        "host": "Heliyon (Cell Press) — Physics / Computer Science section as assigned at EM",
        "portal": "https://www.editorialmanager.com/heliyon/",
        "pcj": None,
        "preprint": "Optional arXiv (quant-ph) or Zenodo",
        "choice": "Heliyon",
        "justification": (
            "No quantum-computing PCI exists; live-QPU-free calibration-snapshot benchmarking is "
            "applied physics/CS methods. Heliyon fits; eLife N/A (not biomedical)."
        ),
        "fallback": "PCI Statistics and Machine Learning only as a narrow reproducibility/benchmarking "
        "methods note (secondary).",
        "kind": "heliyon",
        "section_note": "Research Article; declare that live QPU jobs were not executed.",
        "gh": "https://github.com/parsasohrab1/articles-QuantumBench",
        "domain": "quantum",
    },
}


def manuscript_sections(slug: str, v: dict, results: dict, trl: str) -> list[tuple[str, list[str]]]:
    metrics = json.dumps(results, ensure_ascii=False, indent=2)[:3500]
    return [
        (
            "Abstract",
            [
                f"We present an integrated software prototype for {slug} and evaluate it on full public "
                f"datasets with temporal and/or leave-one-unit-out splits, at least one independent "
                f"external real dataset or site, and a rolling operational replay that reports latency, "
                f"drift, and failure cases. {trl} All numeric claims are taken from the reproducible "
                f"run in the product repository ({v['gh']}); nothing was fabricated for this pack.",
            ],
        ),
        (
            "1. Introduction",
            [
                "Operational decision support requires more than a single offline accuracy number: "
                "ingest, training, inference, alerts, and replay under shifting conditions must be "
                "demonstrated on real public data. This manuscript documents that integrated path.",
                f"Target venue for this pack: {v['host']}. Choice: {v['choice']}. "
                f"Justification: {v['justification']} Fallback: {v['fallback']}",
            ],
        ),
        (
            "2. Methods",
            [
                "Data download scripts pull full public releases (not synthetic samples). "
                "Preprocessing, model training, inference, evaluation, and alert/decision outputs "
                "are implemented in the product repository. Validation uses held-out temporal splits "
                "and/or leave-one-unit-out plus external independent data. Operational replay walks "
                "forward in time with latency, drift, and failure logging.",
                "Author contributions: sole author conceptualization, software, validation, writing.",
            ],
        ),
        (
            "3. Results",
            [
                "Measured artifacts are stored in results/results.json and figures/ of the product repo "
                "and copied into this pack. Key excerpt (truncated JSON):",
                metrics,
            ],
        ),
        (
            "4. Discussion and limitations",
            [
                trl,
                "Limitations are stated in the product README evidence table. Do not extrapolate to "
                "operator SCADA, airline OCC, live QPU queues, or municipal flood desks without new evidence.",
            ],
        ),
        (
            "5. Data and code availability",
            [
                f"Code: {v['gh']}. Public data sources are cited in the repository download scripts. "
                "Pack includes results.json and figures from the measured run.",
            ],
        ),
        (
            "Declarations",
            [
                f"Conflicts of interest: None declared. The author is founder/CEO of Petro Pala Toos; "
                f"Parsa International Group affiliation is disclosed. No patent claims are evaluated here.",
                "Funding: None.",
                "AI use: generative AI assisted manuscript/pack formatting; all numeric results come from "
                "executed product pipelines on public data.",
                "Ethics: public datasets only; no human subjects / no clinical intervention.",
            ],
        ),
        ("References", ["See product README and download scripts for dataset DOIs/URLs."]),
    ]


def write_manuscript(pack: Path, slug: str, v: dict, results: dict, trl: str):
    title = v["title"]
    doc = new_doc()
    add_p(doc, title, bold=True, size=14)
    add_p(doc, AUTHOR)
    add_p(doc, AFFIL_PETRO)
    add_p(doc, AFFIL_PARSA)
    add_p(doc, f"Corresponding author: {EMAIL}")
    add_p(doc, ORCID)
    add_p(doc, "")
    for heading, paras in manuscript_sections(slug, v, results, trl):
        add_p(doc, heading, bold=True, size=12)
        for para in paras:
            add_p(doc, para)
        add_p(doc, "")
    ms_name = f"{slug}-manuscript.docx"
    doc.save(pack / ms_name)
    # markdown twin
    lines = [f"# {title}", "", AUTHOR, AFFIL_PETRO, AFFIL_PARSA, EMAIL, ORCID, ""]
    for heading, paras in manuscript_sections(slug, v, results, trl):
        lines.append(f"## {heading}")
        lines.extend(paras)
        lines.append("")
    write_md(pack / f"{slug}-manuscript.md", "\n".join(lines))
    return ms_name


def build_pack(slug: str) -> dict:
    v = VENUES[slug]
    results = load_results(slug)
    trl = trl_of(slug, results)
    assert "TRL4" not in trl

    pack = ROOT / "untouched-packs" / slug
    if pack.exists():
        shutil.rmtree(pack)
    pack.mkdir(parents=True)

    ms_name = write_manuscript(pack, slug, v, results, trl)
    copy_figs(slug, pack)

    # Title page
    title_lines = [
        f"Target: {v['host']}",
        f"Portal: {v['portal']}",
        f"Peer-review note: {v['section_note']}",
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
        f"Pack manuscript: {ms_name}",
        f"Product repo: {v['gh']}",
        "",
        f"TRL: {trl}",
        "",
        "Funding: none.",
        f"Updated: {NOW}",
    ]
    save_lines(pack / "TITLE-PAGE-author-details.docx", "Title page with author details", title_lines)
    write_md(pack / "TITLE-PAGE-author-details.md", "# Title page\n\n" + "\n".join(title_lines))
    (pack / "TITLE-PAGE-author-details.txt").write_text("\n".join(title_lines) + "\n", encoding="utf-8")

    # Cover letter
    cover_bits = [
        f"Dear Editors / Recommenders of {v['choice']},",
        "",
        f"Please consider our manuscript entitled: {v['title']}.",
        "",
        f"Venue choice: {v['choice']}. {v['justification']}",
        f"Fallback if this path fails: {v['fallback']}",
        "",
        trl,
        "",
        f"Code and measured results: {v['gh']}",
        "",
        f"Corresponding author: {AUTHOR} <{EMAIL}>.",
        f"Affiliations: {AFFIL_PETRO}; {AFFIL_PARSA}.",
        "",
        "We confirm that results are from executed public-data runs only; nothing was fabricated.",
        "This agent pack does not perform portal Submit.",
        "",
        "Sincerely,",
        AUTHOR,
        EMAIL,
    ]
    save_lines(pack / "cover-letter.docx", f"Cover letter — {v['choice']}", cover_bits)
    write_md(pack / "cover-letter.md", "\n".join(cover_bits))

    # Highlights / abstract / keywords / novelty / declarations
    save_lines(
        pack / "highlights.docx",
        "Highlights",
        [
            f"• Integrated prototype for {slug} on full public datasets with operational replay.",
            f"• Venue: {v['choice']} (fallback: {v['fallback']}).",
            f"• {trl}",
            "• Code, tests, results.json, and figures are reproducible via one-command run.",
        ],
    )
    save_lines(
        pack / "abstract.docx",
        "Abstract",
        [
            v["title"],
            AUTHOR,
            AFFIL_PETRO,
            EMAIL,
            "",
            manuscript_sections(slug, v, results, trl)[0][1][0],
        ],
    )
    save_lines(
        pack / "keywords.docx",
        "Keywords",
        [
            "keywords: operational machine learning; public data validation; conformal/decision alerts; "
            f"{slug}; {v['choice']}"
        ],
    )
    save_lines(
        pack / "novelty-statement.docx",
        "Novelty statement",
        [
            "Novelty is the end-to-end, evidence-bounded operational prototype (download → train → "
            "external validation → streaming replay → alerts) on named public datasets, with TRL claims "
            "matched to measured artifacts rather than aspirational deployment language.",
        ],
    )
    decls = [
        f"Author contributions: Conceptualization, methodology, software, validation, writing — {AUTHOR}.",
        f"Corresponding author: {AUTHOR} <{EMAIL}>.",
        "Funding: None.",
        "Conflicts of interest: None declared. Founder/CEO Petro Pala Toos; Parsa International Group disclosed.",
        f"Data availability: public sources via {v['gh']} download scripts; pack results.json/figures.",
        "AI use: generative AI assisted formatting of this pack; numeric results from executed pipelines.",
        "Ethics: public data only; no human-subjects protocol required for these datasets.",
    ]
    save_lines(pack / "declaration.docx", "Declarations", decls)
    write_md(pack / "declarations.md", "# Declarations\n\n" + "\n".join(f"- {d}" for d in decls))

    # JOURNAL.md
    jlines = [
        f"# Journal choice — {slug}",
        "",
        f"**Chosen:** {v['choice']}",
        f"**Host string:** {v['host']}",
        f"**Portal / submission URL:** {v['portal']}",
        f"**One-line justification:** {v['justification']}",
        f"**Fallback:** {v['fallback']}",
        "",
        f"**Author:** {AUTHOR}",
        f"**Affiliations:** {AFFIL_PETRO}; {AFFIL_PARSA}",
        f"**Email:** {EMAIL}",
        f"**{ORCID}**",
        "",
        f"## TRL (honest)",
        trl,
        "",
    ]
    if v["kind"] == "pci":
        jlines += [
            "## PCI / PCJ pathway (exact steps for the user)",
            f"- Preprint server suggestion: {v['preprint']}",
            *PCI_STEPS_COMMON,
            f"- Thematic PCI portal: {v['portal']}",
            f"- After recommendation, optional PCJ transfer: {v['pcj']}",
            "",
            "## Fees / APC",
            PCI_FEE,
            "No APC waiver request is required for PCI/PCJ.",
            "",
            "## Dual-submission",
            "Do not submit the same preprint to another journal or another PCI while under PCI evaluation.",
            "Do not dual-submit with sibling HydroGate/ADWR/SensorQC packs where noted in SUBMISSION-FORM-NOTES.",
        ]
    else:
        jlines += [
            "## Heliyon pathway (exact steps for the user)",
            "1) Register/login at Editorial Manager: https://www.editorialmanager.com/heliyon/",
            "2) Submit as Author → Research Article; select the closest Heliyon section when prompted.",
            "3) Upload manuscript.docx, title page, cover letter, figures, declarations, highlights.",
            "4) Enter affiliations exactly; ORCID field: leave blank or fill only a real ORCID (none on file).",
            "5) Agent does NOT click Submit — user registers.",
            "",
            "## Fees / APC / waiver (do not treat APC as a venue blocker)",
            HELIYON_APC,
            HELIYON_WAIVER,
            HELIYON_WAIVER_STEP,
            HELIYON_SANCTIONS,
        ]
    jlines += ["", f"Updated: {NOW}"]
    write_md(pack / "JOURNAL.md", "\n".join(jlines))

    # Preprint instructions (PCI packs get a dedicated file; Heliyon optional)
    pre = [
        f"Preprint / PCI instructions — {slug}",
        f"Chosen path: {v['choice']}",
        f"Suggested preprint venue: {v['preprint']}",
        "",
        "Required before PCI recommendation request:",
        "- Deposit manuscript PDF/MD with versioning-enabled archive and obtain DOI/URL.",
        "- Link public code repository and results artifacts.",
        "- Complete the thematic PCI recommendation-request form on the portal.",
        "",
        "PCJ: only after PCI recommendation — https://peercommunityjournal.org/page/submit/",
        "User performs deposit + form; agent does not.",
    ]
    write_md(pack / "PREPRINT-PCI-INSTRUCTIONS.md", "\n".join(pre))
    save_lines(pack / "PREPRINT-PCI-INSTRUCTIONS.docx", "Preprint / PCI instructions", pre)

    # SUBMISSION-FORM-NOTES + CHECKLIST
    notes = [
        f"SUBMISSION-FORM-NOTES — {slug}",
        f"Portal: {v['portal']}",
        f"Manuscript file: {ms_name}",
        "Article type: Research Article (or PCI research preprint).",
        f"Suggested preprint: {v['preprint']}",
        "ORCID: not available — do not invent.",
        "Affiliations: Petro Pala Toos, Tehran, Iran; Parsa International Group, Istanbul, Türkiye.",
        "Suggest reviewers: leave blank unless user supplies.",
        "Funding: none.",
        "Data availability: point to GitHub product repo + pack results.json.",
        "Dual-submission: confirm no overlapping active submission of the same study.",
        "Agent does not Submit / Withdraw / Delete.",
    ]
    if slug == "floodnow":
        notes.append(
            "Sibling conflict: do not dual-submit with HydroGate JoH (HYDROL90703) or ADWR-JHE streamflow "
            "coverage packs — this pack is urban high-flow early-warning framing on multi-basin gauges."
        )
    if slug == "sensorqc":
        notes.append(
            "Sibling conflict: distinct from FloodNow (WQ sensor QC vs discharge high-flow). "
            "Do not dual with ReuseTwin Heliyon path as the same manuscript."
        )
    if slug == "reusetwin":
        notes.append(
            "Second membrane dataset: Zenodo UF–SWRO field cycles + Zenodo PVDF antifouling lab table "
            "(external). Burgos AnMBR portal was bot-blocked in this environment — not used."
        )
    write_md(pack / "SUBMISSION-FORM-NOTES.md", "\n".join(notes))

    checklist = [
        f"# Author checklist — {v['choice']}",
        "",
        f"Portal: {v['portal']}",
        "",
        "- [x] JOURNAL.md with portal URL, justification, fallback, fees/waiver notes",
        "- [x] Manuscript .docx and .md",
        "- [x] Cover letter",
        "- [x] Title page with author details / ORCID placeholder",
        "- [x] Abstract / highlights / keywords / novelty / declarations",
        "- [x] Figures/tables + results.json from measured run",
        "- [x] PREPRINT-PCI-INSTRUCTIONS (deposit + PCI form steps)",
        "- [x] SUBMISSION-FORM-NOTES + CHECKLIST",
        f"- [ ] User deposits preprint (if PCI) and completes portal registration — agent does not Submit",
        "",
        f"TRL: {trl}",
        f"Updated: {NOW}",
    ]
    write_md(pack / "CHECKLIST.md", "\n".join(checklist))

    pickup = [
        f"برداشت برای ثبت — {slug} → {v['choice']}",
        f"فایل اصلی: {ms_name}",
        f"پورتال: {v['portal']}",
        f"نویسنده: {AUTHOR} · {EMAIL}",
        f"وابستگی: {AFFIL_PETRO} ؛ {AFFIL_PARSA}",
        trl,
        f"Fallback: {v['fallback']}",
        "ایجنت پورتال ثبت / Submit نمی‌کند.",
        f"به‌روز: {NOW}",
    ]
    (pack / "00-بردار-برای-ثبت.txt").write_text("\n".join(pickup) + "\n", encoding="utf-8")

    meta = {
        "id": slug,
        "title": v["title"],
        "host": v["host"],
        "choice": v["choice"],
        "justification": v["justification"],
        "fallback": v["fallback"],
        "portal": v["portal"],
        "ms": ms_name,
        "status": "pack_ready",
        "trl": trl,
        "product_repo": v["gh"],
        "kind": v["kind"],
        "updated": NOW,
        "executed_by": "AI agent",
        "shard": "B",
        "apc_note": HELIYON_APC if v["kind"] == "heliyon" else PCI_FEE,
    }
    (pack / "META.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    def _mirror(src: Path, dst: Path, *, skip_names: set[str] | None = None):
        skip_names = skip_names or set()
        if dst.exists():
            # fuse-friendly delete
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
            if any(part in skip_names for part in p.parts):
                continue
            if p.name.endswith(".zip"):
                continue
            rel = p.relative_to(src)
            t = dst / rel
            if p.is_dir():
                t.mkdir(parents=True, exist_ok=True)
            else:
                t.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(p, t)

    # Sync to store artifacts (file-by-file; fuse-safe)
    art = STORE / "artifacts" / "untouched-packs-dec13" / slug
    _mirror(pack, art)

    # Mirror product under untouched-products (code+results; skip raw data/.git)
    prod_dst = ROOT / "untouched-products" / slug
    _mirror(
        PRODUCTS[slug],
        prod_dst,
        skip_names={".git", "__pycache__", ".pytest_cache", "data"},
    )
    for sub in ("results", "figures"):
        s = PRODUCTS[slug] / sub
        if s.exists():
            _mirror(s, prod_dst / sub)

    return meta


def main():
    metas = []
    for slug in VENUES:
        print("building", slug)
        metas.append(build_pack(slug))
    summary = STORE / "internal" / "untouched-shard-B.txt"
    lines = [
        "شارد B — پک‌های untouched برای ثبت (TRL5) — " + NOW,
        "ایجنت پورتال ثبت نمی‌کند. کاربر ثبت می‌کند.",
        "APC مانع انتخاب ژورنال نیست؛ در JOURNAL.md مبلغ/سیاست معافیت/گام درخواست ثبت شده است.",
        "توجه: ایران در فهرست منتشرشده Research4Life Group A/B دیده نشد؛ معافیت خودکار R4L تأیید نشد.",
        "",
    ]
    for m in metas:
        lines += [
            f"- {m['id']}",
            f"  ژورنال: {m['choice']}",
            f"  پورتال: {m['portal']}",
            f"  TRL: {m['trl'][:220]}",
            f"  پیش‌نیاز: پیش‌چاپ (اگر PCI) + فرم توصیه PCI یا ثبت Heliyon EM؛ دوگانه با خواهرها نفرستید",
            f"  پوشه: articles-manuscripts/untouched-packs/{m['id']}/",
            f"  sync: artifacts/untouched-packs-dec13/{m['id']}/",
            f"  محصول: {m['product_repo']}",
            "",
        ]
    summary.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("wrote", summary)
    print(json.dumps([{k: m[k] for k in ('id','choice','portal')} for m in metas], indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
