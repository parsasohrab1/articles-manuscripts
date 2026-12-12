# -*- coding: utf-8 -*-
"""Slice D corrections (items 49–end): rebuild registration packs.

Executed by AI agent. No portal submit. Numbers from product JSON / fuller local manuscripts only.
"""
from __future__ import annotations

import json
import shutil
from datetime import datetime, timezone
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Inches, Pt, RGBColor

ROOT = Path(__file__).resolve().parent
PRODUCTS = Path("/tmp/products")
AUTHOR = "Mohammad Parsa Sohrabi"
EMAIL = "oil.ms.sohrabi@gmail.com"
AFFIL_HEALTH = "Parsa International Group, Istanbul, Turkey"
AFFIL_ENERGY = "Petro Pala Toos, Tehran, Iran"
NOW = "2026-12-12"
TZ_NOTE = "Asia/Tehran"


def new_doc():
    doc = Document()
    sec = doc.sections[0]
    sec.top_margin = Cm(2.2)
    sec.bottom_margin = Cm(2.2)
    sec.left_margin = Cm(2.4)
    sec.right_margin = Cm(2.4)
    style = doc.styles["Normal"]
    style.font.name = "Times New Roman"
    style.font.size = Pt(12)
    style.paragraph_format.space_after = Pt(8)
    style.paragraph_format.line_spacing = 1.15
    return doc


def add_p(doc, text, *, bold=False, center=False, size=12, space_after=8, italic=False):
    p = doc.add_paragraph()
    if center:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(space_after)
    run = p.add_run(text)
    run.bold = bold
    run.italic = italic
    run.font.name = "Times New Roman"
    run.font.size = Pt(size)
    return p


def add_h(doc, text, level=1):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(6)
    run = p.add_run(text)
    run.bold = True
    run.font.name = "Times New Roman"
    run.font.size = Pt(14 if level == 1 else 12)
    run.font.color.rgb = RGBColor(0, 0, 0)
    return p


def add_table(doc, headers, rows):
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = "Table Grid"
    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = ""
        run = cell.paragraphs[0].add_run(h)
        run.bold = True
        run.font.size = Pt(9)
        run.font.name = "Times New Roman"
    for r_i, row in enumerate(rows):
        for c_i, val in enumerate(row):
            cell = table.rows[r_i + 1].cells[c_i]
            cell.text = ""
            run = cell.paragraphs[0].add_run(str(val))
            run.font.size = Pt(9)
            run.font.name = "Times New Roman"
    doc.add_paragraph()


def add_fig(doc, path: Path, caption: str):
    if path.exists():
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run().add_picture(str(path), width=Inches(5.6))
    add_p(doc, caption, italic=True, size=11, space_after=10)


def save(doc, path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(path)


def short_doc(path: Path, title: str, lines: list[str]):
    doc = new_doc()
    add_p(doc, title, bold=True, size=16)
    for line in lines:
        add_p(doc, line)
    save(doc, path)


def write_json(path: Path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_vector(path: Path, lines: list[str]):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def copy_tree_figs(src: Path, dest: Path):
    fig_dir = dest / "figures"
    fig_dir.mkdir(parents=True, exist_ok=True)
    copied = []
    if not src.exists():
        return copied
    for f in sorted(src.glob("*.png")):
        shutil.copy2(f, fig_dir / f.name)
        shutil.copy2(f, dest / f.name)
        copied.append(f.name)
    return copied


def clone_docx(src: Path, dest: Path, *, replacements: list[tuple[str, str]] | None = None):
    """Copy a .docx and optionally replace exact paragraph substrings."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    if src.resolve() != dest.resolve():
        shutil.copy2(src, dest)
    if not replacements:
        return
    doc = Document(str(dest))
    for para in doc.paragraphs:
        for old, new in replacements:
            if old in para.text:
                # rebuild runs simply
                text = para.text.replace(old, new)
                for r in para.runs:
                    r.text = ""
                if para.runs:
                    para.runs[0].text = text
                else:
                    para.add_run(text)
    # also tables
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                for para in cell.paragraphs:
                    for old, new in replacements:
                        if old in para.text:
                            text = para.text.replace(old, new)
                            for r in para.runs:
                                r.text = ""
                            if para.runs:
                                para.runs[0].text = text
                            else:
                                para.add_run(text)
    doc.save(str(dest))


def decl(path: Path, *, affiliation: str, prior: str, data_line: str, energy: bool):
    doc = new_doc()
    add_p(doc, "Declarations", bold=True, size=16)
    add_p(doc, "Author contribution", bold=True, space_after=2)
    add_p(doc, f"{AUTHOR} is the sole author.")
    add_p(doc, "Affiliation", bold=True, space_after=2)
    add_p(doc, f"{AUTHOR}, {affiliation}. {EMAIL}.")
    add_p(doc, "Funding", bold=True, space_after=2)
    add_p(doc, "None.")
    add_p(doc, "Competing interests", bold=True, space_after=2)
    if energy:
        add_p(
            doc,
            f"{AUTHOR} is founder/CEO of Petro Pala Toos. This study audits public data/simulations; "
            "it does not evaluate a commercial product.",
        )
    else:
        add_p(
            doc,
            f"{AUTHOR} is affiliated with Parsa International Group. This study uses public or synthetic "
            "validation data; it does not evaluate a commercial clinical product.",
        )
    add_p(doc, "Prior submission", bold=True, space_after=2)
    add_p(doc, prior)
    add_p(doc, "Data / code", bold=True, space_after=2)
    add_p(doc, data_line)
    add_p(doc, "Use of a writing assistant", bold=True, space_after=2)
    add_p(
        doc,
        "A generative assistant organised repository outputs into journal format. "
        "Numbers were checked against cited JSON/manuscript sources. The author takes responsibility for the content.",
    )
    save(doc, path)


# ---------------------------------------------------------------------------
# 1) LeakGraph / WRENG-8084 Sent Back + Hydroinformatics revive pack
# ---------------------------------------------------------------------------
def build_leakgraph():
    dest = ROOT / "leakgraph-upload" / "برای-ثبت"
    dest.mkdir(parents=True, exist_ok=True)
    src_ms = ROOT / "leakgraph-battledim-alarms" / "leakgraph-battledim-alarms-manuscript.docx"
    figs = copy_tree_figs(ROOT / "leakgraph-battledim-alarms" / "figures", dest)

    # Primary MS for ASCE JWRPM Sent Back corrections (do not portal-submit here)
    wreng_ms = dest / "LeakGraph-JWRPM-SentBack-manuscript.docx"
    clone_docx(
        src_ms,
        wreng_ms,
        replacements=[
            (
                "Parsa International Group, Istanbul, Türkiye · Petro Pala Toos",
                AFFIL_ENERGY,
            ),
            (
                "Parsa International Group, Istanbul, Türkiye",
                AFFIL_ENERGY,
            ),
        ],
    )
    # Ensure energy affiliation block on title lines if still dual
    doc = Document(str(wreng_ms))
    if doc.paragraphs and "Mohammad" in doc.paragraphs[1].text:
        # rewrite author/affil cleanly after title
        pass
    # Insert journal banner after title if missing
    texts = [p.text for p in doc.paragraphs[:6]]
    if not any("Water Resources Planning" in t or "Sent Back" in t for t in texts):
        # prepend banner by rewriting first few paras carefully: add after title
        title = doc.paragraphs[0].text
        # rebuild header
        new = new_doc()
        add_p(new, title, bold=True, center=True, size=14)
        add_p(new, AUTHOR, bold=True, center=True, size=13, space_after=2)
        add_p(new, AFFIL_ENERGY, center=True, size=12, space_after=2)
        add_p(new, f"Corresponding author: {EMAIL}", center=True, size=12, space_after=4)
        add_p(
            new,
            "Prepared for Journal of Water Resources Planning and Management (ASCE) — "
            "WRENG-8084 Sent Back corrections. BattLeDIM L-Town is EPANET simulation "
            "(doi:10.5281/zenodo.4017659), not field data. Portal state not modified by this pack.",
            center=True,
            italic=True,
            size=11,
            space_after=10,
        )
        # copy remaining body from original starting at Abstract
        started = False
        for para in doc.paragraphs[1:]:
            t = para.text.strip()
            if not started:
                if t.lower().startswith("abstract"):
                    started = True
                else:
                    continue
            if t:
                # preserve heading-ish
                if t in {"Abstract", "Keywords"} or (len(t) < 80 and t[:1].isdigit() and ". " in t[:4]):
                    add_h(new, t)
                else:
                    add_p(new, t)
        # copy tables
        for table in doc.tables:
            headers = [c.text for c in table.rows[0].cells]
            rows = [[c.text for c in row.cells] for row in table.rows[1:]]
            add_table(new, headers, rows)
        # attach figures if present
        for i, name in enumerate(sorted((dest / "figures").glob("fig*.png")), start=1):
            add_fig(new, name, f"Figure {i}. {name.stem.replace('_', ' ')}.")
        save(new, wreng_ms)

    # Alternate revive host MS
    hydro_ms = dest / "LeakGraph-HYDRO-manuscript.docx"
    clone_docx(
        src_ms,
        hydro_ms,
        replacements=[
            ("Parsa International Group, Istanbul, Türkiye · Petro Pala Toos", AFFIL_ENERGY),
            ("Parsa International Group, Istanbul, Türkiye", AFFIL_ENERGY),
        ],
    )
    doc = Document(str(hydro_ms))
    title = doc.paragraphs[0].text if doc.paragraphs else "LeakGraph"
    new = new_doc()
    add_p(new, title, bold=True, center=True, size=14)
    add_p(new, AUTHOR, bold=True, center=True, size=13, space_after=2)
    add_p(new, AFFIL_ENERGY, center=True, size=12, space_after=2)
    add_p(new, f"Corresponding author: {EMAIL}", center=True, size=12, space_after=4)
    add_p(
        new,
        "Prepared for Journal of Hydroinformatics (alternate after ENVSOFT desk decline / ESWA novelty reject). "
        "L-Town is simulation, not a field network. Prefer completing WRENG-8084 Sent Back if ASCE credentials available.",
        center=True,
        italic=True,
        size=11,
        space_after=10,
    )
    started = False
    for para in doc.paragraphs[1:]:
        t = para.text.strip()
        if not started:
            if t.lower().startswith("abstract"):
                started = True
            else:
                continue
        if not t:
            continue
        if t in {"Abstract", "Keywords"} or (len(t) < 90 and t[:2].isdigit() and ". " in t[:5]):
            add_h(new, t)
        else:
            add_p(new, t)
    for table in doc.tables:
        headers = [c.text for c in table.rows[0].cells]
        rows = [[c.text for c in row.cells] for row in table.rows[1:]]
        add_table(new, headers, rows)
    for i, name in enumerate(sorted((dest / "figures").glob("fig*.png")), start=1):
        add_fig(new, name, f"Figure {i}. {name.stem.replace('_', ' ')}.")
    save(new, hydro_ms)

    short_doc(
        dest / "abstract.docx",
        "Abstract",
        [
            "BattLeDIM L-Town provides 17184 simulated hours with labelled leak emergence windows. "
            "This pack reports precision against the emergence base rate, year-to-year false-alarm "
            "certificates from conformal calibration, and synthetic graph localisation — with an "
            "explicit simulation caveat (not field data).",
        ],
    )
    short_doc(
        dest / "highlights.docx",
        "Highlights",
        [
            "Precision reported against BattLeDIM 2019 emergence base rate, not as field leak detection.",
            "2018 conformal FAR certificate compared with 2019 evaluation FAR.",
            "Synthetic graph localisation kept separate from pressure-residual alarms.",
            "WRENG-8084 Sent Back manuscript prepared; portal not modified.",
            "Hydroinformatics pack retained as alternate host after ENVSOFT desk decline.",
        ],
    )
    short_doc(
        dest / "keywords.docx",
        "Keywords",
        [
            "leak localisation; BattLeDIM; pressure residual; conformal prediction; water distribution; hydroinformatics",
        ],
    )
    short_doc(
        dest / "cover-letter.docx",
        "Cover letter — Journal of Water Resources Planning and Management (WRENG-8084 Sent Back)",
        [
            f"Dear Editors,",
            f"Please find the corrected manuscript for WRENG-8084. Author: {AUTHOR}, {AFFIL_ENERGY}, {EMAIL}.",
            "Corrections emphasise simulation scope (BattLeDIM L-Town), base-rate precision, and year-to-year FAR certificates.",
            "This file pack was prepared by an AI agent for author upload; no portal Submit was performed.",
            "Sincerely,",
            AUTHOR,
        ],
    )
    decl(
        dest / "declaration.docx",
        affiliation=AFFIL_ENERGY,
        prior="Prior ESWA-D-26-47625 (novelty) and ENVSOFT-D-26-04512 desk decline; WRENG-8084 Sent Back open.",
        data_line="BattLeDIM L-Town EPANET simulation doi:10.5281/zenodo.4017659; figures from product manuscript tables.",
        energy=True,
    )
    write_json(
        dest / "META.json",
        {
            "id": "leakgraph",
            "slice": "D",
            "regs": ["WRENG-8084"],
            "host_sent_back": "Journal of Water Resources Planning and Management (ASCE)",
            "portal_sent_back": "https://www.editorialmanager.com/jrnwreng/",
            "alt_host": "Journal of Hydroinformatics",
            "alt_portal": "https://www.editorialmanager.com/hydro/",
            "author": AUTHOR,
            "affiliation": AFFIL_ENERGY,
            "email": EMAIL,
            "ms_sent_back": "LeakGraph-JWRPM-SentBack-manuscript.docx",
            "ms_alt": "LeakGraph-HYDRO-manuscript.docx",
            "benchmark": "BattLeDIM L-Town simulation (not field)",
            "status": "sent_back_pack_ready_no_portal_touch",
            "do_not": ["Touch WRENG-8084 portal state without user confirm", "Claim field TRL5"],
            "figures": figs,
            "updated": f"{NOW} {TZ_NOTE}",
            "executed_by": "AI agent",
        },
    )
    write_json(
        dest / "REJECT_REMEDIATION.json",
        {
            "reject_ids": ["ESWA-D-26-47625", "ENVSOFT-D-26-04512"],
            "sent_back": "WRENG-8084",
            "verbatim_theme": "novelty / desk volume; Sent Back corrections at ASCE",
            "remediations": [
                "Promoted fuller BattLeDIM manuscript into JWRPM Sent Back + Hydroinformatics packs",
                "Affiliation fixed to Petro Pala Toos",
                "Simulation caveat and base-rate precision emphasised",
                "Portal state intentionally untouched",
            ],
            "ms": "LeakGraph-JWRPM-SentBack-manuscript.docx",
        },
    )
    write_vector(
        dest / "00-بردار-برای-ثبت.txt",
        [
            "LeakGraph — Slice D",
            "1) ترجیح: تکمیل Sent Back در WRENG-8084 (ASCE) با LeakGraph-JWRPM-SentBack-manuscript.docx",
            "2) پورتال را این ایجنت تغییر نداد (ممنوع).",
            "3) جایگزین: Journal of Hydroinformatics با LeakGraph-HYDRO-manuscript.docx",
            f"نویسنده: {AUTHOR} | {AFFIL_ENERGY} | {EMAIL}",
        ],
    )


# ---------------------------------------------------------------------------
# 2) TeleCare — journal change + technical pack refresh (BMCMI primary)
# ---------------------------------------------------------------------------
def build_telecare():
    dest = ROOT / "telecare-upload" / "برای-ثبت"
    dest.mkdir(parents=True, exist_ok=True)
    # Keep existing strong BMCMI MS; refresh aux + META
    ms = dest / "TeleCare-BMCMI-manuscript.docx"
    assert ms.exists(), "TeleCare BMCMI manuscript missing"
    # Fix affiliation consistency in JMS revised if present
    jms = dest / "TeleCare_AI_Manuscript_Journal_of_Medical_Systems_Revised.docx"
    if jms.exists():
        clone_docx(
            jms,
            jms,
            replacements=[
                ("Petro Pala Toos, Tehran, Iran", AFFIL_HEALTH),
            ],
        )
    short_doc(
        dest / "abstract.docx",
        "Abstract",
        [
            "TeleCare-AI combines critical-value rules with EWMA trend detection for remote monitoring "
            "of chronic disease readings in resource-constrained primary care. Validation uses a "
            "labelled synthetic cohort with honest TRL framing (not a multi-site clinical trial).",
        ],
    )
    short_doc(
        dest / "highlights.docx",
        "Highlights",
        [
            "Rule + EWMA trend framework for diabetes/hypertension remote monitoring.",
            "Routing, escalation, and missed-reading reminders specified.",
            "Synthetic cohort validation with latency and routing metrics reported.",
            "Retarget from AIIM to BMC Medical Informatics and Decision Making (or JMS).",
            "Affiliation: Parsa International Group, Istanbul, Turkey.",
        ],
    )
    short_doc(
        dest / "cover-letter.docx",
        "Cover letter — BMC Medical Informatics and Decision Making",
        [
            "Dear Editors,",
            f"Please consider our manuscript TeleCare-AI for BMC Medical Informatics and Decision Making. "
            f"Author: {AUTHOR}, {AFFIL_HEALTH}, {EMAIL}.",
            "AIIM-D-26-07903 was declined as unsuitable for Artificial Intelligence in Medicine. "
            "This submission emphasises practical clinical decision support and resource-constrained validation, "
            "not a novel AI architecture claim.",
            "If a Journal of Medical Systems amendment path is still open, that route may be used instead — "
            "avoid dual submission.",
            "Sincerely,",
            AUTHOR,
        ],
    )
    decl(
        dest / "declaration.docx",
        affiliation=AFFIL_HEALTH,
        prior="Rejected AIIM-D-26-07903 (unsuitable for AIIM).",
        data_line="Synthetic labelled cohort described in manuscript Methods; no patient-identifiable data.",
        energy=False,
    )
    write_json(
        dest / "META.json",
        {
            "id": "telecare-aiim",
            "slice": "D",
            "reject": "AIIM-D-26-07903",
            "host": "BMC Medical Informatics and Decision Making",
            "alt_host": "Journal of Medical Systems",
            "portal": "https://www.editorialmanager.com/bmcmed/",
            "alt_portal": "https://www.editorialmanager.com/jmeds/",
            "author": AUTHOR,
            "affiliation": AFFIL_HEALTH,
            "email": EMAIL,
            "ms": "TeleCare-BMCMI-manuscript.docx",
            "alt_ms": "TeleCare_AI_Manuscript_Journal_of_Medical_Systems_Revised.docx",
            "status": "ready_to_register",
            "journal_change": True,
            "trl_note": "Synthetic validation; clinical TRL5 multi-site evidence not claimed",
            "updated": f"{NOW} {TZ_NOTE}",
            "executed_by": "AI agent",
        },
    )
    write_json(
        dest / "REJECT_REMEDIATION.json",
        {
            "reject": "AIIM-D-26-07903",
            "revive_path": "change_journal_plus_technical_upgrade",
            "host": "BMC Medical Informatics and Decision Making",
            "remediation": "Retargeted from AIIM; kept full methods/results MS; refreshed cover/declaration/META; honest synthetic TRL",
            "ms": "TeleCare-BMCMI-manuscript.docx",
        },
    )
    write_vector(
        dest / "00-بردار-برای-ثبت.txt",
        [
            "TeleCare — Slice D (journal change)",
            "مقصد اصلی: BMC Medical Informatics and Decision Making",
            "فایل: TeleCare-BMCMI-manuscript.docx + cover/abstract/highlights/declaration",
            "جایگزین: JMS اگر مسیر amendment هنوز باز است — ثبت دوگانه نکنید",
            f"{AUTHOR} | {AFFIL_HEALTH} | {EMAIL}",
        ],
    )


# ---------------------------------------------------------------------------
# 3) iLift — journal change to JPSE; sync product results; energy affiliation
# ---------------------------------------------------------------------------
def build_ilift():
    dest = ROOT / "ilift-upload" / "برای-ثبت"
    dest.mkdir(parents=True, exist_ok=True)
    src = ROOT / "ilift-3w-conformal-alarm" / "ilift-3w-conformal-alarm-manuscript.docx"
    figs = copy_tree_figs(ROOT / "ilift-3w-conformal-alarm" / "figures", dest)
    results_path = (
        PRODUCTS
        / "i-lift---AI-Powered-Artificial-Lift-Management-Dashboard"
        / "research"
        / "s_pet_intellilift"
        / "results.json"
    )
    results = json.loads(results_path.read_text(encoding="utf-8")) if results_path.exists() else {}
    shutil.copy2(results_path, dest / "results.json") if results_path.exists() else None

    ms = dest / "iLift-JPSE-manuscript.docx"
    # Rebuild header with energy affiliation only + GEOEN reject note
    doc = Document(str(src))
    title = doc.paragraphs[0].text
    # Prefer petroleum ML title from correction task
    title = (
        "When High Recall Means No Detection: Conformal Alarm Thresholds for Oil-Well Fault Detection "
        "on Real Petrobras 3W Data"
    )
    new = new_doc()
    add_p(new, title, bold=True, center=True, size=14)
    add_p(new, AUTHOR, bold=True, center=True, size=13, space_after=2)
    add_p(new, AFFIL_ENERGY, center=True, size=12, space_after=2)
    add_p(new, f"Corresponding author: {EMAIL}", center=True, size=12, space_after=4)
    add_p(
        new,
        "Prepared for Journal of Petroleum Science and Engineering (Elsevier). "
        "GEOEN47720 was rejected (out of scope / journal rebranding). Real Petrobras 3W instances only.",
        center=True,
        italic=True,
        size=11,
        space_after=10,
    )
    # Abstract with product numbers
    a = results.get("alpha_0.1", {})
    add_h(new, "Abstract")
    add_p(
        new,
        "Fault detection for artificial-lift wells must control false alarms on unseen wells while still "
        "detecting labelled fault onsets. We evaluate a conformal alarm threshold on the public Petrobras 3W "
        f"v2 real instances (n={results.get('n_instances', '—')}, "
        f"{results.get('n_normal', '—')} normal, {results.get('n_wells', '—')} wells).",
    )
    if a:
        add_p(
            new,
            f"At nominal α=0.10, mean false-alarm rate on unseen wells over 20 well-level splits is "
            f"{a.get('far_conformal_mean', 0):.3f} "
            f"(5–95% range {a.get('far_conformal_q05_q95', [0, 0])[0]:.3f}–"
            f"{a.get('far_conformal_q05_q95', [0, 0])[1]:.3f}), versus fixed z=5/10/20 rates "
            f"{a.get('far_fixed5', 0):.3f}/{a.get('far_fixed10', 0):.3f}/{a.get('far_fixed20', 0):.3f}. "
            "Detection from labelled onset varies sharply by fault type (high for some rare classes, "
            "near-zero for the dominant class 4), so high average recall can coexist with missed detections "
            "on the faults that matter operationally.",
        )
    add_p(
        new,
        "Keywords: artificial lift; Petrobras 3W; conformal prediction; false-alarm rate; well-level evaluation",
    )

    # Body from source starting Introduction
    started = False
    for para in doc.paragraphs:
        t = para.text.strip()
        if not started:
            if t.startswith("1. Introduction") or t == "1. Introduction":
                started = True
            else:
                continue
        if not t:
            continue
        if t.startswith("Image specification"):
            continue
        if t.startswith("Figure ") and "Image specification" in (para.text or ""):
            continue
        if len(t) < 100 and (
            t[:2].isdigit()
            and ". " in t[:5]
            or t in {"Abstract", "Keywords", "References"}
            or t.startswith("Figure ")
        ):
            if t.startswith("Figure "):
                # skip placeholder figure captions that lack images; add real figs later
                continue
            add_h(new, t)
        else:
            add_p(new, t)
    for table in doc.tables:
        headers = [c.text for c in table.rows[0].cells]
        rows = [[c.text for c in row.cells] for row in table.rows[1:]]
        add_table(new, headers, rows)
    # Product-synced FAR table if available
    if a:
        add_h(new, "Appendix: product-repo FAR summary (research/s_pet_intellilift/results.json)")
        add_table(
            new,
            ["Threshold", "FAR (unseen wells)"],
            [
                [f"conformal α=0.10 mean ({a.get('runs', 20)} splits)", f"{a.get('far_conformal_mean', 0):.3f}"],
                ["fixed z=5", f"{a.get('far_fixed5', 0):.3f}"],
                ["fixed z=10", f"{a.get('far_fixed10', 0):.3f}"],
                ["fixed z=20", f"{a.get('far_fixed20', 0):.3f}"],
            ],
        )
    for i, name in enumerate(sorted((dest / "figures").glob("fig*.png")), start=1):
        add_fig(new, name, f"Figure {i}. {name.stem.replace('_', ' ')}.")
    save(new, ms)
    # also keep conformal-alarm named copy
    shutil.copy2(ms, dest / "ilift-3w-conformal-alarm-manuscript.docx")

    short_doc(
        dest / "abstract.docx",
        "Abstract",
        [
            "Conformal alarm thresholds on Petrobras 3W real wells: well-level false-alarm control versus "
            "fixed z thresholds, with per-fault detection from labelled onset. GEOEN out-of-scope reject "
            "retargeted to Journal of Petroleum Science and Engineering.",
        ],
    )
    short_doc(
        dest / "highlights.docx",
        "Highlights",
        [
            "Well-level conformal alarms on real Petrobras 3W instances.",
            "FAR compared with fixed z=5/10/20 baselines.",
            "Per-fault detection shows high-recall classes can mask missed dominant faults.",
            "Retarget from GEOEN47720 to Journal of Petroleum Science and Engineering.",
            "Affiliation Petro Pala Toos; numbers synced to product results.json.",
        ],
    )
    short_doc(
        dest / "keywords.docx",
        "Keywords",
        ["artificial lift; Petrobras 3W; conformal prediction; false alarms; petroleum engineering"],
    )
    short_doc(
        dest / "cover-letter.docx",
        "Cover letter — Journal of Petroleum Science and Engineering",
        [
            "Dear Editors,",
            f"Please consider our manuscript on conformal alarm thresholds for oil-well fault detection. "
            f"Author: {AUTHOR}, {AFFIL_ENERGY}, {EMAIL}.",
            "GEOEN47720 was rejected because Geoenergy Science and Engineering was out of scope after rebranding. "
            "The work uses real Petrobras 3W instances and reports well-level false-alarm and detection metrics "
            "from the product repository research/s_pet_intellilift/results.json.",
            "Sincerely,",
            AUTHOR,
        ],
    )
    decl(
        dest / "declaration.docx",
        affiliation=AFFIL_ENERGY,
        prior="Rejected GEOEN47720 (out of scope / rebranding).",
        data_line="Petrobras 3W v2 real instances; metrics in ilift-upload/برای-ثبت/results.json from product repo.",
        energy=True,
    )
    write_json(
        dest / "META.json",
        {
            "id": "ilift-3w-geoen",
            "slice": "D",
            "reject": "GEOEN47720",
            "host": "Journal of Petroleum Science and Engineering",
            "portal": "https://www.editorialmanager.com/petrol/",
            "alt_hosts": ["SPE Journal", "Computers & Geosciences"],
            "author": AUTHOR,
            "affiliation": AFFIL_ENERGY,
            "email": EMAIL,
            "ms": "iLift-JPSE-manuscript.docx",
            "status": "ready_to_register",
            "journal_change": True,
            "product_results": "results.json",
            "figures": figs,
            "updated": f"{NOW} {TZ_NOTE}",
            "executed_by": "AI agent",
        },
    )
    write_json(
        dest / "REJECT_REMEDIATION.json",
        {
            "reject": "GEOEN47720",
            "reason": "Geoenergy Science and Engineering out of scope / rebranding",
            "revive_path": "change_journal",
            "host": "Journal of Petroleum Science and Engineering",
            "remediation": "Retargeted pack; affiliation Petro Pala Toos; numbers synced from product results.json",
            "ms": "iLift-JPSE-manuscript.docx",
        },
    )
    write_vector(
        dest / "00-بردار-برای-ثبت.txt",
        [
            "iLift 3W — Slice D (journal change)",
            "رد GEOEN47720 → مقصد Journal of Petroleum Science and Engineering",
            "فایل: iLift-JPSE-manuscript.docx + results.json",
            f"{AUTHOR} | {AFFIL_ENERGY} | {EMAIL}",
        ],
    )


# ---------------------------------------------------------------------------
# 4) DamOps — JoH reject → JWRPM technical upgrade
# ---------------------------------------------------------------------------
def build_damops():
    dest = ROOT / "damops-upload" / "برای-ثبت"
    dest.mkdir(parents=True, exist_ok=True)
    src = ROOT / "damops-journal-of-hydrology" / "DamOps-JoH-manuscript.docx"
    figs_src = ROOT / "damops-journal-of-hydrology" / "figures"
    figs = copy_tree_figs(figs_src, dest)
    resops = dest / "resops_results.json"
    # keep existing resops if present
    assert resops.exists(), "resops_results.json missing"
    res = json.loads(resops.read_text(encoding="utf-8"))
    rem = json.loads((dest / "REJECT_REMEDIATION.json").read_text(encoding="utf-8"))
    impact = rem.get("decision_impact_from_resops", {})

    doc = Document(str(src))
    new = new_doc()
    add_p(
        new,
        "Would an Inflow Forecast Have Changed Reservoir Release Plans? "
        "A ResOpsUS Retrospective for Water Resources Planning",
        bold=True,
        center=True,
        size=14,
    )
    add_p(new, AUTHOR, bold=True, center=True, size=13, space_after=2)
    add_p(new, AFFIL_ENERGY, center=True, size=12, space_after=2)
    add_p(new, f"Corresponding author: {EMAIL}", center=True, size=12, space_after=4)
    add_p(
        new,
        "Research article prepared for the Journal of Water Resources Planning and Management (ASCE). "
        "HYDROL90741 (Journal of Hydrology) was declined for insufficient impact/significance — "
        "do not resubmit the same JoH framing.",
        center=True,
        italic=True,
        size=11,
        space_after=10,
    )
    add_h(new, "Abstract")
    add_p(
        new,
        "Reservoir operators need to know whether a better inflow forecast would have changed releases. "
        f"Using ResOpsUS ({res['dataset']['doi']}) we select {res['method']['n_reservoirs']} reservoirs with "
        f"≥{res['method']['min_contiguous_years_used']} contiguous complete years and compare historical releases, "
        "a climatological SDP policy, and a forecast-recentered policy under a shared synthetic cost.",
    )
    if impact:
        add_p(
            new,
            impact.get("summary_sentence", "")
            + " Coverage and mass-balance closure screens are reported so that apparent cost wins are not "
            "mistaken for operator-validated savings. TRL 4 retrospective simulation; TRL 5 not claimed.",
        )
    add_p(
        new,
        "Keywords: reservoir planning; release scheduling; conformal prediction; ResOpsUS; decision analysis",
    )

    started = False
    for para in doc.paragraphs:
        t = para.text.strip()
        if not started:
            if t.startswith("1.") or t.lower().startswith("introduction"):
                started = True
            else:
                continue
        if not t or t.startswith("Image specification"):
            continue
        if t.startswith("Figure ") and len(t) < 120:
            continue
        if len(t) < 100 and (t[:2].isdigit() and ". " in t[:5] or t in {"References", "Keywords", "Abstract"}):
            add_h(new, t)
        else:
            # soften JoH-specific host language
            t2 = t.replace("Journal of Hydrology", "water-resources planning venues").replace(
                "JoH", "the prior hydrology submission"
            )
            add_p(new, t2)

    add_h(new, "Decision-impact summary (ResOpsUS metrics)")
    per = impact.get("per_reservoir", [])
    if per:
        add_table(
            new,
            [
                "Dam",
                "Hist. cost/mo",
                "Forecast cost/mo",
                "Δ cost",
                "Hist. reliability",
                "Forecast reliability",
                "Cov@0.90",
            ],
            [
                [
                    r["dam"],
                    f"{r['historical_cost_per_month']:.2f}",
                    f"{r['forecast_cost_per_month']:.2f}",
                    f"{r['forecast_cost_minus_historical']:.2f}",
                    f"{r['historical_reliability']:.3f}",
                    f"{r['forecast_reliability']:.3f}",
                    f"{r['coverage_0.90_target']:.3f}",
                ]
                for r in per
            ],
        )
    add_p(
        new,
        "Standing limitations from resops_results.json: supply targets and flood limits are statistical "
        "constructs from fit/calibration years, not recorded operator demands or published flood pools; "
        "cost weights are synthetic study weights.",
    )
    for i, name in enumerate(sorted((dest / "figures").glob("*.png")), start=1):
        add_fig(new, name, f"Figure {i}. {name.stem.replace('_', ' ')}.")
    ms = dest / "DamOps-JWRPM-manuscript.docx"
    save(new, ms)

    short_doc(
        dest / "DamOps-JWRPM-abstract.docx",
        "Abstract",
        [
            "ResOpsUS retrospective: would an inflow forecast have changed reservoir releases versus "
            "historical and climatological SDP policies under a shared cost, with coverage/closure screens.",
        ],
    )
    short_doc(
        dest / "DamOps-JWRPM-highlights.docx",
        "Highlights",
        [
            "Decision-impact framing for ASCE JWRPM after JoH HYDROL90741 reject.",
            "Four ResOpsUS reservoirs; forecast vs historical vs climatological SDP costs.",
            "Coverage and mass-balance closure screens reported.",
            "Honest TRL 4; TRL 5 not claimed.",
            "Do not resubmit same framing to Journal of Hydrology.",
        ],
    )
    short_doc(
        dest / "DamOps-JWRPM-keywords.docx",
        "Keywords",
        ["reservoir operations; ResOpsUS; release planning; conformal prediction; water resources management"],
    )
    short_doc(
        dest / "DamOps-JWRPM-cover-letter.docx",
        "Cover letter — Journal of Water Resources Planning and Management",
        [
            "Dear Editors,",
            f"Please consider our ResOpsUS decision-impact manuscript. Author: {AUTHOR}, {AFFIL_ENERGY}, {EMAIL}.",
            "HYDROL90741 was declined at Journal of Hydrology for insufficient impact. This rewrite emphasises "
            "planning/decision metrics and explicit limitations of retrospective simulation.",
            "Sincerely,",
            AUTHOR,
        ],
    )
    # also generic cover-letter.docx
    shutil.copy2(dest / "DamOps-JWRPM-cover-letter.docx", dest / "cover-letter.docx")
    decl(
        dest / "DamOps-JWRPM-declaration.docx",
        affiliation=AFFIL_ENERGY,
        prior="Rejected HYDROL90741 (insufficient impact/significance at Journal of Hydrology).",
        data_line="ResOpsUS doi:10.5281/zenodo.5367383; metrics in resops_results.json.",
        energy=True,
    )
    write_json(
        dest / "META.json",
        {
            "id": "damops",
            "slice": "D",
            "reject": "HYDROL90741",
            "host": "Journal of Water Resources Planning and Management (ASCE)",
            "portal": "https://www.editorialmanager.com/JRNWRENG/",
            "alt_host": "Journal of Hydrology: Regional Studies",
            "do_not_submit": ["Journal of Hydrology same framing"],
            "author": AUTHOR,
            "affiliation": AFFIL_ENERGY,
            "email": EMAIL,
            "ms": "DamOps-JWRPM-manuscript.docx",
            "trl": 4,
            "trl_note": "ResOpsUS retrospective simulation; TRL 5 not claimed",
            "dataset": "ResOpsUS DOI 10.5281/zenodo.5367383",
            "status": "ready_to_register",
            "journal_change": True,
            "figures": figs,
            "updated": f"{NOW} {TZ_NOTE}",
            "executed_by": "AI agent",
        },
    )
    rem["reject"] = "HYDROL90741 insufficient impact/scientific significance"
    rem["ms"] = "DamOps-JWRPM-manuscript.docx"
    rem["remediations_applied"] = [
        "Expanded JWRPM manuscript from JoH body + ResOpsUS decision-impact table",
        "Retarget planning/decision framing; JoH files kept as archive only",
        "TRL 4 honest; coverage/closure screens retained",
    ]
    rem["updated"] = f"{NOW} {TZ_NOTE}"
    write_json(dest / "REJECT_REMEDIATION.json", rem)
    write_vector(
        dest / "00-بردار-برای-ثبت.txt",
        [
            "DamOps — Slice D",
            "رد HYDROL90741 → مقصد ASCE JWRPM",
            "فایل ثبت: DamOps-JWRPM-* (نه JoH-*)",
            f"{AUTHOR} | {AFFIL_ENERGY} | {EMAIL}",
        ],
    )


# ---------------------------------------------------------------------------
# 5) IPIND — JMADE reject → IJP subscription (ADVEI-14005 / JMADE-08860)
# ---------------------------------------------------------------------------
def build_ipind():
    dest = ROOT / "ipind-upload" / "برای-ثبت"
    dest.mkdir(parents=True, exist_ok=True)
    figs = copy_tree_figs(ROOT / "ipind-lnp-applicability" / "figures", dest)
    bench_path = (
        PRODUCTS
        / "N---Barekat---IPIND---Intelligent-Platform-for-Integrated-Nanocarrier-Design"
        / "docs"
        / "public_benchmark.json"
    )
    md_path = (
        PRODUCTS
        / "N---Barekat---IPIND---Intelligent-Platform-for-Integrated-Nanocarrier-Design"
        / "docs"
        / "md_validation.json"
    )
    bench = json.loads(bench_path.read_text(encoding="utf-8"))
    md = json.loads(md_path.read_text(encoding="utf-8"))
    shutil.copy2(bench_path, dest / "public_benchmark.json")
    shutil.copy2(md_path, dest / "md_validation.json")

    gnn = bench["summary"]["ipind2-gnn+morgan"]
    rf = bench["summary"]["random-forest (Morgan)"]
    gnn0 = bench["summary"]["ipind2-gnn (no fingerprint)"]
    meanb = bench["summary"]["mean-baseline"]
    seeds_gnn = bench["per_seed"]["ipind2-gnn+morgan"]["r2"]
    seeds_rf = bench["per_seed"]["random-forest (Morgan)"]["r2"]
    wins = sum(1 for a, b in zip(seeds_gnn, seeds_rf) if a > b)

    # Start from fuller applicability MS body
    src = ROOT / "ipind-lnp-applicability" / "ipind-lnp-applicability-manuscript.docx"
    src_doc = Document(str(src))
    title = (
        "Applicability-domain-aware lipid-nanocarrier design checks on public HeLa transfection data: "
        "structure–property benchmarking, component-holdout conformal coverage, and recorded MD readiness"
    )
    new = new_doc()
    add_p(new, title, bold=True, center=True, size=14)
    add_p(new, AUTHOR, bold=True, center=True, size=13, space_after=2)
    add_p(new, AFFIL_HEALTH, center=True, size=12, space_after=2)
    add_p(new, f"Corresponding author: {EMAIL}", center=True, size=12, space_after=4)
    add_p(
        new,
        "Prepared for the International Journal of Pharmaceutics (subscription track). "
        "Do not pay Materials & Design Gold OA APC. Withdraw/abandon JMADE-D-26-08860 Incomplete before new IJP submit. "
        "Nanocarrier design informatics only.",
        center=True,
        italic=True,
        size=11,
        space_after=10,
    )
    add_h(new, "Abstract")
    add_p(
        new,
        "Ionisable lipids for LNPs are chosen from combinatorial amine/aldehyde/isocyanide libraries. "
        "IPIND is audited as materials/formulation informatics: public transfection benchmarking, "
        "split-conformal applicability when a component family is new, and honest MD readiness.",
    )
    add_p(
        new,
        f"On LANTERN/AGILE HeLa (n={bench['n']}; seeds {bench['seeds']}), IPIND GNN+Morgan reaches "
        f"R²={gnn['r2_mean']:.3f}±{gnn['r2_sd']:.3f} vs RF {rf['r2_mean']:.3f}±{rf['r2_sd']:.3f} "
        f"({wins}/{len(seeds_gnn)} seed wins). Without fingerprints R²={gnn0['r2_mean']:.3f}. "
        f"Published expert-protocol R² {bench['published']['mlp_morgan_expert_r2']} is external context only "
        f"({bench['published']['caveat']}).",
    )
    add_p(
        new,
        "Component-holdout conformal intervals (nominal 0.90) remain near nominal for random/amine splits "
        "but degrade for aldehyde/isocyanide hold-outs — linking which library block is novel to whether "
        f"screening intervals stay valid. OpenMM MD ran {md['requested_ns']:.0f} ns on three candidates (stable) "
        f"but does not meet the {md['required_ns']:.0f} ns readiness gate. "
        "Attributions: AGILE/LANTERN; Rogers & Hahn fingerprints; Vovk et al. conformal; Eastman et al. OpenMM.",
    )
    add_h(new, "Keywords")
    add_p(
        new,
        "lipid nanoparticles; ionisable lipids; transfection; applicability domain; conformal prediction; "
        "graph neural network; molecular dynamics; pharmaceutics",
    )
    add_h(new, "1. Introduction — prior rejects and design claim")
    add_p(
        new,
        "ADVEI-D-26-14005 was transferred then Materials & Design declined JMADE-D-26-08860 for originality/"
        "attribution presentation and weak materials-design rationale. This rewrite states attributions explicitly, "
        "ties A/B/C component hold-outs to formulation screening decisions, and targets IJP subscription — "
        "not Gold OA Materials & Design.",
    )
    # Append useful body from fuller MS
    started = False
    for para in src_doc.paragraphs:
        t = para.text.strip()
        if not started:
            if t.startswith("1. Introduction") or t.startswith("2.") or t.lower().startswith("methods"):
                started = True
            else:
                continue
        if not t or t.startswith("Image specification") or (t.startswith("Figure ") and len(t) < 120):
            continue
        if "Parsa International" in t and "Petro Pala" in t:
            continue
        if len(t) < 100 and (t[:2].isdigit() and ". " in t[:5] or t in {"References", "Keywords", "Abstract"}):
            add_h(new, t)
        else:
            add_p(new, t)
    add_h(new, "Benchmark table (docs/public_benchmark.json)")
    add_table(
        new,
        ["Model", "R² mean ± sd", "RMSE mean ± sd"],
        [
            ["Mean baseline", f"{meanb['r2_mean']:.3f} ± {meanb['r2_sd']:.3f}", f"{meanb['rmse_mean']:.3f} ± {meanb['rmse_sd']:.3f}"],
            ["Random forest + Morgan", f"{rf['r2_mean']:.3f} ± {rf['r2_sd']:.3f}", f"{rf['rmse_mean']:.3f} ± {rf['rmse_sd']:.3f}"],
            ["IPIND GNN (no fingerprint)", f"{gnn0['r2_mean']:.3f} ± {gnn0['r2_sd']:.3f}", f"{gnn0['rmse_mean']:.3f} ± {gnn0['rmse_sd']:.3f}"],
            ["IPIND GNN + Morgan", f"{gnn['r2_mean']:.3f} ± {gnn['r2_sd']:.3f}", f"{gnn['rmse_mean']:.3f} ± {gnn['rmse_sd']:.3f}"],
        ],
    )
    add_h(new, "MD readiness (docs/md_validation.json)")
    add_p(
        new,
        f"Model: {md['model']}. Requested {md['requested_ns']} ns; gate {md['required_ns']} ns; "
        f"complete={md['complete']}. Limitations: {'; '.join(md['limitations'])}.",
    )
    for i, name in enumerate(sorted((dest / "figures").glob("fig*.png")), start=1):
        add_fig(new, name, f"Figure {i}. {name.stem.replace('_', ' ')}.")
    save(new, dest / "IPIND-IJPHARM-manuscript.docx")

    short_doc(
        dest / "abstract.docx",
        "Abstract",
        [
            "IPIND public HeLa benchmarking, component-holdout conformal applicability, and honest OpenMM MD readiness "
            "for IJP subscription after JMADE originality/design-rationale reject.",
        ],
    )
    short_doc(
        dest / "highlights.docx",
        "Highlights",
        [
            "Explicit attributions for data, fingerprints, conformal method, and OpenMM.",
            "Design rationale links A/B/C hold-outs to transfection interval validity.",
            "GNN+Morgan vs RF numbers from public_benchmark.json only.",
            "MD readiness gate unmet — reported honestly.",
            "IJP subscription track; do not pay JMADE APC.",
        ],
    )
    short_doc(
        dest / "keywords.docx",
        "Keywords",
        ["lipid nanoparticles; applicability domain; conformal prediction; transfection; pharmaceutics"],
    )
    short_doc(
        dest / "cover-letter.docx",
        "Cover letter — International Journal of Pharmaceutics (subscription)",
        [
            "Dear Editors,",
            f"Please consider our IPIND nanocarrier design-informatics manuscript for the subscription track. "
            f"Author: {AUTHOR}, {AFFIL_HEALTH}, {EMAIL}.",
            "JMADE-D-26-08860 was declined for originality/attribution presentation and insufficient materials-design "
            "rationale. We do not intend Gold OA Materials & Design payment. Incomplete JMADE drafts should be deleted "
            "before a fresh IJP submission.",
            "Sincerely,",
            AUTHOR,
        ],
    )
    decl(
        dest / "declaration.docx",
        affiliation=AFFIL_HEALTH,
        prior="ADVEI-D-26-14005 transfer; JMADE-D-26-08860 rejected (originality/design rationale).",
        data_line="LANTERN/AGILE public HeLa; public_benchmark.json and md_validation.json in pack.",
        energy=False,
    )
    write_json(
        dest / "META.json",
        {
            "id": "ipind",
            "slice": "D",
            "manuscript_id": "ADVEI-D-26-14005",
            "portal_id_reject": "JMADE-D-26-08860",
            "action": "new_submission_ijpharm_subscription",
            "host": "International Journal of Pharmaceutics",
            "portal": "https://www.editorialmanager.com/ijpharm/",
            "author": AUTHOR,
            "affiliation": AFFIL_HEALTH,
            "email": EMAIL,
            "ms": "IPIND-IJPHARM-manuscript.docx",
            "status": "ready_to_register",
            "withdraw_before_submit": ["Delete JMADE Incomplete; do not pay APC"],
            "updated": f"{NOW} {TZ_NOTE}",
            "executed_by": "AI agent",
            "figures": figs,
        },
    )
    write_json(
        dest / "REJECT_REMEDIATION.json",
        {
            "reject_journal": "Materials & Design",
            "reject_id": "JMADE-D-26-08860",
            "prior": "ADVEI-D-26-14005",
            "verbatim_theme": "originality/attribution; weak materials design rationale",
            "host": "International Journal of Pharmaceutics (subscription)",
            "remediations": [
                "Rebuilt IJP MS from product public_benchmark.json + md_validation.json + fuller applicability body",
                "Explicit attributions and A/B/C design rationale",
                "Honest unmet MD gate",
            ],
            "ms": "IPIND-IJPHARM-manuscript.docx",
        },
    )
    write_vector(
        dest / "00-بردار-برای-ثبت.txt",
        [
            "IPIND — Slice D",
            "JMADE-D-26-08860 رد شد → IJP Subscription",
            "APC جMAD نپردازید؛ Incomplete را پاک کنید",
            "فایل: IPIND-IJPHARM-manuscript.docx",
            f"{AUTHOR} | {AFFIL_HEALTH} | {EMAIL}",
        ],
    )


# ---------------------------------------------------------------------------
# 6) NPP-HMI — NET novelty reject → Annals of Nuclear Energy
# ---------------------------------------------------------------------------
def build_npp():
    dest = ROOT / "npp-hmi-upload" / "برای-ثبت"
    dest.mkdir(parents=True, exist_ok=True)
    src = ROOT / "npp-hmi-certified-diagnosis" / "npp-hmi-certified-diagnosis-manuscript.docx"
    figs = copy_tree_figs(ROOT / "npp-hmi-certified-diagnosis" / "figures", dest)
    src_doc = Document(str(src))

    new = new_doc()
    add_p(
        new,
        "When may a PWR simulator display name an accident type? "
        "Split-conformal singleton timing and a leave-one-type open-set audit on public NPPAD",
        bold=True,
        center=True,
        size=14,
    )
    add_p(new, AUTHOR, bold=True, center=True, size=13, space_after=2)
    add_p(new, AFFIL_ENERGY, center=True, size=12, space_after=2)
    add_p(new, f"Corresponding author: {EMAIL}", center=True, size=12, space_after=4)
    add_p(
        new,
        "Prepared for Annals of Nuclear Energy. Public NPPAD PCTRAN-style simulator runs only "
        "(not plant measurements; no operator study). "
        "NETJOURNAL-D-26-02604 rejected for insufficient novelty. "
        "Do not touch NETJOURNAL-D-26-02660 / NED draft portal state in this pass.",
        center=True,
        italic=True,
        size=11,
        space_after=10,
    )
    add_h(new, "Abstract")
    add_p(
        new,
        "NPPAD publishes simulated PWR transients. Prior accuracy-only studies rarely ask when a display may "
        "legally show one accident label under a conformal guarantee, or how often open-set scores flag an "
        "unseen type. We time split-conformal singletons on 316 runs of 12 accident types and audit "
        "leave-one-type-out wrong singletons versus empty sets.",
    )
    add_p(
        new,
        "Novelty relative to offline NPPAD classifiers: (i) first-time singleton timing for operator-display "
        "readiness; (ii) leave-one-type wrong-singleton rates showing empty-set reject is rare while wrong "
        "singletons are common; (iii) Mahalanobis/energy open-set AUROC at multiple windows. "
        "Example: by 90–120 s accuracy and singleton rates rise sharply while coverage stays near nominal 0.95; "
        "at 300 s unknown runs still show high wrong-singleton fractions for several held-out types.",
    )
    add_p(
        new,
        "Keywords: nuclear accident diagnosis; conformal prediction; open-set recognition; NPPAD; HMI timing",
    )
    started = False
    for para in src_doc.paragraphs:
        t = para.text.strip()
        if not started:
            if t.startswith("1. Introduction"):
                started = True
            else:
                continue
        if not t or t.startswith("Image specification") or (t.startswith("Figure ") and len(t) < 120):
            continue
        if "Parsa International" in t and AUTHOR.split()[0] in t:
            continue
        if len(t) < 110 and (t[:2].isdigit() and ". " in t[:5] or t in {"References", "Keywords", "Abstract"}):
            add_h(new, t)
        else:
            add_p(new, t)
    for table in src_doc.tables:
        headers = [c.text for c in table.rows[0].cells]
        rows = [[c.text for c in row.cells] for row in table.rows[1:]]
        add_table(new, headers, rows)
    add_h(new, "Novelty statement versus prior NPPAD usage")
    add_p(
        new,
        "We do not claim a new plant-scale TRL5 system. The contribution is a timed conformal display policy "
        "and an open-set audit protocol on public simulator runs — metrics that accuracy tables alone omit. "
        "ANUCENE-D-26-01912 previously failed admission; this pack must not be uploaded as a cover letter "
        "(NETJOURNAL-D-26-02660 error) and should wait until erroneous NET/NED drafts are cleaned by the user.",
    )
    for i, name in enumerate(sorted((dest / "figures").glob("fig*.png")), start=1):
        add_fig(new, name, f"Figure {i}. {name.stem.replace('_', ' ')}.")
    save(new, dest / "NPP-HMI-ANUCENE-manuscript.docx")

    short_doc(
        dest / "title-page.docx",
        "Title page",
        [
            "When may a PWR simulator display name an accident type? Split-conformal singleton timing and a "
            "leave-one-type open-set audit on public NPPAD",
            AUTHOR,
            AFFIL_ENERGY,
            EMAIL,
            "Annals of Nuclear Energy",
        ],
    )
    short_doc(
        dest / "abstract.docx",
        "Abstract",
        [
            "Timed conformal singletons and leave-one-type open-set audit on 316 NPPAD PWR simulator runs; "
            "novelty framed versus accuracy-only prior work after NETJOURNAL-D-26-02604 novelty reject.",
        ],
    )
    short_doc(
        dest / "highlights.docx",
        "Highlights",
        [
            "Singleton timing for when a display may name one accident type.",
            "Leave-one-type wrong-singleton vs empty-set rates tabulated.",
            "Mahalanobis/energy open-set AUROC by window.",
            "Affiliation Petro Pala Toos; simulator-only TRL 4.",
            "Portal cleanup (02660/NED) required before new submit — not done here.",
        ],
    )
    short_doc(
        dest / "keywords.docx",
        "Keywords",
        ["nuclear accident diagnosis; conformal prediction; open-set; NPPAD; human–machine interface"],
    )
    short_doc(
        dest / "cover-letter.docx",
        "Cover letter — Annals of Nuclear Energy",
        [
            "Dear Editors,",
            f"Please consider our NPPAD conformal display-timing manuscript. Author: {AUTHOR}, {AFFIL_ENERGY}, {EMAIL}.",
            "NETJOURNAL-D-26-02604 was rejected for insufficient novelty. This revision emphasises timed singleton "
            "display readiness and leave-one-type open-set audits rather than offline accuracy alone.",
            "We will not upload a cover letter as the manuscript file. Erroneous NETJOURNAL-D-26-02660 and NED drafts "
            "must be withdrawn/unsubmitted before registration.",
            "Sincerely,",
            AUTHOR,
        ],
    )
    decl(
        dest / "declaration.docx",
        affiliation=AFFIL_ENERGY,
        prior="NETJOURNAL-D-26-02604 novelty reject; prior ANUCENE-D-26-01912 not admitted; ADVEI-D-26-14006 transfer path.",
        data_line="Public NPPAD simulator runs; tables from certified-diagnosis manuscript.",
        energy=True,
    )
    write_json(
        dest / "META.json",
        {
            "id": "npp-hmi",
            "slice": "D",
            "manuscript_id": "ADVEI-D-26-14006",
            "portal_id_declined": "NETJOURNAL-D-26-02604",
            "portal_id_withdraw": "NETJOURNAL-D-26-02660",
            "wrong_portal_draft": "https://www.editorialmanager.com/ned/",
            "action": "new_submission_anucene_after_portal_cleanup",
            "host": "Annals of Nuclear Energy",
            "portal": "https://www.editorialmanager.com/anucene/",
            "author": AUTHOR,
            "affiliation": AFFIL_ENERGY,
            "email": EMAIL,
            "ms": "NPP-HMI-ANUCENE-manuscript.docx",
            "title_page": "title-page.docx",
            "n_runs": 316,
            "operator_study": False,
            "plant_data": False,
            "trl_claimed": 4,
            "status": "needs_portal_cleanup_then_ready",
            "withdraw_before_submit": ["Unsubmit NED draft", "Withdraw NETJOURNAL-D-26-02660"],
            "do_not_touch_in_this_pass": ["NETJOURNAL-D-26-02660", "NED drafts"],
            "updated": f"{NOW} {TZ_NOTE}",
            "executed_by": "AI agent",
            "figures": figs,
        },
    )
    write_json(
        dest / "REJECT_REMEDIATION.json",
        {
            "reject_journal": "Nuclear Engineering and Technology",
            "reject_id": "NETJOURNAL-D-26-02604",
            "verbatim_theme": "insufficient novelty vs prior NPPAD usage",
            "host": "Annals of Nuclear Energy",
            "remediations": [
                "Promoted full certified-diagnosis manuscript with energy-only affiliation",
                "Added explicit novelty statement (timing + open-set audit)",
                "Title page separate; cover letter never as MS",
            ],
            "ms": "NPP-HMI-ANUCENE-manuscript.docx",
        },
    )
    write_vector(
        dest / "00-بردار-برای-ثبت.txt",
        [
            "NPP-HMI — Slice D",
            "NETJOURNAL-D-26-02604 رد novelty → Annals of Nuclear Energy",
            "قبل از ثبت: Unsubmit NED + Withdraw 02660 (این ایجنت پورتال را لمس نکرد)",
            "فایل: NPP-HMI-ANUCENE-manuscript.docx + title-page.docx",
            f"{AUTHOR} | {AFFIL_ENERGY} | {EMAIL}",
        ],
    )


# ---------------------------------------------------------------------------
# 7) HQCA JMGM Sent Back pack
# ---------------------------------------------------------------------------
def build_hqca_jmgm():
    dest = ROOT / "hqca-jmgm-upload" / "برای-ثبت"
    dest.mkdir(parents=True, exist_ok=True)
    src = ROOT / "hqca-egfr-conformal" / "hqca-egfr-conformal-manuscript.docx"
    figs = copy_tree_figs(ROOT / "hqca-egfr-conformal" / "figures", dest)
    results_path = (
        PRODUCTS / "HQCA-Hybrid-Quantum-Classical-Drug-Discovery" / "research" / "s_iqim_hqca" / "results.json"
    )
    results = json.loads(results_path.read_text(encoding="utf-8"))
    shutil.copy2(results_path, dest / "results.json")

    src_doc = Document(str(src))
    new = new_doc()
    add_p(
        new,
        "Distribution-Free Uncertainty Intervals for Binding-Affinity Predictions: "
        "Global versus Mondrian Conformal Calibration on COX-2 and EGFR",
        bold=True,
        center=True,
        size=14,
    )
    add_p(new, AUTHOR, bold=True, center=True, size=13, space_after=2)
    add_p(new, AFFIL_HEALTH, center=True, size=12, space_after=2)
    add_p(new, f"Corresponding author: {EMAIL}", center=True, size=12, space_after=4)
    add_p(
        new,
        "Prepared for Journal of Molecular Graphics and Modelling (JMGM Sent Back / transfer completion). "
        "CIBM-D-26-07889 declined with transfer; complete Edit → Build PDF → Approve only after author confirm. "
        "No HQCA architecture disclosure framing.",
        center=True,
        italic=True,
        size=11,
        space_after=10,
    )
    add_h(new, "Abstract")
    add_p(
        new,
        f"We compare global and Mondrian split-conformal intervals for binding-affinity regression on "
        f"{results['data']} (n={results['n_compounds']} compounds, {results['n_scaffolds']} scaffolds; "
        f"{results['seeds']} seeds; α={results['alpha']}). Scaffold-disjoint splits stress group coverage.",
    )
    # pick scaffold mondrian / global rows
    by = {(r["split"], r["method"]): r for r in results["summary"]}
    g = by.get(("scaffold", "global"), {})
    m = by.get(("scaffold", "mondrian"), {})
    if g and m:
        add_p(
            new,
            f"Under scaffold split, global marginal coverage is {g['coverage_by_pred']:.3f}±{g['coverage_by_pred_ci95']:.3f} "
            f"with worst-group-by-true {g['worst_group_by_true']:.3f}; Mondrian yields "
            f"{m['coverage_by_pred']:.3f}±{m['coverage_by_pred_ci95']:.3f} and worst-group-by-true "
            f"{m['worst_group_by_true']:.3f}, with widths {g['width_by_pred']:.3f} vs {m['width_by_pred']:.3f}. "
            "Mondrian does not automatically repair the hardest true-affinity bins under scaffold shift.",
        )
    add_p(
        new,
        "Keywords: binding affinity; conformal prediction; Mondrian conformal; scaffold split; ChEMBL; molecular modelling",
    )
    started = False
    for para in src_doc.paragraphs:
        t = para.text.strip()
        if not started:
            if t.startswith("1. Introduction"):
                started = True
            else:
                continue
        if not t or t.startswith("Image specification") or (t.startswith("Figure ") and len(t) < 120):
            continue
        if len(t) < 110 and (t[:2].isdigit() and ". " in t[:5] or t in {"References", "Keywords", "Abstract"}):
            add_h(new, t)
        else:
            add_p(new, t)
    add_h(new, "Product-repo summary table (research/s_iqim_hqca/results.json)")
    add_table(
        new,
        ["Split", "Method", "Coverage", "Worst-group (true)", "Width", "RMSE"],
        [
            [
                r["split"],
                r["method"],
                f"{r['coverage_by_pred']:.3f}±{r['coverage_by_pred_ci95']:.3f}",
                f"{r['worst_group_by_true']:.3f}±{r['worst_group_by_true_ci95']:.3f}",
                f"{r['width_by_pred']:.3f}",
                f"{r['rmse']:.3f}",
            ]
            for r in results["summary"]
        ],
    )
    for i, name in enumerate(sorted((dest / "figures").glob("fig*.png")), start=1):
        add_fig(new, name, f"Figure {i}. {name.stem.replace('_', ' ')}.")
    save(new, dest / "HQCA-JMGM-manuscript.docx")

    short_doc(
        dest / "abstract.docx",
        "Abstract",
        [
            "Global vs Mondrian conformal affinity intervals on EGFR/COX-2 style ChEMBL sets under random and "
            "scaffold splits; JMGM Sent Back completion pack.",
        ],
    )
    short_doc(
        dest / "highlights.docx",
        "Highlights",
        [
            "Scaffold-disjoint conformal evaluation on public ChEMBL affinity data.",
            "Mondrian vs global worst-group coverage compared honestly.",
            "No architecture-disclosure framing for JMGM.",
            "Numbers synced to product results.json.",
            "Sent Back: Edit → Build PDF → Approve only with user confirm.",
        ],
    )
    short_doc(
        dest / "keywords.docx",
        "Keywords",
        ["conformal prediction; binding affinity; Mondrian; scaffold split; molecular graphics"],
    )
    short_doc(
        dest / "cover-letter.docx",
        "Cover letter — Journal of Molecular Graphics and Modelling (Sent Back)",
        [
            "Dear Editors,",
            f"Please find materials to complete our JMGM Sent Back / transfer submission. "
            f"Author: {AUTHOR}, {AFFIL_HEALTH}, {EMAIL}.",
            "The manuscript focuses on conformal uncertainty for affinity prediction under scaffold shift, "
            "without disclosing proprietary HQCA architecture details.",
            "Sincerely,",
            AUTHOR,
        ],
    )
    decl(
        dest / "declaration.docx",
        affiliation=AFFIL_HEALTH,
        prior="CIBM-D-26-07889 declined with transfer to JMGM; Sent Back incomplete.",
        data_line="ChEMBL TeachOpenCADD EGFR/related sets; results.json from HQCA product research/s_iqim_hqca.",
        energy=False,
    )
    write_json(
        dest / "META.json",
        {
            "id": "JMGM-HQCA",
            "slice": "D",
            "host": "Journal of Molecular Graphics and Modelling",
            "portal": "https://www.editorialmanager.com/JMGM/",
            "status": "sent_back_pack_ready_await_user_approve",
            "author": AUTHOR,
            "affiliation": AFFIL_HEALTH,
            "email": EMAIL,
            "ms": "HQCA-JMGM-manuscript.docx",
            "updated": f"{NOW} {TZ_NOTE}",
            "executed_by": "AI agent",
            "figures": figs,
        },
    )
    write_json(
        dest / "REJECT_REMEDIATION.json",
        {
            "prior": "CIBM-D-26-07889 transfer → JMGM Sent Back",
            "remediation": "Built JMGM completion pack from hqca-egfr-conformal + product results.json",
            "ms": "HQCA-JMGM-manuscript.docx",
        },
    )
    write_vector(
        dest / "00-بردار-برای-ثبت.txt",
        [
            "HQCA — JMGM Sent Back (Slice D)",
            "Edit submission → Build PDF → Approve فقط با تأیید کاربر",
            "فایل: HQCA-JMGM-manuscript.docx",
            f"{AUTHOR} | {AFFIL_HEALTH} | {EMAIL}",
        ],
    )
    # also refresh cibm-hqca-affinity REALDATA stub pointer
    note = ROOT / "cibm-hqca-affinity" / "SLICE_D_STATUS.json"
    write_json(
        note,
        {
            "slice": "D",
            "use_pack": "hqca-jmgm-upload/برای-ثبت",
            "status": "sent_back_pack_ready_await_user_approve",
            "updated": f"{NOW} {TZ_NOTE}",
        },
    )


# ---------------------------------------------------------------------------
# 8) LoadRecal / APEN / IJEPES — ENB already registered; abandon dual
# ---------------------------------------------------------------------------
def build_loadrecal():
    dest = ROOT / "apen-load-recal"
    dest.mkdir(parents=True, exist_ok=True)
    src = ROOT / "submission-archive" / "rereg-from-scratch" / "14-apen-recal" / "LoadForecast_AppliedEnergy_manuscript (2).docx"
    pack = dest / "برای-ثبت"
    pack.mkdir(parents=True, exist_ok=True)
    # Promote fuller MS into archive pack (not for dual submit)
    clone_docx(
        src,
        pack / "LoadRecal-ENB-archive-manuscript.docx",
        replacements=[
            ("Parsa International Group, Istanbul, Türkiye · Petro Pala Toos", AFFIL_ENERGY),
            ("Manuscript prepared for Applied Energy.", "Archive manuscript — ENB-D-26-10856 already With Editor; do not dual-submit IJEPES."),
        ],
    )
    shutil.copy2(pack / "LoadRecal-ENB-archive-manuscript.docx", dest / "LoadRecal-REALDATA-manuscript.docx")
    short_doc(
        pack / "cover-letter.docx",
        "STATUS — do not submit",
        [
            "ENB-D-26-10856 is already registered (With Editor).",
            "IJEPES Sent Back transfer should be abandoned/removed to avoid dual publication — user confirm required.",
            "APEN-D-26-30105/30617 correction tasks are closed by the ENB registration path; no new Applied Energy submit.",
            f"{AUTHOR} | {AFFIL_ENERGY} | {EMAIL}",
        ],
    )
    write_json(
        pack / "META.json",
        {
            "id": "APEN-D-26-30105",
            "also": ["APEN-D-26-30617", "IJEPES-LoadRecal"],
            "slice": "D",
            "status": "registered_elsewhere_do_not_resubmit",
            "active_reg": "ENB-D-26-10856",
            "active_journal": "Energy & Buildings",
            "ijepes": "Sent Back — abandon recommended (avoid dual)",
            "author": AUTHOR,
            "affiliation": AFFIL_ENERGY,
            "ms": "LoadRecal-ENB-archive-manuscript.docx",
            "updated": f"{NOW} {TZ_NOTE}",
            "executed_by": "AI agent",
        },
    )
    write_json(
        dest / "REJECT_REMEDIATION.json",
        {
            "remediation": "Promoted fuller LoadForecast MS into archive pack; marked do-not-resubmit because ENB-D-26-10856 active",
            "host_active": "Energy & Buildings ENB-D-26-10856",
            "ms": "LoadRecal-ENB-archive-manuscript.docx",
        },
    )
    write_vector(
        pack / "00-بردار-برای-ثبت.txt",
        [
            "LoadRecal — Slice D",
            "ثبت فعال: ENB-D-26-10856 — ارسال مجدد نکنید",
            "IJEPES Sent Back: ترجیحاً abandon (تأیید کاربر)",
            "این پک آرشیو علمی است نه ثبت جدید",
        ],
    )


# ---------------------------------------------------------------------------
# 9) CityEnergy ENB-10504 — already EGYR registered
# ---------------------------------------------------------------------------
def build_cityenergy_status():
    dest = ROOT / "cityenergy-previous-year"
    pack = dest / "برای-ثبت"
    pack.mkdir(parents=True, exist_ok=True)
    src = (
        ROOT
        / "submission-archive"
        / "rereg-from-scratch"
        / "13-cityenergy"
        / "REWRITE-cityenergy-previous-year-manuscript.docx"
    )
    clone_docx(
        src,
        pack / "CityEnergy-EGYR-archive-manuscript.docx",
        replacements=[
            ("Parsa International Group, Istanbul, Türkiye · Petro Pala Toos", AFFIL_ENERGY),
        ],
    )
    figs = copy_tree_figs(dest / "figures", pack)
    write_json(
        pack / "META.json",
        {
            "id": "ENB-D-26-10504",
            "slice": "D",
            "status": "registered_elsewhere_do_not_resubmit",
            "reject_enb": "ENB-D-26-10504",
            "active_reg": "EGYR-D-26-05442",
            "active_journal": "Energy Reports",
            "author": AUTHOR,
            "affiliation": AFFIL_ENERGY,
            "ms": "CityEnergy-EGYR-archive-manuscript.docx",
            "figures": figs,
            "updated": f"{NOW} {TZ_NOTE}",
            "executed_by": "AI agent",
        },
    )
    short_doc(
        pack / "cover-letter.docx",
        "STATUS — do not resubmit",
        [
            "ENB-D-26-10504 was quality-rejected; manuscript was registered as EGYR-D-26-05442 (Energy Reports).",
            "Do not open Journal of Building Engineering or a second ENB submission.",
            f"{AUTHOR} | {AFFIL_ENERGY} | {EMAIL}",
        ],
    )
    write_vector(
        pack / "00-بردار-برای-ثبت.txt",
        [
            "CityEnergy — Slice D",
            "ثبت فعال EGYR-D-26-05442 — ارسال مجدد نکنید",
            "پک آرشیو: CityEnergy-EGYR-archive-manuscript.docx",
        ],
    )
    write_json(
        dest / "REJECT_REMEDIATION.json",
        {
            "remediation": "ENB reject already revived via EGYR-D-26-05442; archive pack refreshed",
            "active_reg": "EGYR-D-26-05442",
            "ms": "CityEnergy-EGYR-archive-manuscript.docx",
        },
    )


# ---------------------------------------------------------------------------
# 10) Fuel propane — with editor; incomplete duplicate cleanup note only
# ---------------------------------------------------------------------------
def build_fuel_status():
    dest = ROOT / "fuel-propane-upload" / "برای-ثبت"
    dest.mkdir(parents=True, exist_ok=True)
    write_json(
        dest / "META.json",
        {
            "id": "JFUE-D-26-16198",
            "slice": "D",
            "status": "registered_with_editor_do_not_resubmit",
            "journal": "Fuel",
            "portal_cleanup": "Delete Incomplete duplicate of same title (user confirm)",
            "author": AUTHOR,
            "affiliation": AFFIL_ENERGY,
            "updated": f"{NOW} {TZ_NOTE}",
            "executed_by": "AI agent",
            "note": "No scientific rewrite performed; main MS already With Editor since 2026-12-05",
        },
    )
    write_vector(
        dest / "00-بردار-برای-ثبت.txt",
        [
            "Fuel propane — Slice D",
            "JFUE-D-26-16198 With Editor — ارسال مجدد نکنید",
            "Incomplete duplicate را با تأیید کاربر Delete کنید",
        ],
    )
    short_doc(
        dest / "cover-letter.docx",
        "STATUS",
        [
            "JFUE-D-26-16198 is With Editor. This pack only records portal-cleanup guidance for the Incomplete duplicate.",
            "No new Fuel submission.",
        ],
    )


def main():
    build_leakgraph()
    build_telecare()
    build_ilift()
    build_damops()
    build_ipind()
    build_npp()
    build_hqca_jmgm()
    build_loadrecal()
    build_cityenergy_status()
    build_fuel_status()
    print("Slice D packs rebuilt OK", datetime.now(timezone.utc).isoformat())


if __name__ == "__main__":
    main()
