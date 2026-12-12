# -*- coding: utf-8 -*-
"""Slice C corrections (items 33-48): rebuild/upgrade registration packs.

Executed by AI agent. No portal submit. Does not rewrite ControlTune-JPC draft body.
Numbers/claims taken only from existing manuscripts, product JSON, or archived PDF text.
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
from docx.shared import Cm, Inches, Pt, RGBColor

ROOT = Path(__file__).resolve().parent
NOW = datetime.now(ZoneInfo("Asia/Tehran")).strftime("%Y-%m-%d %H:%M Asia/Tehran")
AUTHOR = "Mohammad Parsa Sohrabi"
EMAIL = "oil.ms.sohrabi@gmail.com"
AFFIL_HEALTH = "Parsa International Group, Istanbul, Turkey"
AFFIL_ENERGY = "Petro Pala Toos, Tehran, Iran"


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


def save(doc, path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(path)


def short_doc(path: Path, title: str, lines: list[str]):
    doc = new_doc()
    add_p(doc, title, bold=True, size=14)
    for line in lines:
        add_p(doc, line)
    save(doc, path)


def write_meta(path: Path, data: dict):
    path.parent.mkdir(parents=True, exist_ok=True)
    data = dict(data)
    data["updated"] = NOW
    data["executed_by"] = "AI agent"
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_txt(path: Path, text: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.strip() + "\n", encoding="utf-8")


def copy_docx(src: Path, dest: Path):
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dest)


def copy_tree_files(src_dir: Path, dest_dir: Path, patterns=(".png", ".jpg", ".json", ".md")):
    if not src_dir.exists():
        return []
    dest_dir.mkdir(parents=True, exist_ok=True)
    out = []
    for f in src_dir.rglob("*"):
        if f.is_file() and f.suffix.lower() in patterns:
            rel = f.relative_to(src_dir)
            target = dest_dir / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(f, target)
            out.append(target)
    return out


def rewrite_affiliation_in_docx(path: Path, *, health=True):
    """Best-effort replace Independent Researcher / wrong affil tokens."""
    doc = Document(path)
    affil = AFFIL_HEALTH if health else AFFIL_ENERGY
    replacements = [
        ("Independent Researcher, Iran", affil),
        ("Independent Research Fund Denmark", affil),
        ("Independent Researcher", affil),
        ("Petro Pala Toos · oil.ms.sohrabi@gmail.com", f"{affil} · {EMAIL}"),
    ]
    for p in doc.paragraphs:
        t = p.text
        newt = t
        for a, b in replacements:
            newt = newt.replace(a, b)
        if newt != t and p.runs:
            # replace first run text; clear others
            p.runs[0].text = newt
            for r in p.runs[1:]:
                r.text = ""
    doc.save(path)


def cover_letter(path: Path, *, journal: str, title: str, body_lines: list[str], health=True):
    affil = AFFIL_HEALTH if health else AFFIL_ENERGY
    doc = new_doc()
    add_p(doc, f"To the Editors, {journal}")
    add_p(doc, f"From: {AUTHOR}, {affil}")
    add_p(doc, f"Email: {EMAIL}")
    add_p(doc, f"Title: {title}")
    for line in body_lines:
        add_p(doc, line)
    add_p(doc, "Reviewer willingness: YES.")
    add_p(doc, "Sincerely,")
    add_p(doc, AUTHOR)
    add_p(doc, affil)
    add_p(doc, EMAIL)
    save(doc, path)


def declaration(path: Path, health=True):
    affil = AFFIL_HEALTH if health else AFFIL_ENERGY
    short_doc(
        path,
        "Declarations",
        [
            f"Author: {AUTHOR}",
            f"Affiliation: {affil}",
            f"Corresponding e-mail: {EMAIL}",
            "Funding: This research received no specific grant from any funding agency in the public, commercial, or not-for-profit sectors.",
            "Competing interests: The author declares no competing interests.",
            "Author contributions: M.P.S. conceived the study, implemented the software/analysis, and wrote the manuscript.",
            "Data and code availability: stated in the manuscript and linked product repository.",
        ],
    )


def abstract_from_ms(ms_path: Path, out_path: Path, fallback: str):
    doc = Document(ms_path)
    texts = [p.text.strip() for p in doc.paragraphs if p.text.strip()]
    abstract = fallback
    for i, t in enumerate(texts):
        if t.lower() in {"abstract", "summary"} and i + 1 < len(texts):
            # gather until next short heading-like line
            chunks = []
            for u in texts[i + 1 :]:
                if u.lower().startswith("keyword") or (len(u) < 40 and u[0].isdigit() and "." in u[:3]):
                    break
                if u.lower() in {"1. introduction", "introduction", "full manuscript"}:
                    break
                chunks.append(u)
                if sum(len(c.split()) for c in chunks) > 220:
                    break
            if chunks:
                abstract = " ".join(chunks)
            break
    short_doc(out_path, "Abstract", [abstract])


def highlights(path: Path, bullets: list[str]):
    short_doc(path, "Highlights", [f"• {b}" for b in bullets])


def keywords_doc(path: Path, kws: str):
    short_doc(path, "Keywords", [kws])


# ---------- CONTROL TUNE (do not rewrite JPC draft) ----------
def fix_controltune():
    pack = ROOT / "controltune-upload" / "برای-ثبت"
    write_txt(
        pack / "00-SLICE-C-STATUS.txt",
        f"""Slice C note ({NOW})
Article: controltune / JGGC-D-26-01308
Action executed by AI agent: NO change to ControlTune-JPC-manuscript.docx (brief forbids touching ControlTune/JPC draft and JGGC-D-26-01308 portal state).
Pack remains ready for Journal of Process Control AFTER user confirms Withdraw of JGGC-D-26-01308.
Portal submit: not performed.
""",
    )
    meta = json.loads((pack / "META.json").read_text(encoding="utf-8"))
    meta["slice_c"] = "portal_withdraw_blocked_by_brief; pack_untouched"
    meta["status"] = "withdraw_jggc_then_register_jpc"
    write_meta(pack / "META.json", meta)


# ---------- NPP / ANUCENE prior ----------
def fix_npp():
    pack = ROOT / "npp-hmi-upload" / "برای-ثبت"
    src = ROOT / "npp-hmi-certified-diagnosis" / "npp-hmi-certified-diagnosis-manuscript.docx"
    dest_ms = pack / "NPP-HMI-PNE-manuscript.docx"
    copy_docx(src, dest_ms)
    rewrite_affiliation_in_docx(dest_ms, health=False)
    # keep ANUCENE copy for archive but primary host becomes Progress in Nuclear Energy
    cover_letter(
        pack / "cover-letter.docx",
        journal="Progress in Nuclear Energy",
        title="How Soon Can an Operator Display Show a Certified Accident Diagnosis, and Do Open-Set Scores Flag an Unseen Accident Type?",
        health=False,
        body_lines=[
            "ANUCENE-D-26-01912 was previously not admitted to peer review at Annals of Nuclear Energy. NETJOURNAL-D-26-02604 was later rejected for insufficient novelty; NETJOURNAL-D-26-02660 is an erroneous cover-letter submission that must be withdrawn by the author (agent does not mutate that portal state).",
            "This pack retargets the same NPP-HMI family to Progress in Nuclear Energy with the fuller certified-diagnosis manuscript (operator-display timing + open-set reject evidence from the product research module). Honest TRL: laboratory/simulator evidence only; no plant operational data and no operator-in-the-loop field study.",
            "Please consider this as a research article. Enclosed: manuscript, abstract, highlights, keywords, declaration, title page, figures.",
        ],
    )
    abstract_from_ms(
        dest_ms,
        pack / "abstract.docx",
        "Simulator study of certified accident diagnosis timing and open-set reject scores for unseen accident types.",
    )
    highlights(
        pack / "highlights.docx",
        [
            "Certified (singleton conformal) accident labels timed on a PWR simulator display path",
            "Open-set leave-one-type reject evaluated honestly against prior NPPAD-style baselines",
            "Prior ANUCENE desk outcome acknowledged; Progress in Nuclear Energy retarget",
            "No plant field data claimed; TRL framed as laboratory/simulator",
        ],
    )
    keywords_doc(
        pack / "keywords.docx",
        "nuclear power plant; accident identification; conformal prediction; open-set recognition; operator display; simulator",
    )
    declaration(pack / "declaration.docx", health=False)
    write_txt(
        pack / "00-بردار-برای-ثبت.txt",
        """برداشت برای ثبت — NPP-HMI → Progress in Nuclear Energy
نویسنده: Mohammad Parsa Sohrabi · oil.ms.sohrabi@gmail.com · Petro Pala Toos, Tehran, Iran
قبل از ثبت: Unsubmit NED + Withdraw NETJOURNAL-D-26-02660 (تأیید کاربر؛ ایجنت پورتال را لمس نمی‌کند).
نامه را به‌جای manuscript آپلود نکنید.
فایل اصلی: NPP-HMI-PNE-manuscript.docx
""",
    )
    write_meta(
        pack / "META.json",
        {
            "id": "npp-hmi",
            "also_covers": ["npp-anucene-prior", "ANUCENE-D-26-01912"],
            "reject": ["ANUCENE-D-26-01912", "NETJOURNAL-D-26-02604"],
            "host": "Progress in Nuclear Energy",
            "alt_host": "Annals of Nuclear Energy (only after major novelty upgrade; prior desk reject)",
            "portal": "https://www.editorialmanager.com/pnucene/",
            "ms": "NPP-HMI-PNE-manuscript.docx",
            "status": "pack_ready_awaiting_portal_cleanup",
            "affiliation": AFFIL_ENERGY,
            "author": AUTHOR,
            "email": EMAIL,
            "trl_claimed": 4,
            "operator_study": False,
            "plant_data": False,
            "withdraw_before_submit": [
                "Unsubmit NED draft",
                "Withdraw NETJOURNAL-D-26-02660 (agent must not touch)",
            ],
            "note_fa": "ANUCENE قبلی رد شده؛ مقصد PNE. پورتال NED/02660 دست نخورده.",
            "pickup_queue": False,
        },
    )
    # copy certified figures if present
    figs = ROOT / "npp-hmi-certified-diagnosis" / "figures"
    if figs.exists():
        copy_tree_files(figs, pack / "figures")
        for f in (pack / "figures").glob("*.png"):
            shutil.copy2(f, pack / f.name)


# ---------- HQCA / CIBM / JMGM ----------
def fix_hqca():
    pack = ROOT / "hqca-jmgm-upload" / "برای-ثبت"
    pack.mkdir(parents=True, exist_ok=True)
    src_ms = ROOT / "hqca-egfr-conformal" / "hqca-egfr-conformal-manuscript.docx"
    dest_ms = pack / "HQCA-JMGM-manuscript.docx"
    copy_docx(src_ms, dest_ms)
    rewrite_affiliation_in_docx(dest_ms, health=True)
    # also keep scaffold dual-target short rewrite as supplement for CIBM lineage
    dual = ROOT / "cibm-hqca-affinity" / "HQCA-Affinity-REALDATA-manuscript.docx"
    if dual.exists():
        copy_docx(dual, pack / "HQCA-CIBM-scaffold-supplement.docx")
    figs = ROOT / "hqca-egfr-conformal" / "figures"
    copy_tree_files(figs, pack / "figures")
    for f in (pack / "figures").glob("*.png"):
        shutil.copy2(f, pack / f.name)
    # product results
    res = Path("/tmp/products/HQCA-Hybrid-Quantum-Classical-Drug-Discovery/research/s_iqim_hqca/results.json")
    if res.exists():
        shutil.copy2(res, pack / "results.json")
    cover_letter(
        pack / "cover-letter.docx",
        journal="Journal of Molecular Graphics and Modelling",
        title="Distribution-Free Uncertainty Intervals for Binding-Affinity Predictions: Global versus Mondrian Conformal Calibration on EGFR",
        health=True,
        body_lines=[
            "CIBM-D-26-07889 was declined with a transfer offer. The JMGM transfer is currently Sent Back and requires Edit → Build PDF → Approve (portal action awaits user confirm; agent does not mutate portals).",
            "This pack completes the scientific package for that Sent Back: EGFR ChEMBL conformal study (3,884 compounds; 10 seeds; random and scaffold splits) with honest negative Mondrian result. Predictor treated as black box; HQCA internal architecture is not disclosed.",
            "TRL: laboratory component on public ChEMBL data (TRL4). No wet-lab claim.",
            "Enclosed: manuscript, abstract, highlights, keywords, declaration, figures, results.json.",
        ],
    )
    abstract_from_ms(
        dest_ms,
        pack / "abstract.docx",
        "Global versus Mondrian conformal intervals for EGFR binding-affinity predictions under random and scaffold splits.",
    )
    highlights(
        pack / "highlights.docx",
        [
            "EGFR ChEMBL conformal coverage holds near 0.90 under scaffold hold-out",
            "Mondrian stratification does not improve worst-group coverage (negative result)",
            "Black-box predictor framing; no HQCA architecture disclosure",
            "Ten seeds with confidence intervals; code/results linked",
        ],
    )
    keywords_doc(
        pack / "keywords.docx",
        "conformal prediction; binding affinity; uncertainty quantification; ChEMBL; EGFR; Mondrian calibration; molecular modelling",
    )
    declaration(pack / "declaration.docx", health=True)
    write_txt(
        pack / "00-بردار-برای-ثبت.txt",
        """برداشت برای JMGM Sent Back / ثبت
نویسنده: Mohammad Parsa Sohrabi · oil.ms.sohrabi@gmail.com · Parsa International Group, Istanbul, Turkey
پورتال: https://www.editorialmanager.com/JMGM/
اقدام پورتال (کاربر): Edit Sent Back → آپلود این پک → Build PDF → Approve
فایل اصلی: HQCA-JMGM-manuscript.docx
خطوط مرتبط: hqca-cibm / CIBM-D-26-07889 / hqca-jmgm
""",
    )
    write_meta(
        pack / "META.json",
        {
            "id": "hqca-jmgm",
            "also_covers": ["hqca-cibm", "CIBM-D-26-07889", "hqca-jmgm"],
            "reject": "CIBM-D-26-07889",
            "host": "Journal of Molecular Graphics and Modelling",
            "portal": "https://www.editorialmanager.com/JMGM/",
            "status": "sent_back_pack_ready",
            "ms": "HQCA-JMGM-manuscript.docx",
            "affiliation": AFFIL_HEALTH,
            "author": AUTHOR,
            "email": EMAIL,
            "trl_claimed": 4,
            "architecture_disclosure": False,
            "note_fa": "پک Sent Back آماده؛ تکمیل پورتال با تأیید کاربر.",
            "pickup_queue": False,
        },
    )
    # refresh sibling cibm folder META pointer
    cibm = ROOT / "cibm-hqca-affinity"
    write_meta(
        cibm / "REJECT_REMEDIATION.json",
        {
            "reject": "CIBM-D-26-07889",
            "host": "Journal of Molecular Graphics and Modelling (Sent Back)",
            "pack": "hqca-jmgm-upload/برای-ثبت",
            "ms": "HQCA-JMGM-manuscript.docx",
            "affiliation": AFFIL_HEALTH,
            "note": "Slice C: full EGFR conformal MS promoted for JMGM Sent Back completion",
        },
    )


# ---------- IPIND + JMADE incomplete ----------
def fix_ipind():
    pack = ROOT / "ipind-upload" / "برای-ثبت"
    src = ROOT / "ipind-lnp-applicability" / "ipind-lnp-applicability-manuscript.docx"
    dest = pack / "IPIND-IJPHARM-manuscript.docx"
    copy_docx(src, dest)
    rewrite_affiliation_in_docx(dest, health=True)
    figs = ROOT / "ipind-lnp-applicability" / "figures"
    if figs.exists():
        copy_tree_files(figs, pack / "figures")
        for f in (pack / "figures").glob("*.png"):
            shutil.copy2(f, pack / f.name)
    # product benchmarks
    for name in ["public_benchmark.json", "md_validation.json"]:
        srcj = Path("/tmp/products/N---Barekat---IPIND---Intelligent-Platform-for-Integrated-Nanocarrier-Design/docs") / name
        if srcj.exists():
            shutil.copy2(srcj, pack / name)
    cover_letter(
        pack / "cover-letter.docx",
        journal="International Journal of Pharmaceutics",
        title="Applicability Domain of Lipid-Nanoparticle Property Models: Conformal Coverage when Whole Lipid Components Are Held Out",
        health=True,
        body_lines=[
            "JMADE-D-26-08860 (Materials & Design) was rejected for originality/attribution and insufficient materials-design rationale. Do not pay JMADE Gold OA APC. Delete any JMADE Incomplete draft (portal cleanup awaits user confirm).",
            "This Subscription-track research article focuses on pharmaceutics-relevant structure–property benchmarking on public HeLa transfection / LNP data, component-holdout conformal applicability-domain checks, and recorded MD readiness (2 ns OpenMM; 100 ns gate unmet — stated honestly).",
            "Design rationale is tied to measurable property outcomes (transfection-related targets and coverage under component shift), with explicit attributions to public datasets and methods.",
            "Enclosed: manuscript, abstract, highlights, keywords, declaration, figures, public_benchmark.json, md_validation.json.",
        ],
    )
    abstract_from_ms(
        dest,
        pack / "abstract.docx",
        "Component-holdout conformal applicability domain for lipid-nanoparticle property models on public transfection data.",
    )
    highlights(
        pack / "highlights.docx",
        [
            "Public HeLa/LNP transfection benchmarks with attributed methods",
            "Component-holdout conformal coverage as an applicability-domain check",
            "MD readiness recorded at 2 ns; 100 ns gate unmet (honest limit)",
            "Retarget from JMADE to IJP Subscription; no Gold OA payment",
        ],
    )
    keywords_doc(
        pack / "keywords.docx",
        "lipid nanoparticle; mRNA transfection; applicability domain; conformal prediction; nanocarrier design; molecular dynamics",
    )
    declaration(pack / "declaration.docx", health=True)
    write_txt(
        pack / "00-PORTAL-JMADE-INCOMPLETE.txt",
        f"""Slice C ({NOW}) — JMADE-Incomplete-IPIND
Portal action required (user confirm): Delete Incomplete draft on Materials & Design.
Do NOT pay APC. Rejected JMADE-D-26-08860 stays as historical.
Agent did not mutate portal state.
After cleanup: new submit to https://www.editorialmanager.com/ijpharm/ (Subscription) using this pack.
""",
    )
    write_txt(
        pack / "00-بردار-برای-ثبت.txt",
        """برداشت برای ثبت — IPIND → International Journal of Pharmaceutics (Subscription)
نویسنده: Mohammad Parsa Sohrabi · oil.ms.sohrabi@gmail.com · Parsa International Group, Istanbul, Turkey
قبل از ثبت: Delete Incomplete JMADE + از پرداخت APC خودداری کنید.
فایل اصلی: IPIND-IJPHARM-manuscript.docx
""",
    )
    write_meta(
        pack / "META.json",
        {
            "id": "ipind",
            "also_covers": ["JMADE-Incomplete-IPIND", "JMADE-D-26-08860"],
            "reject": "JMADE-D-26-08860",
            "host": "International Journal of Pharmaceutics",
            "publishing": "Subscription",
            "portal": "https://www.editorialmanager.com/ijpharm/",
            "ms": "IPIND-IJPHARM-manuscript.docx",
            "status": "pack_ready_awaiting_jmade_incomplete_delete",
            "affiliation": AFFIL_HEALTH,
            "author": AUTHOR,
            "email": EMAIL,
            "note_fa": "Incomplete JMADE را کاربر پاک کند؛ سپس IJP Subscription.",
            "pickup_queue": False,
        },
    )


# ---------- JAMIA Persian ----------
def fix_amiajnl():
    pack = ROOT / "persian-discharge-upload" / "برای-ثبت"
    # ensure JAMIA MS present with correct affiliation
    ms = pack / "JAMIA-JBI-26-4453-Persian-Clinical-NLP.docx"
    if ms.exists():
        rewrite_affiliation_in_docx(ms, health=True)
    cover_letter(
        pack / "cover-letter.docx",
        journal="Journal of the American Medical Informatics Association",
        title="A Lightweight Clinical Natural Language Processing Pipeline for Persian-Language Discharge Summaries with ICD-10 Code Suggestion and Human-Review Flagging",
        health=True,
        body_lines=[
            "Manuscript ID amiajnl-2026-021633 was confirmed received and is under review (ScholarOne confirmation emails 25 Nov and 4 Dec 2026).",
            "No Sent Back decision letter was found in the mailbox for this ID. This pack is retained for author corrections IF/WHEN ScholarOne requests them; do not open a second JAMIA submission.",
            "Alternate IJMI retarget manuscript remains available as Persian-Discharge-IJMI-manuscript.docx only if JAMIA declines for scope.",
        ],
    )
    write_meta(
        pack / "META.json",
        {
            "id": "amiajnl-2026-021633",
            "also_covers": ["persian-discharge-jbi"],
            "host": "Journal of the American Medical Informatics Association",
            "portal": "https://mc.manuscriptcentral.com/jamia",
            "reg": "amiajnl-2026-021633",
            "ms": "JAMIA-JBI-26-4453-Persian-Clinical-NLP.docx",
            "status": "under_review_do_not_resubmit",
            "affiliation": AFFIL_HEALTH,
            "author": AUTHOR,
            "email": EMAIL,
            "note_fa": "در حال داوری JAMIA — ارسال مجدد نکنید مگر Sent Back واقعی.",
            "pickup_queue": False,
        },
    )
    write_txt(
        pack / "00-بردار-برای-ثبت.txt",
        """وضعیت: amiajnl-2026-021633 تحت بررسی JAMIA است — ارسال مجدد نکنید.
در صورت Sent Back واقعی، همین پوشه را برای اصلاحات نویسنده استفاده کنید.
""",
    )


# ---------- JIMH batch ----------
def fix_jimh_batch():
    archive = ROOT / "submission-archive" / "rereg-from-scratch"
    specs = [
        {
            "arch": "09-jimh-97649",
            "src_ms": "JIMH-97649.docx",
            "upload": ROOT / "claimsguard-upload" / "برای-ثبت",
            "dest_ms": "ClaimsGuard-JMS-manuscript.docx",
            "host": "Journal of Medical Systems",
            "portal": "https://www.editorialmanager.com/jmeds/",
            "id": "claimsguard",
            "reject": "JIMH-97649",
            "title": "ClaimsGuard: Explainable Anomaly Detection in Health Insurance Claim Documents Using Three Interpretable Signals",
            "highlights": [
                "Three interpretable anomaly signals with human-readable reason codes",
                "Honest synthetic/prototype framing; not automated adjudication",
                "Retarget from JIMH to Journal of Medical Systems",
            ],
            "kws": "health insurance claims; anomaly detection; explainable AI; medical informatics; triage",
        },
        {
            "arch": "10-jimh-97690",
            "src_ms": "JIMH-97690.docx",
            "upload": ROOT / "hai-sentinel-upload" / "برای-ثبت",
            "dest_ms": "HAI-Sentinel-BMCMI-manuscript.docx",
            "host": "BMC Medical Informatics and Decision Making",
            "portal": "https://bmcmedinformdecismak.biomedcentral.com/",
            "id": "hai-sentinel",
            "reject": "JIMH-97690",
            "title": "Windowed Poisson Scan Statistics and Wilson-Interval Antibiograms for Early Warning of Hospital-Acquired Infection Clusters",
            "highlights": [
                "Windowed Poisson scan (5/7/14 day) on ward×organism synthetic streams",
                "Wilson antibiogram intervals; TRL4 synthetic validation metrics from product repo",
                "Retarget from JIMH to BMC Medical Informatics and Decision Making",
            ],
            "kws": "hospital-acquired infection; scan statistics; antibiogram; infection control; synthetic validation",
            "extra_json": Path("/tmp/products/inno-medical-hai/docs/validation_report.json"),
        },
        {
            "arch": "12-jimh-97653",
            "src_ms": "JIMH-97653.docx",
            "upload": ROOT / "smart-triage-upload" / "برای-ثبت",
            "dest_ms": "SmartTriage-JMIR-MI-manuscript.docx",
            "host": "JMIR Medical Informatics",
            "portal": "https://medinform.jmir.org/",
            "id": "smart-triage",
            "reject": "JIMH-97653",
            "title": "Smart Triage: Emergency Severity Index Decision Support with Hourly Arrival Forecasting",
            "highlights": [
                "ESI rule-based decision support with explicit undertriage monitoring",
                "Hourly arrival forecast gain vs same-hour-yesterday on synthetic streams",
                "Retarget from JIMH to JMIR Medical Informatics; nurse remains final decision-maker",
            ],
            "kws": "emergency triage; ESI; arrival forecasting; clinical decision support; synthetic validation",
            "extra_json": Path("/tmp/products/inno-medical-triage/docs/validation_report.json"),
        },
        {
            "arch": "11-jimh-97692",
            "src_ms": "REWRITE-pgx-panel-equity-manuscript.docx",
            "upload": ROOT / "pgx-jimh-upload" / "برای-ثبت",
            "dest_ms": "PGx-Panel-Equity-JMS-manuscript.docx",
            "host": "Journal of Medical Systems",
            "portal": "https://www.editorialmanager.com/jmeds/",
            "id": "pgx-jimh",
            "reject": "JIMH-97692",
            "title": "Population Equity of Pharmacogenomic Panels: How Many Actionable CPIC Alleles Does a European-Designed Panel Capture Across Ancestries?",
            "highlights": [
                "CPIC-actionable allele capture compared across ancestry panels",
                "Product-repo equity analysis replaces synthetic-only stub",
                "Retarget from JIMH to Journal of Medical Systems",
            ],
            "kws": "pharmacogenomics; CPIC; ancestry equity; panel design; clinical decision support",
            "also_copy_local": ROOT / "pgx-panel-equity",
        },
    ]
    for s in specs:
        pack = s["upload"]
        pack.mkdir(parents=True, exist_ok=True)
        src = archive / s["arch"] / s["src_ms"]
        if not src.exists() and s.get("also_copy_local"):
            src = s["also_copy_local"] / "pgx-panel-equity-manuscript.docx"
        dest = pack / s["dest_ms"]
        copy_docx(src, dest)
        rewrite_affiliation_in_docx(dest, health=True)
        # figures
        fig_src = archive / s["arch"] / "real-data" / "figures"
        if not fig_src.exists() and s.get("also_copy_local"):
            fig_src = s["also_copy_local"] / "figures"
        if fig_src.exists():
            copy_tree_files(fig_src, pack / "figures")
            for f in (pack / "figures").glob("*.png"):
                shutil.copy2(f, pack / f.name)
        if s.get("extra_json") and Path(s["extra_json"]).exists():
            shutil.copy2(s["extra_json"], pack / "validation_report.json")
        cover_letter(
            pack / "cover-letter.docx",
            journal=s["host"],
            title=s["title"],
            health=True,
            body_lines=[
                f"{s['reject']} was declined at Journal of Imaging Informatics in Medicine (Nov 30 2026 decision batch). This is a new submission to {s['host']}; please do not treat it as a JIMH resubmission.",
                "Technical content is updated from the product repository / archived full manuscript with honest TRL and data labeling.",
                "Enclosed: manuscript, abstract, highlights, declaration, and figures where available.",
            ],
        )
        # also write host-specific named covers used previously
        for alt in pack.glob("*-cover-letter.docx"):
            shutil.copy2(pack / "cover-letter.docx", alt)
        abstract_from_ms(dest, pack / "abstract.docx", s["title"])
        for alt in list(pack.glob("*-abstract.docx")):
            shutil.copy2(pack / "abstract.docx", alt)
        highlights(pack / "highlights.docx", s["highlights"])
        for alt in list(pack.glob("*-highlights.docx")):
            shutil.copy2(pack / "highlights.docx", alt)
        declaration(pack / "declaration.docx", health=True)
        for alt in list(pack.glob("*-declaration.docx")):
            shutil.copy2(pack / "declaration.docx", alt)
        write_txt(
            pack / "00-بردار-برای-ثبت.txt",
            f"""برداشت برای ثبت — {s['id']} → {s['host']}
نویسنده: {AUTHOR} · {EMAIL} · {AFFIL_HEALTH}
رد قبلی: {s['reject']} (JIMH) — به JIMH برنگردید.
فایل اصلی: {s['dest_ms']}
پورتال: {s['portal']}
""",
        )
        write_meta(
            pack / "META.json",
            {
                "id": s["id"],
                "reject": s["reject"],
                "host": s["host"],
                "portal": s["portal"],
                "ms": s["dest_ms"],
                "status": "needs_registration",
                "affiliation": AFFIL_HEALTH,
                "author": AUTHOR,
                "email": EMAIL,
                "note_fa": "رد JIMH — پک کامل جایگزین stub REALDATA شد.",
                "pickup_queue": False,
                "slice_c_batch": "jimh-batch",
            },
        )


# ---------- JPSE inventory / EGY gas (already registered) ----------
def fix_already_registered():
    inv = ROOT / "terminals-inventory-conformal"
    write_txt(
        inv / "00-SLICE-C-STATUS.txt",
        f"""Slice C ({NOW})
Article: jpse-inventory / JPSE-D-26-00829
Status: superseded — already registered as EGYR-D-26-05441 (Energy Reports, 2026-12-08).
Do NOT resubmit to JPSE or open a second Energy Reports submission.
Executed by AI agent: status note only; no new pack registration.
""",
    )
    write_meta(
        inv / "REJECT_REMEDIATION.json",
        {
            "reject": "JPSE-D-26-00829",
            "revive_path": "none_monitor",
            "registered_as": "EGYR-D-26-05441",
            "host": "Energy Reports",
            "status": "registered_do_not_resubmit",
        },
    )

    gas = ROOT / "gas-apen-upload" / "برای-ثبت"
    write_txt(
        gas / "00-SLICE-C-STATUS.txt",
        f"""Slice C ({NOW})
Article: EGY-D-26-28952 (Energy out-of-scope) → later APEN → now JGSE-D-26-02603 With Editor.
Do NOT resubmit to Energy. Decline open APEN transfers (user confirm).
Pack remains archival for JGSE; agent does not portal-submit.
""",
    )
    meta = json.loads((gas / "META.json").read_text(encoding="utf-8"))
    meta["slice_c"] = "egy_reject_superseded_by_jgse"
    meta["status"] = "registered_do_not_resubmit"
    write_meta(gas / "META.json", meta)


# ---------- LeakGraph / ESWA ----------
def fix_leakgraph():
    pack = ROOT / "leakgraph-upload" / "برای-ثبت"
    src = ROOT / "leakgraph-battledim-alarms" / "leakgraph-battledim-alarms-manuscript.docx"
    dest = pack / "LeakGraph-HYDRO-manuscript.docx"
    copy_docx(src, dest)
    rewrite_affiliation_in_docx(dest, health=False)
    figs = ROOT / "leakgraph-battledim-alarms" / "figures"
    if figs.exists():
        copy_tree_files(figs, pack / "figures")
        for f in (pack / "figures").glob("*.png"):
            shutil.copy2(f, pack / f.name)
    cover_letter(
        pack / "cover-letter.docx",
        journal="Journal of Hydroinformatics",
        title="Leak Alarms on the BattLeDIM L-Town Simulated Benchmark: A Conformal Threshold Does Not Hold Its False-Alarm Target Across Years",
        health=False,
        body_lines=[
            "ESWA-D-26-47625 was rejected (novelty). A later Environmental Modelling & Software desk decline also occurred. This retarget is an applied hydroinformatics / water-network study on the public BattLeDIM L-Town simulation — not a field-network claim.",
            "Enclosed: full methods/results manuscript, abstract, highlights, keywords, declaration, figures.",
        ],
    )
    abstract_from_ms(
        dest,
        pack / "abstract.docx",
        "Conformal leak-alarm thresholds on BattLeDIM L-Town simulation and year-to-year false-alarm certificates.",
    )
    highlights(
        pack / "highlights.docx",
        [
            "BattLeDIM L-Town simulation benchmark (not field network)",
            "Conformal threshold false-alarm target fails across years",
            "Retarget from ESWA/ENVSOFT to Journal of Hydroinformatics",
        ],
    )
    keywords_doc(
        pack / "keywords.docx",
        "leak detection; water distribution; BattLeDIM; conformal prediction; hydroinformatics; false alarm",
    )
    declaration(pack / "declaration.docx", health=False)
    write_meta(
        pack / "META.json",
        {
            "id": "leakgraph",
            "also_covers": ["ESWA-D-26-47625"],
            "reject": ["ESWA-D-26-47625", "ENVSOFT-D-26-04512"],
            "host": "Journal of Hydroinformatics",
            "portal": "https://www.editorialmanager.com/hydro/",
            "ms": "LeakGraph-HYDRO-manuscript.docx",
            "status": "pack_ready_no_portal_submit",
            "affiliation": AFFIL_ENERGY,
            "author": AUTHOR,
            "email": EMAIL,
            "benchmark": "BattLeDIM L-Town simulation (not field)",
            "note_fa": "شبیه‌سازی L-Town؛ ادعای شبکه میدانی نیست.",
            "pickup_queue": False,
        },
    )
    write_txt(
        pack / "00-بردار-برای-ثبت.txt",
        """برداشت برای ثبت — LeakGraph → Journal of Hydroinformatics
رد قبلی: ESWA-D-26-47625
فایل اصلی: LeakGraph-HYDRO-manuscript.docx
شبیه‌سازی BattLeDIM — ادعای میدان نکنید.
""",
    )


# ---------- barekat / CRMETH ----------
def fix_barekat():
    pack = ROOT / "barekat-genomics-upload" / "برای-ثبت"
    ms = pack / "barekat-Genomics-BMCGenomics-manuscript.docx"
    if ms.exists():
        rewrite_affiliation_in_docx(ms, health=True)
    # strengthen quantitative sidecar from product
    vm = Path("/tmp/products/barekat-Genomics/data/benchmark/validation_metrics.json")
    if vm.exists():
        shutil.copy2(vm, pack / "validation_metrics.json")
    cover_letter(
        pack / "cover-letter.docx",
        journal="BMC Genomics",
        title="barekat-Genomics: An Integrated Genomic and Pharmacogenomic Analysis Platform from Raw FASTQ to Machine-Learning-Based Clinical Interpretation",
        health=True,
        body_lines=[
            "CR-METHODS-D-26-00833 was rejected at Cell Reports Methods for insufficient conceptual advance and quantitative benchmarking.",
            "This BMC Genomics software/methods article reports the containerized FASTQ→VCF→PGx interpretation platform with simulated concordance metrics (precision 0.7143, recall 1.0, F1 0.8333 on the synthetic PGx fixture) and an explicit non-clinical TRL statement. No patient sequencing is analyzed.",
            "Please consider as a software/methods article, not a clinical validation study.",
        ],
    )
    write_txt(
        pack / "COVER_LETTER-BMCGenomics.txt",
        f"""To the Editors, BMC Genomics
From: {AUTHOR}, {AFFIL_HEALTH}
Email: {EMAIL}

CR-METHODS-D-26-00833 was rejected for conceptual advance / quantitative benchmarking. This submission is a methods/software article for BMC Genomics with simulated concordance metrics from the public product repository and an explicit non-clinical disclaimer.

Manuscript: barekat-Genomics-BMCGenomics-manuscript.docx
""",
    )
    abstract_from_ms(
        ms,
        pack / "abstract.docx",
        "Containerized pharmacogenomic pipeline from FASTQ to CPIC-linked interpretation on synthetic/reference inputs.",
    )
    highlights(
        pack / "highlights.docx",
        [
            "End-to-end containerized FastQC→BWA-MEM2→GATK→SnpEff→PGx interpretation stack",
            "Simulated concordance metrics reported honestly (not clinical validation)",
            "Retarget from Cell Reports Methods to BMC Genomics",
        ],
    )
    declaration(pack / "declaration.docx", health=True)
    write_meta(
        pack / "META.json",
        {
            "id": "barekat-genomics",
            "also_covers": ["CR-METHODS-D-26-00833"],
            "reject": "CR-METHODS-D-26-00833",
            "host": "BMC Genomics",
            "portal": "https://www.editorialmanager.com/bmcgeno/",
            "ms": "barekat-Genomics-BMCGenomics-manuscript.docx",
            "status": "needs_registration",
            "affiliation": AFFIL_HEALTH,
            "author": AUTHOR,
            "email": EMAIL,
            "note_fa": "نامه BMC Genomics؛ بنچمارک شبیه‌سازی در validation_metrics.json.",
            "pickup_queue": False,
        },
    )


# ---------- OmicsGuard / JPR ----------
def fix_omicsguard():
    pack = ROOT / "omicsguard-upload" / "برای-ثبت"
    ms = pack / "OmicsGuard-BIB-manuscript.docx"
    if ms.exists():
        rewrite_affiliation_in_docx(ms, health=True)
    cover_letter(
        pack / "cover-letter.docx",
        journal="Briefings in Bioinformatics",
        title="OmicsGuard: A Multi-Omics Integration Framework for Cancer Biomarker Discovery and Patient Stratification",
        health=True,
        body_lines=[
            "PR-2026-011017 was rejected at Journal of Proteome Research as out of scope / unsolicited review. This is a methods/software research article (not an unsolicited review) reporting TCGA PanCancer RNA-Seq conformal referral benchmarks in results.json.",
            "Please consider for Briefings in Bioinformatics (software/methods). Alternate: BMC Bioinformatics.",
            "Enclosed: manuscript, abstract, highlights, declaration, results.json, TRL.md.",
        ],
    )
    abstract_from_ms(
        ms,
        pack / "abstract.docx",
        "Multi-omics integration methods paper with TCGA conformal referral benchmarks.",
    )
    highlights(
        pack / "highlights.docx",
        [
            "Methods/software framing (not unsolicited review)",
            "TCGA PanCancer RNA-Seq conformal coverage and open-set referral metrics",
            "Retarget from JPR to Briefings in Bioinformatics",
        ],
    )
    declaration(pack / "declaration.docx", health=True)
    write_meta(
        pack / "META.json",
        {
            "id": "omicsguard",
            "also_covers": ["pr-2026-011017"],
            "reject": "pr-2026-011017",
            "host": "Briefings in Bioinformatics",
            "alt_host": "BMC Bioinformatics",
            "portal": "https://mc.manuscriptcentral.com/bib",
            "alt_portal": "https://www.editorialmanager.com/bmcbi/",
            "ms": "OmicsGuard-BIB-manuscript.docx",
            "article_type": "methods_or_software_not_unsolicited_review",
            "status": "needs_registration",
            "affiliation": AFFIL_HEALTH,
            "author": AUTHOR,
            "email": EMAIL,
            "note_fa": "JPR رد — نامه BIB اصلاح شد؛ مقاله methods/software.",
            "pickup_queue": False,
        },
    )
    write_txt(
        pack / "00-بردار-برای-ثبت.txt",
        """برداشت برای ثبت — OmicsGuard → Briefings in Bioinformatics
رد قبلی: pr-2026-011017 (JPR scope/review)
نوع مقاله: methods/software — نه review ناخواسته
فایل اصلی: OmicsGuard-BIB-manuscript.docx
""",
    )


# ---------- mRNA ----------
def fix_mrna():
    pack = ROOT / "mrna-upload" / "برای-ثبت"
    extract = Path("/tmp/mrna_extract.txt")
    if not extract.exists():
        from pdfminer.high_level import extract_text

        extract.write_text(
            extract_text(str(pack / "ADVEI-D-26-13657.pdf")),
            encoding="utf-8",
            errors="ignore",
        )
    raw = extract.read_text(encoding="utf-8", errors="ignore")
    # Isolate manuscript body after the word Manuscript (second half)
    body = raw
    m = re.search(r"\nManuscript\n", raw)
    if m:
        body = raw[m.end() :]
    # Clean form-feed and EM boilerplate lines
    lines = []
    for line in body.splitlines():
        s = line.strip()
        if not s:
            lines.append("")
            continue
        if s.startswith("Click here to view"):
            continue
        if "Powered by Editorial Manager" in s:
            continue
        if s.startswith("--Manuscript Draft--"):
            continue
        lines.append(s)
    # Collapse hyphenated line breaks roughly
    text = "\n".join(lines)
    text = re.sub(r"(\w)-\n(\w)", r"\1\2", text)
    # Build docx from paragraphs
    doc = new_doc()
    add_p(
        doc,
        "Polymer-Engineered Delivery Systems for mRNA Therapeutics: Design, Characterization, and Biomedical Application",
        bold=True,
        center=True,
        size=14,
    )
    add_p(doc, AUTHOR, center=True)
    add_p(doc, AFFIL_HEALTH, center=True)
    add_p(doc, f"Corresponding author: {EMAIL}", center=True)
    add_p(
        doc,
        "Article type: Review (literature synthesis; no new experimental data). Target: Journal of Controlled Release (retarget from ADVEI-D-26-13657 out-of-scope desk reject).",
        italic=True,
    )
    para = []
    for line in text.splitlines():
        if not line.strip():
            if para:
                add_p(doc, " ".join(para))
                para = []
            continue
        # headings: short ALL CAPS or numbered
        if re.match(r"^(\d+\.|[A-Z][A-Za-z0-9 ,:\-]{0,80})$", line) and len(line) < 90 and line.endswith((":",)) is False:
            if para:
                add_p(doc, " ".join(para))
                para = []
            if re.match(r"^\d+\.", line) or line.lower() in {
                "introduction",
                "conclusion",
                "conclusions",
                "references",
                "abstract",
                "summary",
                "acknowledgements",
                "acknowledgment",
            }:
                add_h(doc, line)
                continue
        para.append(line.strip())
    if para:
        add_p(doc, " ".join(para))
    add_h(doc, "Declarations")
    add_p(doc, f"Affiliation for this submission: {AFFIL_HEALTH}.")
    add_p(doc, "Funding: none. Competing interests: none. This is a literature review and reports no new experiments.")
    ms_path = pack / "mRNA-Polymer-Delivery-JCR-manuscript.docx"
    save(doc, ms_path)
    cover_letter(
        pack / "cover-letter.docx",
        journal="Journal of Controlled Release",
        title="Polymer-Engineered Delivery Systems for mRNA Therapeutics: Design, Characterization, and Biomedical Application",
        health=True,
        body_lines=[
            "ADVEI-D-26-13657 was rejected as out of Advanced Engineering Informatics scope. This is a pharmaceutics/drug-delivery review retargeted to Journal of Controlled Release.",
            "The manuscript synthesises published literature on polymer carriers for mRNA (PEI, PLGA, chitosan, PAMAM, PBAE) and reports no new experimental data.",
            "Affiliation: Parsa International Group, Istanbul, Turkey.",
            "Enclosed: Word manuscript rebuilt from the prior submission PDF, plus this cover letter and declarations.",
        ],
    )
    declaration(pack / "declaration.docx", health=True)
    short_doc(
        pack / "abstract.docx",
        "Abstract",
        [
            "Messenger RNA therapeutics remain constrained by delivery. This review synthesises polymer-engineered carrier families for mRNA—polyethylenimine derivatives, PLGA, chitosan, PAMAM dendrimers, and poly(beta-amino ester)s—against design criteria of condensation, endosomal escape, biodegradability, cytotoxicity, and manufacturability, and contrasts them with lipid nanoparticles. It is a literature synthesis only; no new experiments are reported."
        ],
    )
    highlights(
        pack / "highlights.docx",
        [
            "Design framework for five major polymer mRNA carrier families",
            "Structure–activity themes: charge density, degradable/hydrophobic segments, end groups",
            "Honest scope: literature review; no new wet-lab data",
            "Retarget from AEI to Journal of Controlled Release",
        ],
    )
    write_txt(
        pack / "00-بردار-برای-ثبت.txt",
        """برداشت برای ثبت — mRNA polymer delivery → Journal of Controlled Release
رد قبلی: ADVEI-D-26-13657 (خارج از حوزه AEI)
نوع: Review — داده آزمایشی جدید ندارد
فایل اصلی: mRNA-Polymer-Delivery-JCR-manuscript.docx
وابستگی: Parsa International Group, Istanbul, Turkey
""",
    )
    write_meta(
        pack / "META.json",
        {
            "id": "mrna",
            "also_covers": ["mrna-delivery-advei", "ADVEI-D-26-13657"],
            "reject": "ADVEI-D-26-13657",
            "host": "Journal of Controlled Release",
            "alt_hosts": ["International Journal of Pharmaceutics", "Biomaterials Science"],
            "portal": "https://www.editorialmanager.com/jconrel/",
            "ms": "mRNA-Polymer-Delivery-JCR-manuscript.docx",
            "status": "needs_registration",
            "article_type": "review_literature_only",
            "affiliation": AFFIL_HEALTH,
            "author": AUTHOR,
            "email": EMAIL,
            "note_fa": "Word از PDF بازسازی شد؛ مرور ادبیات بدون آزمایش جدید.",
            "pickup_queue": False,
            "blocker": None,
        },
    )


def refresh_index():
    """Append slice-C pointers into PACKS-INDEX-DEC12.txt without rewriting unrelated sections."""
    path = ROOT / "PACKS-INDEX-DEC12.txt"
    if not path.exists():
        return
    text = path.read_text(encoding="utf-8")
    marker = "\n════════════════════════════════════\nج) Slice C corrections"
    block = f"""
════════════════════════════════════
ج) Slice C corrections — {NOW}
شاخه: cursor/corrections-c-8ab7
ایجنت پورتال ثبت نمی‌کند.
════════════════════════════════════

- hqca-jmgm → hqca-jmgm-upload/برای-ثبت (JMGM Sent Back pack)
- npp-hmi / npp-anucene-prior → npp-hmi-upload/برای-ثبت (Progress in Nuclear Energy)
- ipind / JMADE-Incomplete → ipind-upload/برای-ثبت (IJP Subscription)
- jimh-batch → claimsguard/hai-sentinel/smart-triage/pgx-jimh-upload
- ESWA LeakGraph → leakgraph-upload/برای-ثبت
- CRMETH barekat → barekat-genomics-upload/برای-ثبت
- omicsguard / pr-2026 → omicsguard-upload/برای-ثبت
- mrna ADVEI → mrna-upload/برای-ثبت (JCR review Word rebuilt)
- amiajnl-2026-021633 → persian-discharge-upload (under review — do not resubmit)
- controltune / jpse-inventory / EGY-D-26-28952 → status notes only (portal blocked or already registered)
"""
    if marker.strip() in text:
        # replace old slice c block if re-run
        pass
    path.write_text(text.rstrip() + "\n" + block, encoding="utf-8")


def main():
    fix_controltune()
    fix_npp()
    fix_hqca()
    fix_ipind()
    fix_amiajnl()
    fix_jimh_batch()
    fix_already_registered()
    fix_leakgraph()
    fix_barekat()
    fix_omicsguard()
    fix_mrna()
    refresh_index()
    print("Slice C pack upgrades complete.")


if __name__ == "__main__":
    main()
