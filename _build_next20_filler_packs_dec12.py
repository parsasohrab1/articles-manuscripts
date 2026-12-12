# -*- coding: utf-8 -*-
"""Build registration packs for next-20 filler manuscripts (Dec 12).

Executed by AI agent. Honest TRL only — copies existing manuscripts; no fabricated
results. No portal Submit/Withdraw.
"""
from __future__ import annotations

import json
import shutil
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt

ROOT = Path(__file__).resolve().parent
TEHRAN = ZoneInfo("Asia/Tehran")
NOW = datetime.now(TEHRAN).strftime("%Y-%m-%d %H:%M Asia/Tehran")
AUTHOR = "Mohammad Parsa Sohrabi"
EMAIL = "oil.ms.sohrabi@gmail.com"

# Closest-to-ready product manuscripts → upload packs (fill next-20 beyond already-ready)
FILLERS = [
    {
        "slug": "srmg-melt-index",
        "src_dir": "srmg-melt-index-soft-sensor",
        "src_ms": "srmg-melt-index-soft-sensor-manuscript.docx",
        "ms_name": "MeltIndex-SoftSensor-manuscript.docx",
        "title": "Soft Sensing of Melt Index in Multi-Grade Polyethylene Production: Benchmarking against the Last-Laboratory-Value Baseline",
        "host": "Computers & Chemical Engineering",
        "portal": "https://www.editorialmanager.com/cage/",
        "affiliation": "Petro Pala Toos, Tehran, Iran",
        "trl_note": "TRL4 — plant soft-sensor study; numbers only from existing manuscript/product evidence.",
        "field": "process",
    },
    {
        "slug": "explainguard",
        "src_dir": "explainguard-saliency-faithfulness",
        "src_ms": "explainguard-saliency-faithfulness-manuscript.docx",
        "ms_name": "ExplainGuard-faithfulness-manuscript.docx",
        "title": "ExplainGuard: Faithfulness Testing of Saliency Maps on Chest X-Rays, and Why Gradient Explanations Can Be Worse than Random",
        "host": "Computers in Biology and Medicine",
        "portal": "https://www.editorialmanager.com/cbm/",
        "affiliation": "Parsa International Group, Istanbul, Turkey",
        "trl_note": "TRL4 — public chest X-ray faithfulness audit; no new clinical claims.",
        "field": "health",
    },
    {
        "slug": "apexasset",
        "src_dir": "apexasset-rul-lower-bound",
        "src_ms": "apexasset-rul-lower-bound-manuscript.docx",
        "ms_name": "ApexAsset-RUL-manuscript.docx",
        "title": "A Conservative Lower Bound on Remaining Useful Life as an Add-On to an Asset Life-Cycle Digital Twin: Evidence from NASA IMS Bearing Data",
        "host": "Reliability Engineering & System Safety",
        "portal": "https://www.editorialmanager.com/jress/",
        "affiliation": "Petro Pala Toos, Tehran, Iran",
        "trl_note": "TRL4 — NASA IMS public bearings; conservative lower-bound framing only.",
        "field": "process",
    },
    {
        "slug": "fidps",
        "src_dir": "fidps-log-zonation",
        "src_ms": "fidps-log-zonation-manuscript.docx",
        "ms_name": "FIDPS-LogZonation-manuscript.docx",
        "title": "Log Zonation by Change-Point Segmentation for Drilling and Completion Data: A Neutral Result on Eight SEG 2016 Wells",
        "host": "Computers & Geosciences",
        "portal": "https://www.editorialmanager.com/cageo/",
        "affiliation": "Petro Pala Toos, Tehran, Iran",
        "trl_note": "TRL4 — SEG 2016 public wells; neutral/negative-result honesty retained.",
        "field": "energy",
    },
    {
        "slug": "qrng-audit",
        "src_dir": "qrng-audit-quantics",
        "src_ms": "qrng-position-bias-manuscript.docx",
        "ms_name": "QRNG-Audit-manuscript.docx",
        "title": "Position-dependent bias limits randomness extraction in public bit sequences from nine IBM quantum computers",
        "host": "Quantum Information Processing",
        "portal": "https://www.editorialmanager.com/qinp/",
        "affiliation": "Parsa International Group, Istanbul, Turkey",
        "trl_note": "TRL4 — public IBM QPU bitstreams; results.json copied when present.",
        "field": "quantum",
        "extra_copy": [("qrng-audit-quantics/results/results.json", "results.json")],
    },
    {
        "slug": "readmitcal",
        "src_dir": "readmitcal-readmission",
        "src_ms": "readmitcal-readmission-manuscript.docx",
        "ms_name": "ReadmitCal-manuscript.docx",
        "title": "ReadmitCal: Are 30-Day Readmission Models for Patients with Diabetes Already Calibrated? A Negative Result on 69,990 Patients",
        "host": "BMC Medical Informatics and Decision Making",
        "portal": "https://bmcmedinformdecismak.biomedcentral.com/",
        "affiliation": "Parsa International Group, Istanbul, Turkey",
        "trl_note": "TRL4 — public diabetes readmission set; negative-result calibration honesty.",
        "field": "health",
    },
    {
        "slug": "wearshift",
        "src_dir": "wearshift-har-splits",
        "src_ms": "wearshift-har-splits-manuscript.docx",
        "ms_name": "WearShift-HAR-manuscript.docx",
        "title": "Random Splits Overstate Wearable Activity Recognition: Per-Subject Accuracy on UCI HAR",
        "host": "Sensors",
        "portal": "https://www.mdpi.com/journal/sensors",
        "affiliation": "Parsa International Group, Istanbul, Turkey",
        "trl_note": "TRL4 — UCI HAR public data; split-protocol critique only.",
        "field": "health",
    },
    {
        "slug": "stretchwatch",
        "src_dir": "stretchwatch-hf-reference",
        "src_ms": "stretchwatch-hf-reference-manuscript.docx",
        "ms_name": "StretchWatch-HF-manuscript.docx",
        "title": "StretchWatch: Loss of the Hartree–Fock Reference along Bond-Stretching Curves, with Relevance to Quantum Energy Materials",
        "host": "Journal of Chemical Theory and Computation",
        "portal": "https://pubs.acs.org/journal/jctcce",
        "affiliation": "Parsa International Group, Istanbul, Turkey",
        "trl_note": "TRL4 — computational chemistry reference study; no fabricated energies.",
        "field": "quantum",
    },
    {
        "slug": "qshot",
        "src_dir": "qshot-allocation",
        "src_ms": "qshot-allocation-manuscript.docx",
        "ms_name": "QShot-Allocation-manuscript.docx",
        "title": "Shot-Budget Allocation for Pauli-Sum Observables: A Simulation Study of Weighted Allocation and Classical Shadows",
        "host": "Quantum Information Processing",
        "portal": "https://www.editorialmanager.com/qinp/",
        "affiliation": "Parsa International Group, Istanbul, Turkey",
        "trl_note": "TRL4 — simulation study; classical-shadow comparison only.",
        "field": "quantum",
    },
    {
        "slug": "qgrid",
        "src_dir": "qgrid-qaoa-islanding",
        "src_ms": "qgrid-qaoa-islanding-manuscript.docx",
        "ms_name": "QGrid-QAOA-manuscript.docx",
        "title": "QAOA for Splitting a Power Network into Two Islands: A Comparison with Greedy and Spectral Partitioning on the IEEE 14-Bus Case",
        "host": "Electric Power Systems Research",
        "portal": "https://www.editorialmanager.com/epsr/",
        "affiliation": "Petro Pala Toos, Tehran, Iran",
        "trl_note": "TRL4 — IEEE 14-bus simulation; no field SCADA claims.",
        "field": "energy",
    },
    {
        "slug": "isci-clinical",
        "src_dir": "isci-clinical-calibration",
        "src_ms": "isci-clinical-calibration-manuscript.docx",
        "ms_name": "ISCI-ClinicalCalibration-manuscript.docx",
        "title": "Post-hoc probability calibration on small clinical tabular data: a repeated cross-validation study of four calibrators, five classifiers and honest uncertainty",
        "host": "BMC Medical Informatics and Decision Making",
        "portal": "https://bmcmedinformdecismak.biomedcentral.com/",
        "affiliation": "Parsa International Group, Istanbul, Turkey",
        "trl_note": "TRL4 — small clinical tabular calibration study; honest uncertainty.",
        "field": "health",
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


def add_p(doc, text, *, bold=False, size=12):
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


def first_abstract_paras(ms_path: Path, limit: int = 8) -> list[str]:
    try:
        doc = Document(str(ms_path))
        paras = [p.text.strip() for p in doc.paragraphs if p.text.strip()]
    except Exception:
        return ["See manuscript abstract."]
    out = []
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
            if len(out) >= limit:
                break
    return out or paras[1:4] or ["See manuscript."]


def build_one(cfg: dict) -> Path:
    src = ROOT / cfg["src_dir"] / cfg["src_ms"]
    if not src.exists():
        raise FileNotFoundError(src)
    pack = ROOT / f"{cfg['slug']}-upload" / "برای-ثبت"
    if pack.exists():
        shutil.rmtree(pack)
    pack.mkdir(parents=True)

    ms_dst = pack / cfg["ms_name"]
    shutil.copy2(src, ms_dst)

    for src_rel, dst_name in cfg.get("extra_copy") or []:
        sp = ROOT / src_rel
        if sp.exists():
            shutil.copy2(sp, pack / dst_name)

    abs_lines = first_abstract_paras(src)
    short_doc(
        pack / "abstract.docx",
        "Abstract",
        [cfg["title"], AUTHOR, cfg["affiliation"], EMAIL, ""] + abs_lines,
    )
    short_doc(
        pack / "cover-letter.docx",
        f"Cover letter — {cfg['host']}",
        [
            f"Dear Editors of {cfg['host']},",
            "",
            f"Please consider our manuscript: {cfg['title']}.",
            "",
            f"Corresponding author: {AUTHOR} <{EMAIL}>.",
            f"Affiliation: {cfg['affiliation']}.",
            "",
            cfg["trl_note"],
            "",
            "We confirm the work uses only existing public/product evidence already in the manuscript; no fabricated results.",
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
            "Conflicts of interest: None declared.",
            "Data availability: As stated in the manuscript.",
            "Author contributions: Conceptualization, methodology, writing — Mohammad Parsa Sohrabi.",
        ],
    )
    short_doc(
        pack / "highlights.docx",
        "Highlights",
        [
            f"• Target journal: {cfg['host']}",
            f"• {cfg['trl_note']}",
            "• Registration pack rebuilt by AI agent on 2026-12-12 (Asia/Tehran).",
            "• Honest framing only — no fabricated metrics.",
        ],
    )

    meta = {
        "id": cfg["slug"],
        "host": cfg["host"],
        "portal": cfg["portal"],
        "ms": cfg["ms_name"],
        "status": "ready_to_register",
        "affiliation": cfg["affiliation"],
        "author": AUTHOR,
        "email": EMAIL,
        "trl_note": cfg["trl_note"],
        "source_manuscript": str(Path(cfg["src_dir"]) / cfg["src_ms"]),
        "built_for": "next-20-packs-dec12",
        "note_fa": "پک تکمیل‌شده برای دسته ۲۰تایی بعدی — فقط شواهد موجود؛ بدون ساخت نتیجه.",
        "updated": NOW,
        "executed_by": "AI agent",
    }
    (pack / "META.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    (pack / "00-بردار-برای-ثبت.txt").write_text(
        "\n".join(
            [
                f"برداشت برای ثبت — {cfg['slug']} → {cfg['host']}",
                f"فایل اصلی: {cfg['ms_name']}",
                f"پورتال: {cfg['portal']}",
                f"نویسنده: {AUTHOR} · {EMAIL}",
                f"وابستگی: {cfg['affiliation']}",
                cfg["trl_note"],
                "ایجنت پورتال ثبت نمی‌کند.",
                f"به‌روز: {NOW}",
            ]
        )
        + "\n",
        encoding="utf-8",
    )
    return pack


def main():
    built = []
    for cfg in FILLERS:
        pack = build_one(cfg)
        n = sum(1 for _ in pack.rglob("*") if _.is_file())
        built.append({"slug": cfg["slug"], "pack": str(pack.relative_to(ROOT)), "files": n, "host": cfg["host"]})
        print(f"built {cfg['slug']}: {n} files → {pack}")
    out = ROOT / "_next20_filler_built.json"
    out.write_text(json.dumps({"updated": NOW, "built": built}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(built, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
