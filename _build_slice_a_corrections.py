# -*- coding: utf-8 -*-
"""Slice A corrections (items 1–16): rebuild packs, fix stubs, retarget journals.

Executed by AI agent. No portal submit/withdraw. Numbers only from existing
PDF/manuscript/product evidence — no fabricated results.
"""
from __future__ import annotations

import json
import re
import shutil
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(__file__).resolve().parent
TEHRAN = ZoneInfo("Asia/Tehran")
NOW = datetime.now(TEHRAN).strftime("%Y-%m-%d %H:%M Asia/Tehran")

AUTHOR = "Mohammad Parsa Sohrabi"
EMAIL = "oil.ms.sohrabi@gmail.com"
AFFIL_HEALTH = "Parsa International Group, Istanbul, Turkey"
AFFIL_ENERGY = "Petro Pala Toos, Tehran, Iran"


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


def save(doc, path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(path)


def short_doc(path: Path, title: str, lines: list[str]):
    doc = new_doc()
    add_p(doc, title, bold=True, size=14)
    for line in lines:
        add_p(doc, line)
    save(doc, path)


def write_meta(path: Path, meta: dict):
    path.parent.mkdir(parents=True, exist_ok=True)
    meta = dict(meta)
    meta["updated"] = NOW
    meta["executed_by"] = "AI agent"
    path.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_vector(path: Path, lines: list[str]):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


def clean_pdf_body(text: str, start_marker: str) -> str:
    if start_marker in text:
        text = text.split(start_marker, 1)[1]
    # drop page markers and EM chrome
    text = re.sub(r"===== PAGE \d+ =====", "\n", text)
    text = re.sub(r"Click here to view linked References", "", text)
    text = re.sub(r"Powered by Editorial Manager.*", "", text)
    text = re.sub(r"Manuscript\s*", "", text)
    # collapse hyphenated line breaks
    text = re.sub(r"(\w)-\n(\w)", r"\1\2", text)
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def paragraphs_from_body(body: str) -> list[str]:
    chunks = []
    buf = []
    for raw in body.splitlines():
        line = raw.strip()
        if not line:
            if buf:
                chunks.append(" ".join(buf))
                buf = []
            continue
        # section-like headings kept as their own paragraph
        if re.match(r"^(\d+\.|[A-Z][A-Za-z].{0,80})$", line) and len(line.split()) <= 12:
            if buf:
                chunks.append(" ".join(buf))
                buf = []
            chunks.append(line)
            continue
        buf.append(line)
    if buf:
        chunks.append(" ".join(buf))
    # drop figure-only stubs without evidence images
    out = []
    for c in chunks:
        if re.match(r"^Figure \d+\.", c, re.I):
            out.append(c + " [figure omitted in Word rebuild; captions retained from rejected PDF]")
        else:
            out.append(c)
    return out


def build_ms_from_paras(
    path: Path,
    title: str,
    affiliation: str,
    abstract: str,
    keywords: str,
    paras: list[str],
    *,
    host_note: str,
    honesty: str,
):
    doc = new_doc()
    add_p(doc, title, bold=True, center=True, size=14)
    add_p(doc, AUTHOR, center=True)
    add_p(doc, affiliation, center=True, italic=True)
    add_p(doc, f"Corresponding author: {EMAIL}", center=True, size=11)
    add_p(doc, host_note, center=True, size=10, italic=True)
    add_h(doc, "Abstract")
    add_p(doc, abstract)
    add_p(doc, f"Keywords: {keywords}", italic=True, size=11)
    add_p(doc, honesty, italic=True, size=10)
    for para in paras:
        if re.match(r"^(\d+\.|References$|Abstract$|Keywords:)", para) or (
            len(para.split()) <= 10 and para[:1].isdigit()
        ):
            add_h(doc, para, level=1 if not para.startswith("2.") and not para.startswith("3.") else 2)
        elif re.match(r"^Figure \d+\.", para, re.I) or re.match(r"^Table \d+\.", para, re.I):
            add_p(doc, para, italic=True, size=11)
        else:
            add_p(doc, para)
    save(doc, path)


def pack_sidecars(
    dest: Path,
    *,
    title: str,
    host: str,
    abstract: str,
    highlights: list[str],
    cover_lines: list[str],
    keywords: str,
    affiliation: str,
):
    short_doc(dest / "abstract.docx", "Abstract", [title, "", abstract])
    short_doc(dest / "highlights.docx", "Highlights", highlights)
    short_doc(dest / "keywords.docx", "Keywords", [keywords])
    short_doc(
        dest / "declaration.docx",
        "Declarations",
        [
            f"Author: {AUTHOR}",
            f"Affiliation: {affiliation}",
            f"Email: {EMAIL}",
            "Competing interests: Sole author; no competing financial interests to declare beyond disclosed organizational affiliation.",
            "Funding: None.",
            "Ethics: See manuscript (synthetic or public de-identified data as stated).",
            "Data/code availability: As stated in the manuscript and product repository.",
            f"Target journal: {host}",
        ],
    )
    short_doc(dest / "cover-letter.docx", f"Cover letter — {host}", cover_lines)


# ---------------------------------------------------------------------------
# 3 ward-census
# ---------------------------------------------------------------------------
def rebuild_ward():
    dest = ROOT / "ward-census-upload" / "برای-ثبت"
    dest.mkdir(parents=True, exist_ok=True)
    pdf_txt = Path("/tmp/ward_pdf.txt").read_text(encoding="utf-8", errors="replace")
    abstract = (
        "General ward and intensive care bed shortages are a persistent operational problem. "
        "We present an open-source prototype (inno_medical_bedflow; numpy-only) that forecasts "
        "seven-day ward census from empirical length-of-stay survival and weekday admission rates, "
        "raises high-occupancy alerts, and produces an advisory discharge-candidate list constrained "
        "by a clinical-readiness flag. Synthetic admission/discharge records are generated with a "
        "fixed seed for reproducibility. Validation runs across three seeds under continuous integration. "
        "Results characterize the synthetic prototype only (TRL 4); they are not clinical or field claims."
    )
    body = clean_pdf_body(pdf_txt, "Full Manuscript")
    paras = paragraphs_from_body(body)
    # drop duplicate title if first para
    if paras and "Ward Census" in paras[0] and len(paras[0].split()) < 20:
        paras = paras[1:]
    ms = dest / "WardCensus-BMCHSR-manuscript.docx"
    build_ms_from_paras(
        ms,
        "A Data-Driven Seven-Day Ward Census Forecast and Discharge Candidate Recommender for Hospital Bed Capacity Management",
        AFFIL_HEALTH,
        abstract,
        "bed capacity forecasting; patient flow; length of stay; empirical survival; discharge planning; hospital operations",
        paras,
        host_note="Retarget after ADVEI-D-26-13653 (out of AEI scope) → BMC Health Services Research",
        honesty="Honest TRL: TRL 4 lab prototype on deterministic synthetic data only. No hospital HIS validation claimed.",
    )
    pack_sidecars(
        dest,
        title="A Data-Driven Seven-Day Ward Census Forecast and Discharge Candidate Recommender for Hospital Bed Capacity Management",
        host="BMC Health Services Research",
        abstract=abstract,
        highlights=[
            "Seven-day ward census forecast from empirical LOS survival + weekday admissions.",
            "Advisory discharge candidates gated by clinical-readiness flag (human-in-the-loop).",
            "Reproducible numpy-only prototype with three-seed CI on synthetic data (TRL 4).",
            "Prior AEI reject ADVEI-D-26-13653 — retargeted away from engineering informatics.",
        ],
        cover_lines=[
            f"Dear Editors of BMC Health Services Research,",
            "",
            f"Please consider the enclosed manuscript by {AUTHOR} ({AFFIL_HEALTH}; {EMAIL}).",
            "Prior submission ADVEI-D-26-13653 was declined as out of Advanced Engineering Informatics scope; Elsevier transfer offers should be declined unless intentionally accepted.",
            "This package retargets a health-services / hospital-operations host. The study is an honest TRL 4 synthetic prototype (inno_medical_bedflow): no fabricated clinical metrics and no claim of hospital deployment.",
            "The manuscript is original, not under consideration elsewhere, and I am willing to review for the journal.",
            "",
            "Sincerely,",
            AUTHOR,
            AFFIL_HEALTH,
            EMAIL,
        ],
        keywords="bed capacity; patient flow; length of stay; discharge planning; hospital operations",
        affiliation=AFFIL_HEALTH,
    )
    write_meta(
        dest / "META.json",
        {
            "author": AUTHOR,
            "affiliation": AFFIL_HEALTH,
            "email": EMAIL,
            "id": "ward-census-advei",
            "reject": "ADVEI-D-26-13653",
            "host": "BMC Health Services Research",
            "alt_hosts": [
                "Health Care Management Science",
                "Operations Research for Health Care",
            ],
            "portal": "https://www.editorialmanager.com/bmchess/",
            "ms": ms.name,
            "status": "ready_to_register",
            "trl": 4,
            "trl_note": "Synthetic deterministic corpus only; needs real HIS data for TRL5",
            "data": "synthetic_seeded",
            "pickup_queue": True,
            "portal_note": "Decline AEI transfer unless intentional",
            "note_fa": "پک کامل Word از PDF رد بازسازی شد؛ TRL4 مصنوعی صادقانه. Decline انتقال AEI.",
        },
    )
    write_vector(
        dest / "00-بردار-برای-ثبت.txt",
        [
            f"وضعیت {NOW}",
            "Ward census — برای ثبت",
            "رد: ADVEI-D-26-13653 (خارج از scope)",
            "مقصد: BMC Health Services Research",
            f"پوشه: {dest.relative_to(ROOT)}",
            f"manuscript: {ms.name}",
            "یادداشت: TRL4 مصنوعی؛ بدون HIS واقعی. Decline انتقال AEI.",
            "اجرا: AI agent",
        ],
    )
    (dest / "REJECT_REMEDIATION.json").write_text(
        json.dumps(
            {
                "reject": "ADVEI-D-26-13653",
                "reason": "Out of AEI scope",
                "actions": [
                    "Rebuilt full Word manuscript + sidecars from rejected PDF text",
                    "Corrected affiliation to Parsa International Group, Istanbul, Turkey",
                    "Retarget BMC Health Services Research with honest TRL4 synthetic framing",
                ],
                "remaining": "Real hospital admission/discharge data needed for TRL5",
                "updated": NOW,
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )


# ---------------------------------------------------------------------------
# 8 tumour
# ---------------------------------------------------------------------------
def rebuild_tumour():
    dest = ROOT / "tumour-upload" / "برای-ثبت"
    dest.mkdir(parents=True, exist_ok=True)
    pdf_txt = Path("/tmp/tumour_pdf.txt").read_text(encoding="utf-8", errors="replace")
    abstract = (
        "Tumour-type classifiers will meet cancers absent from training, and an uncertainty "
        "layer should refer such cases to a person. On public UCI pan-cancer RNA-Seq data "
        "(801 samples, five types), each type was withheld in turn and a logistic regression was "
        "fitted to the other four (20 random splits each; closed-set accuracy 0.998). At a 5% "
        "error level, class-conditional conformal prediction sets caught 37.9% of unseen colon "
        "and 51.6% of unseen kidney samples, while a matched-referral maximum-probability "
        "threshold caught 97.6% and 100.0%. A pooled conformal threshold detected at least "
        "99.9% of held-out samples for every type. Per-class coverage and detection of unseen "
        "types are distinct goals. These single-platform transcriptomic results are not a clinical validation."
    )
    # Prefer manuscript body starting at Abstract heading on later pages
    if "\nAbstract \n" in pdf_txt:
        body_src = pdf_txt.split("\nAbstract \n", 1)[1]
    else:
        body_src = pdf_txt
    body = clean_pdf_body("Abstract\n" + body_src, "Abstract")
    paras = paragraphs_from_body(body)
    ms = dest / "TumourConformal-BIB-manuscript.docx"
    build_ms_from_paras(
        ms,
        "Class-Conditional Conformal Sets Can Hide Unseen Tumour Types: A Leave-One-Type-Out Study on Pan-Cancer RNA-Seq",
        AFFIL_HEALTH,
        abstract,
        "conformal prediction; open-set recognition; out-of-distribution detection; selective classification; RNA-Seq; pan-cancer",
        paras,
        host_note="Retarget after ADVEI-D-26-14021 (out of AEI scope) → Briefings in Bioinformatics",
        honesty="Public UCI pan-cancer RNA-Seq only. Numbers unchanged from rejected PDF. Not a clinical validation (lab TRL).",
    )
    pack_sidecars(
        dest,
        title="Class-Conditional Conformal Sets Can Hide Unseen Tumour Types: A Leave-One-Type-Out Study on Pan-Cancer RNA-Seq",
        host="Briefings in Bioinformatics",
        abstract=abstract,
        highlights=[
            "Leave-one-type-out protocol on UCI pan-cancer RNA-Seq (801 samples, 5 types).",
            "Class-conditional conformal sets can miss unseen types despite promised coverage.",
            "Pooled novelty gates outperform class-conditional sets for unseen-type detection.",
            "Prior AEI reject ADVEI-D-26-14021 — retargeted to bioinformatics host.",
        ],
        cover_lines=[
            f"Dear Editors of Briefings in Bioinformatics,",
            "",
            f"Please consider the enclosed manuscript by {AUTHOR} ({AFFIL_HEALTH}; {EMAIL}).",
            "Prior submission ADVEI-D-26-14021 was declined as out of Advanced Engineering Informatics scope. Please decline AEI transfer offers unless intentionally accepted.",
            "All quantitative results are those already reported on public UCI pan-cancer RNA-Seq; no new metrics were invented for this retarget.",
            "The manuscript is original, not under consideration elsewhere, and I am willing to review for the journal.",
            "",
            "Sincerely,",
            AUTHOR,
            AFFIL_HEALTH,
            EMAIL,
        ],
        keywords="conformal prediction; open-set recognition; RNA-Seq; pan-cancer; selective classification",
        affiliation=AFFIL_HEALTH,
    )
    write_meta(
        dest / "META.json",
        {
            "author": AUTHOR,
            "affiliation": AFFIL_HEALTH,
            "email": EMAIL,
            "id": "tumour-conformal-advei",
            "reject": "ADVEI-D-26-14021",
            "host": "Briefings in Bioinformatics",
            "alt_hosts": ["Bioinformatics", "Computers in Biology and Medicine"],
            "portal": "https://mc.manuscriptcentral.com/bib/",
            "ms": ms.name,
            "status": "ready_to_register",
            "trl": 4,
            "dataset": "UCI pan-cancer RNA-Seq (801 samples)",
            "pickup_queue": True,
            "portal_note": "Decline AEI transfer unless intentional",
            "note_fa": "پک کامل از PDF رد بازسازی شد؛ اعداد UCI بدون جعل. Decline انتقال AEI.",
        },
    )
    write_vector(
        dest / "00-بردار-برای-ثبت.txt",
        [
            f"وضعیت {NOW}",
            "Tumour conformal — برای ثبت",
            "رد: ADVEI-D-26-14021",
            "مقصد: Briefings in Bioinformatics",
            f"پوشه: {dest.relative_to(ROOT)}",
            f"manuscript: {ms.name}",
            "یادداشت: اعداد عمومی UCI؛ Decline انتقال AEI.",
            "اجرا: AI agent",
        ],
    )
    (dest / "REJECT_REMEDIATION.json").write_text(
        json.dumps(
            {
                "reject": "ADVEI-D-26-14021",
                "reason": "Out of AEI scope",
                "actions": [
                    "Rebuilt full Word manuscript + sidecars from rejected PDF",
                    "Retarget Briefings in Bioinformatics",
                    "Kept UCI leave-one-type-out numbers unchanged",
                ],
                "remaining": "Optional: multi-omics extension; not required for registration",
                "updated": NOW,
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )


# ---------------------------------------------------------------------------
# 5 MEDIA author correction pack
# ---------------------------------------------------------------------------
def rebuild_media():
    dest = ROOT / "media-imagingqc-upload" / "برای-ثبت"
    dest.mkdir(parents=True, exist_ok=True)
    src_docx = ROOT / "فایل مقالات اصلاح شده" / "نسخه-ارسالی-الزویر" / "MEDIA-D-26-04616-author-corrected.docx"
    src_pdf = ROOT / "فایل مقالات اصلاح شده" / "نسخه-ارسالی-الزویر" / "MEDIA-D-26-04616.pdf"
    ms_name = "MEDIA-D-26-04616-author-corrected.docx"
    if src_docx.exists():
        shutil.copy2(src_docx, dest / ms_name)
    if src_pdf.exists():
        shutil.copy2(src_pdf, dest / "MEDIA-D-26-04616.pdf")
    abstract = (
        "Open-source numpy-only imaging QC and suspicious-lesion triage worklist for chest "
        "radiography and fracture screening (inno_medical_imaging_qc). Synthetic deterministic "
        "validation only (TRL 4). Same-log author-name/affiliation correction for MEDIA-D-26-04616."
    )
    pack_sidecars(
        dest,
        title="A Numpy-Based Image Quality Control and Suspicious-Lesion Triage Worklist for Chest Radiography and Fracture Screening in Underserved Settings",
        host="Medical Image Analysis",
        abstract=abstract,
        highlights=[
            "Author/affiliation correction pack for same log MEDIA-D-26-04616.",
            "Affiliation fixed to Parsa International Group, Istanbul, Turkey.",
            "Synthetic TRL4 prototype — not a clinical performance claim.",
        ],
        cover_lines=[
            "Dear Editors of Medical Image Analysis,",
            "",
            f"Regarding MEDIA-D-26-04616: please find the corrected manuscript Word file with corrected author name presentation and affiliation ({AFFIL_HEALTH}).",
            "This is an author-correction / same-log replacement package. Do not create a new manuscript number.",
            "",
            "Sincerely,",
            AUTHOR,
            AFFIL_HEALTH,
            EMAIL,
        ],
        keywords="chest radiography; image quality control; worklist triage; underserved radiology",
        affiliation=AFFIL_HEALTH,
    )
    write_meta(
        dest / "META.json",
        {
            "author": AUTHOR,
            "affiliation": AFFIL_HEALTH,
            "email": EMAIL,
            "id": "MEDIA-D-26-04616",
            "host": "Medical Image Analysis",
            "portal": "https://www.editorialmanager.com/media/",
            "ms": ms_name,
            "status": "ready_to_register",
            "action": "same_log_author_correction_upload_if_requested",
            "trl": 4,
            "note_fa": "اصلاح نام/affiliation همان لاگ؛ ثبت جدید نسازید.",
        },
    )
    write_vector(
        dest / "00-بردار-برای-ثبت.txt",
        [
            f"وضعیت {NOW}",
            "MEDIA-D-26-04616 — اصلاح نویسنده (همان لاگ)",
            "مقصد: Medical Image Analysis",
            f"پوشه: {dest.relative_to(ROOT)}",
            f"manuscript: {ms_name}",
            "یادداشت: فقط در صورت درخواست پورتال آپلود کنید؛ MS جدید نسازید.",
            "اجرا: AI agent",
        ],
    )


# ---------------------------------------------------------------------------
# 10 CISESI CalDrift replace blank PDF
# ---------------------------------------------------------------------------
def rebuild_cisesi():
    dest = ROOT / "cisesi-caldrift-upload" / "برای-ثبت"
    dest.mkdir(parents=True, exist_ok=True)
    sources = [
        ROOT / "فایل مقالات اصلاح شده" / "نسخه-ارسالی-الزویر" / "CISESI-2026-12-0189-CalDrift.docx",
        ROOT / "فایل مقالات اصلاح شده" / "نسخه-ارسالی-الزویر" / "CISESI-2026-12-0189-CalDrift.pdf",
        ROOT / "submission-archive" / "portal-ready" / "CISESI-2026-12-0189-CalDrift.docx",
        ROOT / "submission-archive" / "portal-ready" / "CISESI-2026-12-0189-CalDrift.pdf",
    ]
    for src in sources:
        if src.exists():
            shutil.copy2(src, dest / src.name)
    pack_sidecars(
        dest,
        title="CalDrift: qubit T1 drift forecasting with conformal bounds on public IBM calibration history",
        host="Computing in Science and Engineering (IEEE)",
        abstract=(
            "Same-log replacement package for CISESI-2026-12-0189 after blank-PDF return. "
            "Use the corrected PDF/DOCX under the existing manuscript number; do not open a new submission."
        ),
        highlights=[
            "Replace blank PDF under existing CISESI-2026-12-0189 log.",
            "Do not create a second manuscript number.",
        ],
        cover_lines=[
            "Dear Editors / IEEE CiSE staff,",
            "",
            "Please replace the blank PDF previously uploaded for CISESI-2026-12-0189 with the corrected CalDrift PDF enclosed. Keep the same manuscript number.",
            "",
            "Sincerely,",
            AUTHOR,
            AFFIL_ENERGY,
            EMAIL,
        ],
        keywords="quantum computing; calibration drift; conformal prediction; IBM devices",
        affiliation=AFFIL_ENERGY,
    )
    write_meta(
        dest / "META.json",
        {
            "author": AUTHOR,
            "affiliation": AFFIL_ENERGY,
            "email": EMAIL,
            "id": "CISESI-2026-12-0189",
            "host": "Computing in Science and Engineering (IEEE)",
            "portal": "https://mc.manuscriptcentral.com/cs-ieee",
            "ms": "CISESI-2026-12-0189-CalDrift.docx",
            "pdf": "CISESI-2026-12-0189-CalDrift.pdf",
            "status": "ready_to_register",
            "action": "replace_blank_pdf_same_log",
            "note_fa": "جایگزینی PDF خالی روی همان لاگ؛ سابمیشن جدید نسازید.",
        },
    )
    write_vector(
        dest / "00-بردار-برای-ثبت.txt",
        [
            f"وضعیت {NOW}",
            "CISESI-2026-12-0189 CalDrift — جایگزینی PDF خالی",
            "مقصد: IEEE Computing in Science and Engineering",
            f"پوشه: {dest.relative_to(ROOT)}",
            "یادداشت: همان شماره CISESI؛ سابمیشن دوم ممنوع.",
            "اجرا: AI agent",
        ],
    )


# ---------------------------------------------------------------------------
# 12 HVAC ENB-10731 → BSERT
# ---------------------------------------------------------------------------
def rebuild_hvac():
    dest = ROOT / "hvac-bsert-upload" / "برای-ثبت"
    dest.mkdir(parents=True, exist_ok=True)
    full = ROOT / "hvac-opening-hours" / "hvac-opening-hours-manuscript.docx"
    short = ROOT / "hvac-opening-hours" / "21-hvac-bsert-REALDATA-manuscript.docx"
    # Prefer full manuscript; retitle cover for BSERT after ENB rejects
    ms_name = "HVAC-BSERT-manuscript.docx"
    if full.exists():
        shutil.copy2(full, dest / ms_name)
    elif short.exists():
        shutil.copy2(short, dest / ms_name)
    for name in [
        "21-hvac-bsert-abstract.docx",
        "21-hvac-bsert-cover-letter.docx",
        "21-hvac-bsert-declaration.docx",
        "21-hvac-bsert-highlights.docx",
    ]:
        src = ROOT / "hvac-opening-hours" / name
        if src.exists():
            shutil.copy2(src, dest / name.replace("21-hvac-bsert-", ""))
    # Overwrite cover with post-reject letter (ENB-10731/10852 rejected)
    short_doc(
        dest / "cover-letter.docx",
        "Cover letter — Building Services Engineering Research & Technology",
        [
            "Dear Editors of Building Services Engineering Research & Technology,",
            "",
            f"Please consider the enclosed measured HVAC study by {AUTHOR} ({AFFIL_ENERGY}; {EMAIL}).",
            "Energy & Buildings submissions ENB-D-26-10731 and ENB-D-26-10852 of this work are Completed-Reject on the portal. This package retargets BSERT as a building-services measurement study (not a new controller).",
            "Figures and numbers come from the open Fornes smart-switch HVAC dataset already in hvac-opening-hours/; no realised saving from a control action is claimed.",
            "The manuscript is original and not under consideration elsewhere.",
            "",
            "Sincerely,",
            AUTHOR,
            AFFIL_ENERGY,
            EMAIL,
        ],
    )
    write_meta(
        dest / "META.json",
        {
            "author": AUTHOR,
            "affiliation": AFFIL_ENERGY,
            "email": EMAIL,
            "id": "ENB-D-26-10731",
            "also_rejects": ["ENB-D-26-10852", "ENB-D-26-10658"],
            "reject": "ENB Completed-Reject (HVAC opening-hours family)",
            "host": "Building Services Engineering Research & Technology",
            "portal": "https://mc.manuscriptcentral.com/bsert",
            "ms": ms_name,
            "status": "ready_to_register",
            "product": "hvac-opening-hours",
            "trl_note": "Measured public building data; no control action applied",
            "note_fa": "ENB-10731/10852 رد شده‌اند — به ENB برنگردید؛ پک BSERT آماده است.",
        },
    )
    write_vector(
        dest / "00-بردار-برای-ثبت.txt",
        [
            f"وضعیت {NOW}",
            "HVAC opening-hours — برای ثبت BSERT",
            "رد: ENB-D-26-10731 / ENB-D-26-10852",
            "مقصد: Building Services Engineering Research & Technology",
            f"پوشه: {dest.relative_to(ROOT)}",
            f"manuscript: {ms_name}",
            "اجرا: AI agent",
        ],
    )
    (dest / "REJECT_REMEDIATION.json").write_text(
        json.dumps(
            {
                "rejects": ["ENB-D-26-10731", "ENB-D-26-10852"],
                "actions": [
                    "Retarget BSERT after portal-verified ENB rejects",
                    "Pack full measured manuscript from hvac-opening-hours",
                    "Remove obsolete dual-submit warning against still-active ENB file",
                ],
                "updated": NOW,
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )


# ---------------------------------------------------------------------------
# 13 NOx ENB-10855 → Fuel
# ---------------------------------------------------------------------------
def rebuild_nox():
    dest = ROOT / "gasturbine-fuel-upload" / "برای-ثبت"
    dest.mkdir(parents=True, exist_ok=True)
    full = ROOT / "gas-turbine-adaptive-conformal" / "gas-turbine-adaptive-conformal-manuscript.docx"
    realdata = ROOT / "فایل مقالات اصلاح شده" / "GasTurbine-ACI-REALDATA-manuscript.docx"
    ms_name = "GasTurbine-ACI-Fuel-manuscript.docx"
    if full.exists():
        # Rebuild with energy affiliation (Petro Pala Toos)
        d = Document(str(full))
        # write a thin wrapper doc copying paragraphs with corrected affiliation line
        out = new_doc()
        add_p(
            out,
            "Keeping Emission Prediction Intervals Valid under Drift: Adaptive Conformal Inference on Five Years of Hourly Gas-Turbine Data",
            bold=True,
            center=True,
            size=14,
        )
        add_p(out, AUTHOR, center=True)
        add_p(out, AFFIL_ENERGY, center=True, italic=True)
        add_p(out, f"Corresponding author: {EMAIL}", center=True, size=11)
        add_p(
            out,
            "Retarget after ENB-D-26-10855 Completed-Reject → Fuel (Elsevier). Do not dual-submit Measurement Incomplete drafts of the same title.",
            center=True,
            size=10,
            italic=True,
        )
        started = False
        for p in d.paragraphs:
            t = p.text.strip()
            if not t:
                continue
            if not started:
                if t.lower().startswith("abstract"):
                    started = True
                    add_h(out, "Abstract")
                continue
            if t.lower() == "abstract":
                add_h(out, "Abstract")
            elif re.match(r"^\d+\.|^Keywords:|^Figure |^Table |^References", t):
                add_h(out, t) if not t.startswith("Figure") and not t.startswith("Table") and not t.startswith("Keywords") else add_p(out, t, italic=("Figure" in t or "Table" in t or t.startswith("Keywords")))
            else:
                add_p(out, t)
        # copy figures if present
        fig_src = ROOT / "gas-turbine-adaptive-conformal" / "figures"
        if fig_src.exists():
            fig_dest = dest / "figures"
            fig_dest.mkdir(exist_ok=True)
            for f in fig_src.glob("*.png"):
                shutil.copy2(f, fig_dest / f.name)
                shutil.copy2(f, dest / f.name)
        save(out, dest / ms_name)
    elif realdata.exists():
        shutil.copy2(realdata, dest / ms_name)
    short_doc(
        dest / "abstract.docx",
        "Abstract",
        [
            "Adaptive conformal inference restores NOx/CO prediction-interval coverage under chronological drift on the public UCI gas-turbine dataset (36,733 hourly records, 2011–2015). Fixed split-conformal coverage collapses; ACI restores nominal 90% coverage at wider intervals. One turbine, one site; not a certified PEMS."
        ],
    )
    short_doc(
        dest / "highlights.docx",
        "Highlights",
        [
            "Chronological UCI gas-turbine NOx/CO conformal audit (2011–2015).",
            "Fixed conformal coverage fails under drift; ACI restores ~0.90 coverage.",
            "Honest single-site PEMS monitoring study; Fuel retarget after ENB-D-26-10855.",
        ],
    )
    short_doc(
        dest / "cover-letter.docx",
        "Cover letter — Fuel",
        [
            "Dear Editors of Fuel,",
            "",
            f"Please consider the enclosed PEMS/measurement manuscript by {AUTHOR} ({AFFIL_ENERGY}; {EMAIL}).",
            "Energy & Buildings ENB-D-26-10855 is Completed-Reject. This package retargets Fuel as an applied gas-turbine emissions soft-sensor / interval-reliability study on public UCI data.",
            "Please also note incomplete Measurement drafts of related titles should not create a dual submission; keep one host.",
            "Numbers are from the existing gas-turbine-adaptive-conformal analysis; no fabricated coverage figures.",
            "",
            "Sincerely,",
            AUTHOR,
            AFFIL_ENERGY,
            EMAIL,
        ],
    )
    short_doc(
        dest / "declaration.docx",
        "Declarations",
        [
            f"Author: {AUTHOR}",
            f"Affiliation: {AFFIL_ENERGY}",
            f"Email: {EMAIL}",
            "Funding: None.",
            "Competing interests: None beyond disclosed affiliation.",
            "Data: UCI Gas Turbine CO and NOx Emission Data Set.",
        ],
    )
    write_meta(
        dest / "META.json",
        {
            "author": AUTHOR,
            "affiliation": AFFIL_ENERGY,
            "email": EMAIL,
            "id": "ENB-D-26-10855",
            "reject": "ENB-D-26-10855 Completed-Reject",
            "host": "Fuel",
            "alt_hosts": ["Measurement", "Applied Energy"],
            "portal": "https://www.editorialmanager.com/jfue/",
            "ms": ms_name,
            "status": "ready_to_register",
            "product": "gas-turbine-adaptive-conformal",
            "do_not_dual": ["Measurement Incomplete drafts of same NOx title"],
            "note_fa": "ENB-10855 رد — مقصد Fuel؛ Incompleteهای Measurement را تمیز کنید و دوتایی نفرستید.",
        },
    )
    write_vector(
        dest / "00-بردار-برای-ثبت.txt",
        [
            f"وضعیت {NOW}",
            "Gas-turbine ACI NOx — برای ثبت Fuel",
            "رد: ENB-D-26-10855",
            "مقصد: Fuel",
            f"پوشه: {dest.relative_to(ROOT)}",
            f"manuscript: {ms_name}",
            "اجرا: AI agent",
        ],
    )


# ---------------------------------------------------------------------------
# 4 persian cover rewrite
# ---------------------------------------------------------------------------
def fix_persian():
    dest = ROOT / "persian-discharge-upload" / "برای-ثبت"
    short_doc(
        dest / "cover-letter.docx",
        "Cover letter — International Journal of Medical Informatics",
        [
            "Dear Editors of the International Journal of Medical Informatics,",
            "",
            f"Please consider the enclosed clinical NLP manuscript by {AUTHOR} ({AFFIL_HEALTH}; {EMAIL}).",
            "Prior submission JBI-26-4453 was declined as outside the scientific scope of the Journal of Biomedical Informatics. This package retargets IJMI as a clinical-informatics / language-resource contribution for Persian discharge summaries.",
            "No fabricated corpus metrics were added for this retarget.",
            "The manuscript is original and not under consideration elsewhere.",
            "",
            "Sincerely,",
            AUTHOR,
            AFFIL_HEALTH,
            EMAIL,
        ],
    )
    short_doc(
        dest / "abstract.docx",
        "Abstract",
        [
            "A lightweight clinical NLP pipeline for Persian-language discharge summaries, retargeted to International Journal of Medical Informatics after JBI-26-4453 scope rejection. See manuscript for methods, evaluation, and limitations."
        ],
    )
    meta_path = dest / "META.json"
    meta = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.exists() else {}
    meta.update(
        {
            "status": "ready_to_register",
            "host": "International Journal of Medical Informatics",
            "portal": "https://www.editorialmanager.com/ijmedinf/",
            "ms": "Persian-Discharge-IJMI-manuscript.docx",
            "affiliation": AFFIL_HEALTH,
            "author": AUTHOR,
            "email": EMAIL,
            "reject": "JBI-26-4453",
            "note_fa": "کاور/چکیده خطاب IJMI بازنویسی شد؛ آماده ثبت.",
            "updated": NOW,
            "executed_by": "AI agent",
        }
    )
    write_meta(meta_path, meta)
    write_vector(
        dest / "00-بردار-برای-ثبت.txt",
        [
            f"وضعیت {NOW}",
            "Persian discharge NLP — برای ثبت",
            "رد: JBI-26-4453 (خارج از scope)",
            "مقصد: International Journal of Medical Informatics",
            f"پوشه: {dest.relative_to(ROOT)}",
            "manuscript: Persian-Discharge-IJMI-manuscript.docx",
            "اجرا: AI agent",
        ],
    )


# ---------------------------------------------------------------------------
# 6 barekat BMC Genomics polish
# ---------------------------------------------------------------------------
def fix_barekat():
    dest = ROOT / "barekat-genomics-upload" / "برای-ثبت"
    short_doc(
        dest / "cover-letter.docx",
        "Cover letter — BMC Genomics",
        [
            "Dear Editors of BMC Genomics,",
            "",
            f"Please consider the enclosed genomics / pharmacogenomics platform manuscript by {AUTHOR} ({AFFIL_HEALTH}; {EMAIL}).",
            "Cell Reports Methods CR-METHODS-D-26-00833 was declined for insufficient conceptual advance and quantitative benchmarking. This package retargets BMC Genomics and retains only validation evidence already present in validation_metrics.json / the manuscript — no invented metrics.",
            "Further methods benchmarking remains desirable for a stronger TRL5 claim; the enclosed pack is registration-ready with honest current evidence.",
            "The manuscript is original and not under consideration elsewhere.",
            "",
            "Sincerely,",
            AUTHOR,
            AFFIL_HEALTH,
            EMAIL,
        ],
    )
    short_doc(
        dest / "abstract.docx",
        "Abstract",
        [
            "barekat-Genomics integrated genomic and pharmacogenomic analysis platform manuscript retargeted to BMC Genomics after CR-METHODS-D-26-00833. See manuscript and validation_metrics.json for quantitative evidence; no new metrics invented for this pack."
        ],
    )
    short_doc(
        dest / "highlights.docx",
        "Highlights",
        [
            "Retarget BMC Genomics after Cell Reports Methods reject.",
            "Uses only existing validation_metrics.json evidence.",
            "Honest methods/benchmarking gap noted for future TRL5 upgrade.",
        ],
    )
    meta = {
        "author": AUTHOR,
        "affiliation": AFFIL_HEALTH,
        "email": EMAIL,
        "id": "barekat-crmethods",
        "reject": "CR-METHODS-D-26-00833",
        "host": "BMC Genomics",
        "alt_hosts": ["NAR Genomics and Bioinformatics", "GigaScience"],
        "portal": "https://www.editorialmanager.com/bmcgeno/",
        "ms": "barekat-Genomics-BMCGenomics-manuscript.docx",
        "status": "ready_to_register",
        "trl_note": "Existing validation only; deeper held-out benchmarks still desirable",
        "pickup_queue": True,
        "note_fa": "نامه BMC Genomics؛ شواهد موجود. ارتقای بنچمارک اختیاری برای TRL5 قوی‌تر.",
    }
    write_meta(dest / "META.json", meta)
    write_vector(
        dest / "00-بردار-برای-ثبت.txt",
        [
            f"وضعیت {NOW}",
            "barekat-Genomics — برای ثبت BMC Genomics",
            "رد: CR-METHODS-D-26-00833",
            "مقصد: BMC Genomics",
            f"پوشه: {dest.relative_to(ROOT)}",
            "manuscript: barekat-Genomics-BMCGenomics-manuscript.docx",
            "اجرا: AI agent",
        ],
    )


# ---------------------------------------------------------------------------
# 9 gridguard strengthen note (pack already IEEE Access)
# ---------------------------------------------------------------------------
def fix_gridguard():
    dest = ROOT / "gridguard-upload" / "برای-ثبت"
    meta_path = dest / "META.json"
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    meta.update(
        {
            "status": "ready_to_register",
            "technical_upgrade_slice_a": [
                "Kept IEEE Access decision-support framing",
                "Reconfirmed honest TRL5-simulator / not field PMU claim",
                "Do not resubmit EPSR or AEI same framing; Decline AEI transfers",
            ],
            "product_repo_note": "articles-GridGuard shallow clone empty of results; pack numbers from existing mature pack/results already in manuscript",
        }
    )
    write_meta(meta_path, meta)
    write_vector(
        dest / "00-بردار-برای-ثبت.txt",
        [
            f"وضعیت {NOW}",
            "GridGuard — برای ثبت IEEE Access",
            "رد: ADVEI + EPSR-D-26-12747",
            "مقصد: IEEE Access (alt: EPCS / IJEPES)",
            f"پوشه: {dest.relative_to(ROOT)}",
            "manuscript: GridGuard-IEEEAccess-manuscript.docx",
            "یادداشت: Decline انتقال AEI؛ به EPSR/AEI برنگردید.",
            "اجرا: AI agent",
        ],
    )
    short_doc(
        dest / "cover-letter.docx",
        "Cover letter — IEEE Access",
        [
            "To the Editor, IEEE Access",
            f"From: {AUTHOR}, {AFFIL_ENERGY}",
            f"Email: {EMAIL}",
            "",
            "Manuscript title: Class-Conditional Reliability of Conformal Abstention for Power-Grid Stability Screening under Covariate Shift",
            "",
            "Please consider the enclosed manuscript for IEEE Access. Prior AEI and EPSR-D-26-12747 declines remain; numbers are unchanged from the public UCI Electrical Grid Stability Simulated Data analysis. Contribution is an auditable engineering decision-support comparison under controlled covariate shift — not a field PMU/SCADA deployment claim.",
            "I will not resubmit the same study to EPSR or Advanced Engineering Informatics. Please decline open AEI transfer reminders.",
            "",
            "Sincerely,",
            AUTHOR,
            AFFIL_ENERGY,
            EMAIL,
        ],
    )


# ---------------------------------------------------------------------------
# 15 DamOps JWRPM refresh
# ---------------------------------------------------------------------------
def fix_damops():
    dest = ROOT / "damops-upload" / "برای-ثبت"
    meta = json.loads((dest / "META.json").read_text(encoding="utf-8"))
    meta.update(
        {
            "status": "ready_to_register",
            "reject": "HYDROL90741 / ADVEI-D-26-13719 family",
            "slice_a_note": "Confirmed JWRPM pack sidecars present; do not resubmit JoH same framing",
        }
    )
    write_meta(dest / "META.json", meta)
    write_vector(
        dest / "00-بردار-برای-ثبت.txt",
        [
            f"وضعیت {NOW}",
            "DamOps — برای ثبت JWRPM (ASCE)",
            "رد: HYDROL90741 (insufficient impact); prior ADVEI-D-26-13719",
            "مقصد: Journal of Water Resources Planning and Management",
            "پورتال: https://www.editorialmanager.com/JRNWRENG/",
            f"پوشه: {dest.relative_to(ROOT)}",
            "manuscript: DamOps-JWRPM-manuscript.docx",
            "یادداشت: فایل‌های JoH-* فقط آرشیو.",
            "اجرا: AI agent",
        ],
    )


# ---------------------------------------------------------------------------
# Already-registered / portal-blocked documentation packs
# ---------------------------------------------------------------------------
def mark_registered_hydrogate():
    dest = ROOT / "hydrogate-streamflow-gating"
    write_meta(
        dest / "META-SLICE-A.json",
        {
            "id": "hydrology-4687792",
            "mdpi_reject": "HYDROLOGY-4687792",
            "remediated_registration": "HYDROL90703",
            "host": "Journal of Hydrology",
            "status": "registered_do_not_resubmit",
            "ms_candidates": [
                "HydroGate-JoH-REALDATA-manuscript.docx",
                "HydroGate-JoH-from-scratch-manuscript.docx",
            ],
            "product_repo": "parsasohrab1/articles-hydrogate-streamflow",
            "note_fa": "رد MDPI Hydrology قبلاً با HYDROL90703 در JoH پوشش داده شده؛ ثبت مجدد نکنید.",
            "technical_note": "Negative-result USGS multi-gauge gating benchmark; TRL honesty in product docs/TRL.md",
        },
    )


def mark_registered_hydroguard():
    dest = ROOT / "hydroguard-hydraulic-diagnosis"
    write_meta(
        dest / "META-SLICE-A.json",
        {
            "id": "machines-4711156",
            "also": "hydroguard-hydraulic-diagnosis",
            "mdpi_reject": "MACHINES-4711156",
            "remediated_registration": "MEAS-D-26-26460",
            "host": "Measurement",
            "status": "registered_do_not_resubmit",
            "ms": "HydroGuard-Measurement-REALDATA-manuscript.docx",
            "note_fa": "رد Machines با MEAS-D-26-26460 پوشش داده شده؛ ثبت مجدد نکنید.",
        },
    )


def touch_controltune_blocked():
    dest = ROOT / "controltune-upload" / "برای-ثبت"
    meta = json.loads((dest / "META.json").read_text(encoding="utf-8"))
    meta.update(
        {
            "slice_a": "portal_state_untouched_per_brief",
            "status": "withdraw_jggc_then_register_jpc",
            "pack_ready": True,
            "note_fa": "پک JPC آماده است؛ Withdraw JGGC-D-26-01308 فقط با تأیید کاربر — ایجنت پورتال را لمس نکرد.",
        }
    )
    write_meta(dest / "META.json", meta)
    write_vector(
        dest / "00-بردار-برای-ثبت.txt",
        [
            f"وضعیت {NOW}",
            "ControlTune — پک JPC آماده؛ پورتال مسدود تا Withdraw",
            "ژورنال اشتباه فعال: JGGC-D-26-01308",
            "مقصد پس از Withdraw: Journal of Process Control",
            f"پوشه: {dest.relative_to(ROOT)}",
            "manuscript: ControlTune-JPC-manuscript.docx",
            "اجرا: AI agent (بدون mutate پورتال)",
        ],
    )


def touch_npp_blocked():
    dest = ROOT / "npp-hmi-upload" / "برای-ثبت"
    meta = json.loads((dest / "META.json").read_text(encoding="utf-8"))
    meta.update(
        {
            "slice_a": "portal_state_untouched_per_brief",
            "status": "pack_ready_needs_portal_cleanup",
            "note_fa": "پک Annals آماده؛ Withdraw NETJOURNAL-D-26-02660 و Unsubmit NED فقط با تأیید کاربر.",
        }
    )
    write_meta(dest / "META.json", meta)
    write_vector(
        dest / "00-بردار-برای-ثبت.txt",
        [
            f"وضعیت {NOW}",
            "NPP-HMI — پک Annals آماده؛ پورتال مسدود تا cleanup",
            "Withdraw لازم: NETJOURNAL-D-26-02660 (عنوان Cover letter)",
            "Unsubmit لازم: NED Waiting Approval",
            "مقصد: Annals of Nuclear Energy",
            f"پوشه: {dest.relative_to(ROOT)}",
            "manuscript: NPP-HMI-ANUCENE-manuscript.docx",
            "اجرا: AI agent (بدون mutate پورتال)",
        ],
    )


def touch_gas_registered():
    dest = ROOT / "gas-apen-upload" / "برای-ثبت"
    meta = json.loads((dest / "META.json").read_text(encoding="utf-8"))
    meta.update(
        {
            "reject": "APEN-D-26-31176",
            "status": "registered_do_not_resubmit",
            "portal_id": "JGSE-D-26-02603",
            "portal_action_needed": "Decline all APEN transfer offers",
            "note_fa": "APEN رد شده؛ JGSE-D-26-02603 با ادیتور است. Decline انتقال APEN. ثبت مجدد نکنید.",
        }
    )
    write_meta(dest / "META.json", meta)
    write_vector(
        dest / "00-بردار-برای-ثبت.txt",
        [
            f"وضعیت {NOW}",
            "Gas offtake — ثبت‌شده؛ ارسال مجدد نکنید",
            "رد APEN: APEN-D-26-31176",
            "ثبت فعال: JGSE-D-26-02603",
            "اقدام پورتال: Decline all انتقال APEN",
            f"پوشه: {dest.relative_to(ROOT)}",
            "اجرا: AI agent",
        ],
    )


def main():
    rebuild_ward()
    rebuild_tumour()
    rebuild_media()
    rebuild_cisesi()
    rebuild_hvac()
    rebuild_nox()
    fix_persian()
    fix_barekat()
    fix_gridguard()
    fix_damops()
    mark_registered_hydrogate()
    mark_registered_hydroguard()
    touch_controltune_blocked()
    touch_npp_blocked()
    touch_gas_registered()
    print("slice A pack rebuild complete", NOW)


if __name__ == "__main__":
    main()
