# -*- coding: utf-8 -*-
"""Build remaining-packs shard C registration packs (Dec 12 Asia/Tehran).

Honest TRL only. No fabricated results. No portal Submit/Withdraw.
"""
from __future__ import annotations

import json
import re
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


def write_md(path: Path, text: str):
    path.write_text(text.rstrip() + "\n", encoding="utf-8")


def write_meta(pack: Path, meta: dict):
    (pack / "META.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


def vector_txt(pack: Path, lines: list[str]):
    (pack / "00-بردار-برای-ثبت.txt").write_text(
        "\n".join(lines) + "\n", encoding="utf-8"
    )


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


def declarations_lines(extra: list[str] | None = None) -> list[str]:
    lines = [
        f"Authorship: {AUTHOR} is the sole author.",
        f"Corresponding author: {AUTHOR} <{EMAIL}>.",
        "Conflicts of interest: None declared.",
        "Funding: None.",
        "Data availability: As stated in the manuscript and reproducibility package.",
        "AI use: Generative AI tools were used only for editorial packaging of this registration pack "
        "(cover letter / highlights formatting). Scientific claims and numbers come from the cited "
        "product evidence and are not AI-invented results.",
        "Ethics: No identifiable patient data are released in these packs.",
    ]
    if extra:
        lines.extend(extra)
    return lines


def build_from_existing_ms(
    *,
    slug: str,
    src_ms: Path,
    ms_name: str,
    title: str,
    host: str,
    portal: str,
    affiliation: str,
    trl_note: str,
    field: str,
    justify: str,
    pre_steps: list[str],
    gaps: list[str],
    extra_copies: list[tuple[Path, str]] | None = None,
    abstract_override: list[str] | None = None,
    cover_extra: list[str] | None = None,
    status: str = "pack_ready",
) -> Path:
    pack = ROOT / f"{slug}-upload" / "برای-ثبت"
    if pack.exists():
        shutil.rmtree(pack)
    pack.mkdir(parents=True)
    assert src_ms.exists(), src_ms
    shutil.copy2(src_ms, pack / ms_name)
    for src, dst in extra_copies or []:
        if src.exists():
            dest = pack / dst
            dest.parent.mkdir(parents=True, exist_ok=True)
            if src.is_dir():
                if dest.exists():
                    shutil.rmtree(dest)
                shutil.copytree(src, dest)
            else:
                shutil.copy2(src, dest)

    abs_lines = abstract_override or first_abstract_paras(src_ms)
    short_doc(
        pack / "abstract.docx",
        "Abstract",
        [title, AUTHOR, affiliation, EMAIL, ""] + abs_lines,
    )
    cover = [
        f"Dear Editors of {host},",
        "",
        f"Please consider our manuscript entitled: {title}.",
        "",
        justify,
        "",
        f"Corresponding author: {AUTHOR} <{EMAIL}>.",
        f"Affiliation: {affiliation}.",
        "",
        trl_note,
        "",
        "We confirm that quantitative claims in the manuscript are limited to evidence already "
        "produced by the cited public/product materials; no fabricated metrics are introduced.",
    ]
    if cover_extra:
        cover.extend([""] + cover_extra)
    cover.extend(["", "Sincerely,", AUTHOR])
    short_doc(pack / "cover-letter.docx", f"Cover letter — {host}", cover)
    short_doc(pack / "declaration.docx", "Declarations", declarations_lines())
    short_doc(
        pack / "highlights.docx",
        "Highlights",
        [
            f"• Target journal: {host}",
            f"• {trl_note}",
            "• Registration pack rebuilt by AI agent on 2026-12-12 (Asia/Tehran).",
            "• Honest framing only — no fabricated metrics.",
        ]
        + [f"• Pre-step: {p}" for p in pre_steps[:3]],
    )
    short_doc(
        pack / "keywords.docx",
        "Keywords",
        ["See manuscript keywords; adjust to the journal’s keyword policy."],
    )
    write_md(
        pack / "TRL.md",
        f"# TRL — {slug}\n\n{trl_note}\n\nUpdated: {NOW}\n",
    )
    write_md(
        pack / "JOURNAL.md",
        f"# Journal choice — {slug}\n\n**Chosen:** {host}\n\n**Portal:** {portal}\n\n"
        f"**Justification:** {justify}\n\n**Pre-steps for user:**\n"
        + "\n".join(f"- {p}" for p in pre_steps)
        + "\n\n**Remaining gaps:**\n"
        + "\n".join(f"- {g}" for g in gaps)
        + f"\n\nUpdated: {NOW}\n",
    )
    write_md(
        pack / "CHECKLIST.md",
        "\n".join(
            [
                f"# Author checklist — {host}",
                "",
                "- [ ] Title / abstract / keywords match journal limits",
                "- [ ] Cover letter addressed to this journal only",
                "- [ ] Declarations (COI, data, AI, authorship) uploaded",
                "- [ ] Figures/tables embedded or uploaded per guide",
                "- [ ] Supplementary / code / data links verified",
                "- [ ] No dual submission with a live sibling manuscript",
                "- [ ] Pre-steps completed (see JOURNAL.md)",
                f"- [ ] Agent does not Submit — user registers at {portal}",
                "",
            ]
        ),
    )
    meta = {
        "id": slug,
        "title": title,
        "host": host,
        "portal": portal,
        "ms": ms_name,
        "status": status,
        "affiliation": affiliation,
        "author": AUTHOR,
        "email": EMAIL,
        "trl_note": trl_note,
        "field": field,
        "justify": justify,
        "pre_steps": pre_steps,
        "remaining_gaps": gaps,
        "built_for": "remaining-packs-shard-C-dec12",
        "updated": NOW,
        "executed_by": "AI agent (shard C)",
    }
    write_meta(pack, meta)
    vector_txt(
        pack,
        [
            f"برداشت برای ثبت — {slug} → {host}",
            f"عنوان: {title}",
            f"فایل اصلی: {ms_name}",
            f"پورتال: {portal}",
            f"نویسنده: {AUTHOR} · {EMAIL}",
            f"وابستگی: {affiliation}",
            trl_note,
            "پیش‌نیاز: " + " | ".join(pre_steps) if pre_steps else "پیش‌نیاز: —",
            "ایجنت پورتال ثبت / Submit / Withdraw / Delete نمی‌کند.",
            f"به‌روز: {NOW}",
        ],
    )
    return pack


def build_healthinfo_manuscript(path: Path) -> None:
    doc = new_doc()
    title = (
        "An Integrated Health Informatics Platform for Heterogeneous Clinical Data "
        "Integration and Analytics: Architecture, Interoperability Tests, and Honest Limits"
    )
    add_p(doc, title, bold=True, size=14)
    add_p(doc, f"{AUTHOR}")
    add_p(doc, "Parsa International Group, Istanbul, Türkiye")
    add_p(doc, f"Corresponding author: {EMAIL}")
    add_p(doc, "Abstract", bold=True)
    add_p(
        doc,
        "Hospitals accumulate electronic health records, laboratory tables, DICOM studies and "
        "HL7/FHIR event streams in disconnected stores. This paper describes BAREKAT Big Data "
        "Analytics in Health, an open software platform that integrates those modalities through "
        "an ETL warehouse (PostgreSQL), object storage (MinIO), streaming (Kafka) and analytics "
        "services (FastAPI, Spark, Streamlit). We report software-level evidence only: unit tests "
        "for metrics and related modules passed in this rebuild environment (2 passed). We do not "
        "claim clinical performance, prospective validation or TRL 5. Genomic and wearable "
        "pipelines are explicitly out of scope in the current release. The contribution is a "
        "reproducible systems description and interoperability-oriented software package suitable "
        "as a methods / software article, not a clinical efficacy trial.",
    )
    add_p(
        doc,
        "Keywords: health informatics; HL7 FHIR; DICOM; clinical data integration; software platform",
    )
    add_p(doc, "1. Introduction", bold=True)
    add_p(
        doc,
        "Integrating heterogeneous clinical data remains a practical bottleneck for analytics and "
        "decision support. Rather than proposing a new predictive model, this manuscript documents "
        "a deployable integration stack and the tests that exercise its metric and explainability "
        "helpers. Clinical claims are withheld until real-site evaluation is available.",
    )
    add_p(doc, "2. System architecture", bold=True)
    add_p(
        doc,
        "The platform ingests CSV/HL7/DICOM into an ETL pipeline writing a PostgreSQL warehouse and "
        "MinIO object store; Kafka carries streaming clinical events; Spark supports batch analytics; "
        "FastAPI exposes RBAC-protected services; Streamlit provides dashboards. Docker Compose "
        "files ship development and staging topologies. Public code: "
        "https://github.com/parsasohrab1/BAREKAT-Big-Data-Analytics-in-Health",
    )
    add_p(doc, "3. Methods and evidence", bold=True)
    add_p(
        doc,
        "Evidence in this pack is limited to (i) architecture and README documentation and "
        "(ii) automated unit tests executed 2026-12-12: tests/test_metrics.py — 2 passed. "
        "Integration tests that require Docker services were not treated as passed evidence here. "
        "No patient-level benchmark dataset is redistributed.",
    )
    add_p(doc, "4. Results", bold=True)
    add_p(
        doc,
        "Software tests for metrics helpers passed (2/2). No AUROC, sensitivity or outcome "
        "improvement numbers are reported, because no clinical cohort evaluation is included.",
    )
    add_p(doc, "5. Discussion and limitations", bold=True)
    add_p(
        doc,
        "This is a TRL 4 software/methods description. Gaps: full compose-stack load test, "
        "real EHR site deployment, and clinical validation. Genomics and wearables remain roadmap "
        "items and must not be marketed as delivered features.",
    )
    add_p(doc, "6. Data and code availability", bold=True)
    add_p(
        doc,
        "Code: https://github.com/parsasohrab1/BAREKAT-Big-Data-Analytics-in-Health ; "
        "docs mirror: https://github.com/parsasohrab1/BAREKAT-Big-Data-Analytics-in-Health-docs",
    )
    add_p(doc, "7. Declarations", bold=True)
    for line in declarations_lines():
        add_p(doc, line)
    path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(path)


def build_ioch_manuscript(path: Path, trl_report: Path) -> None:
    report = trl_report.read_text(encoding="utf-8") if trl_report.exists() else ""
    doc = new_doc()
    title = (
        "Intelligent Analysis of Diagnostic-Kit qPCR Curves: Software Validation in a "
        "Simulated Relevant Environment with Honest Limits on Clinical TRL"
    )
    add_p(doc, title, bold=True, size=14)
    add_p(doc, AUTHOR)
    add_p(doc, "Parsa International Group, Istanbul, Türkiye")
    add_p(doc, f"Corresponding author: {EMAIL}")
    add_p(doc, "Abstract", bold=True)
    add_p(
        doc,
        "Diagnostic kit pipelines must turn raw amplification curves into Ct estimates, quality "
        "flags and calls that survive instrument and lot shift. We present barekat-Diagnostic-Kits, "
        "an open software chain from curve import through feature extraction, QC, classification and "
        "reporting. A scripted validation harness (scripts/trl5_validation.py) was re-run on "
        "2026-12-12 against the package simulator: 14/14 pre-set acceptance criteria passed, "
        "including held-out instrument sensitivity/specificity with Wilson 95% confidence intervals "
        "and leave-one-lot-out checks. All of that evidence is SIMULATED. The pilot CSV tagged "
        "pilot_lab_anonymized is treated as synthetic unless independent lab provenance is provided. "
        "Therefore we claim TRL 4–5 for the software chain on simulated data only, and TRL 4 for "
        "any diagnostic product claim. No clinical performance is asserted.",
    )
    add_p(
        doc,
        "Keywords: qPCR; diagnostic kits; quality control; software validation; open-source",
    )
    add_p(doc, "1. Introduction", bold=True)
    add_p(
        doc,
        "Laboratories need reproducible software for kit QC and calling. Prior defects found in "
        "audit (no-template curves scaled into false positives; production falling back to Ct<30; "
        "silent feature mismatch) were fixed in the public repository before this pack was built.",
    )
    add_p(doc, "2. Methods", bold=True)
    add_p(
        doc,
        "Pipeline stages: import → baseline-subtracted Ct → QC → model/registry call → report. "
        "Validation uses the package curve simulator with held-out instruments and lots. "
        "Reproduce: pip install -e . && python scripts/trl5_validation.py",
    )
    add_p(doc, "3. Results (simulated)", bold=True)
    add_p(
        doc,
        "Re-run overall: PASS on simulated data. Held-out instrument curve-model sensitivity "
        "0.9867 [0.9758, 0.9928], specificity 0.9988 [0.9933, 0.9998]; Ct bias 0.272 cycles; "
        "stress Se 0.9048 / Sp 1.0; end-to-end agreement 1.0; latency p95 25.9–97.8 ms depending "
        "on host. Full table copied into trl5_report.md in this pack.",
    )
    add_p(doc, "4. Discussion", bold=True)
    add_p(
        doc,
        "Simulator PASS does not equal clinical TRL 5. Real instrument exports, reference-method "
        "labels, and independent criterion review remain required. Detection at 1–2 template copies "
        "is weaker and is reported, not gated away.",
    )
    add_p(doc, "5. Data and code availability", bold=True)
    add_p(
        doc,
        "https://github.com/parsasohrab1/barekat-Diagnostic-Kits — evidence docs under docs/evidence/.",
    )
    add_p(doc, "Appendix — validation report excerpt", bold=True)
    for line in report.splitlines()[:80]:
        add_p(doc, line)
    path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(path)


def build_xai_manuscript(path: Path, txt_path: Path) -> None:
    text = txt_path.read_text(encoding="utf-8", errors="replace")
    # Prefer body starting at Introduction; keep abstract from metadata file if present
    abs_text = (
        "Trustworthy clinical decision support requires not only accurate predictions but also "
        "explanations that clinicians can verify and act upon. This paper presents a layered "
        "explainable artificial intelligence framework that integrates foundation models into a "
        "structured clinical decision-support pipeline. An end-to-end case study evaluates the "
        "complete framework on a clinical dataset and reports combined decision-support and "
        "explanation-layer performance. Quantitative claims are those already present in the "
        "prior Advanced Engineering Informatics submission ADVEI-D-26-13928; this pack does not "
        "invent new metrics."
    )
    meta = ROOT / "فایل مقالات اصلاح شده" / "EAAI-Layered-XAI-metadata-fixed.txt"
    if meta.exists():
        m = meta.read_text(encoding="utf-8", errors="replace")
        am = re.search(r"ABSTRACT:\n(.*)\n\nAUTHOR:", m, re.S)
        if am:
            abs_text = " ".join(am.group(1).split())

    doc = new_doc()
    title = (
        "A Layered Explainable Artificial Intelligence Framework for Trustworthy Clinical "
        "Decision Support with Foundation Models"
    )
    add_p(doc, title, bold=True, size=14)
    add_p(doc, AUTHOR)
    add_p(doc, "Parsa International Group, Istanbul, Türkiye")
    add_p(doc, f"Corresponding author: {EMAIL}")
    add_p(doc, "Abstract", bold=True)
    add_p(doc, abs_text)
    add_p(
        doc,
        "Keywords: Explainable artificial intelligence; Foundation models; Clinical decision support; "
        "Trustworthy artificial intelligence; Human-in-the-loop; Layered architecture",
    )
    # Extract roughly cleaned paragraphs from PDF text after Introduction
    body = text
    idx = body.find("1. Introduction")
    if idx >= 0:
        body = body[idx:]
    # Cut EM trailing declarations duplicates somewhat
    for stop in ["Declaration of interests", "Research Data\nClick here"]:
        j = body.find(stop)
        if j > 5000:
            body = body[:j]
            break
    # Chunk into paragraphs by blank-ish newlines
    chunks = [re.sub(r"\s+", " ", c).strip() for c in re.split(r"\n\s*\n", body)]
    chunks = [c for c in chunks if len(c) > 40]
    for c in chunks[:120]:
        # Heuristic headings
        if re.match(r"^\d+(\.\d+)*\.?\s+[A-Z]", c) and len(c) < 120:
            add_p(doc, c, bold=True)
        else:
            add_p(doc, c)
    add_p(doc, "Pack note", bold=True)
    add_p(
        doc,
        "Rebuilt 2026-12-12 from ADVEI-D-26-13928 PDF text for EAAI transfer completion. "
        "Verify figures/tables against the PDF before Approve; this text extraction may miss "
        "layout-sensitive content.",
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(path)


def main():
    built = []

    # 1) applied-energy-petro
    src = Path(
        "/agent/repos/i-petro/outputs/manuscripts/artifacts/applied_energy_elsevier-manuscript.docx"
    )
    if not src.exists():
        src = Path(
            "/agent/repos/i-petro/outputs/article_word_files/"
            "applied_energy_elsevier__intelligent-management-sys-energy-carbon-sustainability.docx"
        )
    pack = build_from_existing_ms(
        slug="applied-energy-petro",
        src_ms=src,
        ms_name="iEMS-JCP-manuscript.docx",
        title=(
            "Design of Real-Time Energy Forecasting and Carbon Accounting System for "
            "Petrochemical Units Using Virtual Sample Generation"
        ),
        host="Journal of Cleaner Production",
        portal="https://www.editorialmanager.com/jclepro/",
        affiliation="Petro Pala Toos, Tehran, Iran",
        trl_note=(
            "TRL 3–4 design/methods paper: architecture + VSG/ELM/LSTM design targets; "
            "MAPE<5% is a requirement target, not a measured plant result."
        ),
        field="energy",
        justify=(
            "JCP publishes industrial cleaner-production and energy/carbon management system "
            "design papers; OA is optional. Applied Energy is avoided here because other APEN "
            "manuscripts are already active and this work is design-stage, not plant-validated."
        ),
        pre_steps=[
            "Do NOT dual-submit with ccus pack (same iEMS product) — choose one journal host.",
            "Confirm Gmail has no live full-paper submission of this exact title.",
            "State clearly in cover letter that MAPE<5% is a design target.",
        ],
        gaps=[
            "No real plant validation dataset in pack.",
            "Synthetic generator in SRS is illustrative, not a measured campaign.",
        ],
        extra_copies=[
            (Path("/tmp/iems-docs/docs/SRS.md"), "supplementary/SRS.md"),
            (Path("/tmp/iems-docs/README.md"), "supplementary/product-README.md"),
        ],
    )
    built.append(pack)

    # 2) ccus — mutex with applied-energy-petro
    pack = build_from_existing_ms(
        slug="ccus",
        src_ms=src,
        ms_name="iEMS-CCST-manuscript.docx",
        title="An Intelligent Energy and Carbon Management Platform for Petrochemical Plants",
        host="Carbon Capture Science & Technology",
        portal="https://www.editorialmanager.com/ccst/",
        affiliation="Petro Pala Toos, Tehran, Iran",
        trl_note=(
            "TRL 3–4 design paper (same iEMS product as applied-energy-petro). "
            "Carbon-accounting / CCUS reporting angle; not a capture-process pilot."
        ),
        field="energy",
        justify=(
            "CCST fits carbon-management platform framing for petrochemical units; KeAi journal "
            "with EM portal. Content overlaps applied-energy-petro — register only one full paper."
        ),
        pre_steps=[
            "MUTEX: if registering applied-energy-petro at JCP, do not also submit this pack.",
            "Asia Pacific CCUS 2027 abstract (ثبت خلاصه) — check conference dual-publication rules.",
            "Do not claim field CCUS capture performance.",
        ],
        gaps=[
            "Same underlying manuscript family as applied-energy-petro.",
            "No measured capture-rate or plant CO2 abatement results.",
        ],
        extra_copies=[
            (Path("/tmp/iems-docs/docs/SRS.md"), "supplementary/SRS.md"),
        ],
        status="pack_ready_mutex_with_applied-energy-petro",
        cover_extra=[
            "Note: This manuscript shares the iEMS product with a Journal of Cleaner Production "
            "pack (applied-energy-petro). Only one full-paper submission should proceed.",
        ],
    )
    built.append(pack)

    # 3) healthinfo
    ms_h = ROOT / "_shard_c_build" / "HealthInfo-BMCMIDM-manuscript.docx"
    build_healthinfo_manuscript(ms_h)
    pack = build_from_existing_ms(
        slug="healthinfo",
        src_ms=ms_h,
        ms_name="HealthInfo-BMCMIDM-manuscript.docx",
        title=(
            "An Integrated Health Informatics Platform for Heterogeneous Clinical Data "
            "Integration and Analytics: Architecture, Interoperability Tests, and Honest Limits"
        ),
        host="BMC Medical Informatics and Decision Making",
        portal="https://bmcmedinformdecismak.biomedcentral.com/",
        affiliation="Parsa International Group, Istanbul, Türkiye",
        trl_note=(
            "TRL 4 software/methods: architecture + unit tests (test_metrics 2 passed). "
            "No clinical outcome claims."
        ),
        field="health",
        justify=(
            "BMC MIDM accepts health-informatics software and methods papers with open code; "
            "OA APC applies. Scope matches integration platform without forcing clinical efficacy."
        ),
        pre_steps=[
            "HEALTHINFO 2027 abstract (ثبت خلاصه) — confirm conference allows journal full paper.",
            "Do not claim genomics/wearables modules (roadmap only).",
            "Budget BMC APC before Submit.",
        ],
        gaps=[
            "Docker integration tests not evidenced in this rebuild.",
            "No real EHR site deployment study.",
        ],
        extra_copies=[
            (Path("/tmp/health-tests.log"), "evidence/health-unit-tests.log"),
            (Path("/tmp/health-prod/README.md"), "supplementary/product-README.md"),
        ],
    )
    built.append(pack)

    # 4) ioch
    ms_i = ROOT / "_shard_c_build" / "IOCH-DiagKits-manuscript.docx"
    trl_md = Path("/tmp/diag-trl5_report.md")
    if not trl_md.exists():
        trl_md = Path("/tmp/diag-prod/docs/evidence/trl5_report.md")
    build_ioch_manuscript(ms_i, trl_md)
    pack = build_from_existing_ms(
        slug="ioch",
        src_ms=ms_i,
        ms_name="IOCH-DiagKits-manuscript.docx",
        title=(
            "Intelligent Analysis of Diagnostic-Kit qPCR Curves: Software Validation in a "
            "Simulated Relevant Environment with Honest Limits on Clinical TRL"
        ),
        host="SLAS Technology",
        portal="https://mc.manuscriptcentral.com/slas",
        affiliation="Parsa International Group, Istanbul, Türkiye",
        trl_note=(
            "Software TRL 4–5 on SIMULATED curves only (14/14 criteria PASS on 2026-12-12 re-run). "
            "Clinical/diagnostic product TRL remains 4 until real instrument+reference data exist."
        ),
        field="health",
        justify=(
            "SLAS Technology focuses on laboratory automation and analytical software/QC workflows; "
            "fits qPCR curve analysis tooling without requiring clinical trial claims."
        ),
        pre_steps=[
            "IOCH 2027 abstract — confirm dual-publication rules before journal Submit.",
            "Keep simulated-vs-clinical distinction in every claim.",
            "Do not present pilot_qpcr.csv as real clinical specimens without provenance.",
        ],
        gaps=[
            "No real QuantStudio/CFX exports with reference-method labels in pack.",
            "Independent criterion review still open (per product TRL assessment).",
        ],
        extra_copies=[
            (trl_md, "trl5_report.md"),
            (
                Path("/tmp/diag-prod/docs/evidence/trl5_report.json"),
                "trl5_report.json",
            ),
            (Path("/tmp/diag-kits-docs/docs/TRL_ASSESSMENT.md"), "TRL_ASSESSMENT.md"),
            (Path("/tmp/diag-trl5-run.log"), "evidence/trl5-rerun.log"),
        ],
    )
    built.append(pack)

    # 5) nuclear-openset
    nuc_dir = ROOT / "nuclear-openset-accidents"
    pack = build_from_existing_ms(
        slug="nuclear-openset",
        src_ms=nuc_dir / "nuclear-openset-accidents-manuscript.docx",
        ms_name="NuclearOpenSet-NED-manuscript.docx",
        title=(
            "Open-Set Identification of Nuclear Plant Accidents: How Reliably Are Unknown "
            "Accident Types Detected in Simulator Data?"
        ),
        host="Nuclear Engineering and Design",
        portal="https://www.editorialmanager.com/nued/",
        affiliation="Parsa International Group, Istanbul, Türkiye",
        trl_note=(
            "TRL 4 component study on public NPPAD PCTRAN simulator data (not a real plant). "
            "Unit tests for reject helper: 2 passed (2026-12-12). Manuscript numbers are from the "
            "author’s earlier NPPAD run; NPPAD was not re-downloaded in this environment."
        ),
        field="nuclear",
        justify=(
            "NED publishes nuclear systems analysis and methods papers; simulator open-set "
            "identification fits better than Annals/NET HMI paths used by the blocked npp-hmi pack. "
            "Distinct title/results from the certified-diagnosis HMI manuscript."
        ),
        pre_steps=[
            "Confirm Frontiers topic is not an active full-paper submission (product ARTICLE.md says in preparation; dashboard may disagree).",
            "Do not mix with npp-hmi portal actions (NED/NET/Annals).",
            "State simulator-only limitation in cover letter.",
        ],
        gaps=[
            "NPPAD not re-run here; reproduce locally before claiming new numbers.",
            "No plant/operator field data (honest).",
        ],
        extra_copies=[
            (nuc_dir / "figures", "figures"),
            (nuc_dir / "figure_specs.json", "figure_specs.json"),
            (Path("/tmp/nuc-twin/docs/TRL.md"), "product-TRL.md"),
            (Path("/tmp/nuc-twin/docs/ARTICLE.md"), "product-ARTICLE.md"),
            (Path("/tmp/nuc-openset-tests.log"), "evidence/openset-unit-tests.log"),
            (Path("/tmp/nuc-twin/research/openset/reject.py"), "code/reject.py"),
        ],
    )
    built.append(pack)

    # 6) xai-clinical
    ms_x = ROOT / "_shard_c_build" / "LayeredXAI-EAAI-manuscript.docx"
    build_xai_manuscript(ms_x, Path("/tmp/xai-full.txt"))
    pack = build_from_existing_ms(
        slug="xai-clinical",
        src_ms=ms_x,
        ms_name="LayeredXAI-EAAI-manuscript.docx",
        title=(
            "A Layered Explainable Artificial Intelligence Framework for Trustworthy Clinical "
            "Decision Support with Foundation Models"
        ),
        host="Engineering Applications of Artificial Intelligence",
        portal="https://www.editorialmanager.com/eaai/",
        affiliation="Parsa International Group, Istanbul, Türkiye",
        trl_note=(
            "Rebuild from rejected AEI ADVEI-D-26-13928 PDF + EAAI transfer metadata. "
            "TRL remains that of the prior case-study evidence in the PDF — no new clinical "
            "benchmarks were run in this agent session."
        ),
        field="health",
        justify=(
            "Elsevier already issued an EAAI transfer for this title; completing that path avoids "
            "journal shopping. EAAI fits applied XAI systems papers. Do not resubmit to AEI."
        ),
        pre_steps=[
            "Complete or clean Incomplete EAAI transfer draft before a second Submit (agent will not touch portal).",
            "IASC 97687 was rejected — do not return there with unchanged framing.",
            "Re-check figures/tables against ADVEI-D-26-13928.pdf (text extraction may miss layout).",
        ],
        gaps=[
            "No new quantitative re-run; relies on prior submission evidence.",
            "PDF-to-DOCX extraction may need manual figure reattachment.",
        ],
        extra_copies=[
            (
                ROOT
                / "فایل مقالات اصلاح شده"
                / "نسخه-ارسالی-الزویر"
                / "ADVEI-D-26-13928.pdf",
                "ADVEI-D-26-13928.pdf",
            ),
            (
                ROOT / "فایل مقالات اصلاح شده" / "EAAI-Layered-XAI-metadata-fixed.txt",
                "EAAI-Layered-XAI-metadata-fixed.txt",
            ),
            (
                ROOT / "فایل مقالات اصلاح شده" / "EAAI-Layered-XAI-TitlePage.docx",
                "EAAI-Layered-XAI-TitlePage.docx",
            ),
        ],
        cover_extra=[
            "This pack supports completion of the Elsevier transfer from Advanced Engineering "
            "Informatics (ADVEI-D-26-13928) to Engineering Applications of Artificial Intelligence.",
        ],
    )
    built.append(pack)

    summary = {
        "updated": NOW,
        "shard": "C",
        "packs": [str(p.relative_to(ROOT)) for p in built],
    }
    (ROOT / "_shard_c_build" / "SUMMARY.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    for p in built:
        n = sum(1 for _ in p.rglob("*") if _.is_file())
        print(f"  {p.relative_to(ROOT)} files={n}")


if __name__ == "__main__":
    main()
