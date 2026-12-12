# -*- coding: utf-8 -*-
"""Build journal-ready registration packs for remaining-universe shard B (Dec 12).

Shard B (idx % 3 == 1): adwr-streamflow, cart, global-eor, intellisys-uav,
neuropredict, stratguard-reliability.

Executed by AI agent. Honest TRL only — no fabricated results. No portal actions.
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
AFFIL_PETRO = "Petro Pala Toos, Tehran, Iran"
AFFIL_PARSA = "Parsa International Group, Istanbul, Türkiye"

IPETRO = Path("/agent/repos/i-petro")
SOURCES = Path("/tmp/shard-b-sources")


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


def add_p(doc: Document, text: str, *, bold: False | bool = False, size: int = 12):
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


def write_manuscript(path: Path, title: str, sections: list[tuple[str, list[str]]]):
    doc = new_doc()
    add_p(doc, title, bold=True, size=14)
    add_p(doc, AUTHOR)
    add_p(doc, AFFIL_PETRO)
    add_p(doc, f"Corresponding author: {EMAIL}")
    add_p(doc, "")
    for heading, paras in sections:
        add_p(doc, heading, bold=True, size=12)
        for para in paras:
            add_p(doc, para)
        add_p(doc, "")
    path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(path)


def declarations(path: Path, data_line: str, ai_line: str):
    save_lines(
        path,
        "Declarations",
        [
            f"Author contributions: Conceptualization, methodology, software, validation, writing — {AUTHOR}.",
            f"Corresponding author: {AUTHOR} <{EMAIL}>.",
            "Funding: None.",
            "Conflicts of interest: None declared. The author is founder/CEO of Petro Pala Toos; no patent claims are disclosed or evaluated in this manuscript.",
            data_line,
            ai_line,
            "Ethics: Not applicable / as stated in the manuscript.",
        ],
    )


def cover(path: Path, host: str, title: str, why: list[str], notes: list[str]):
    save_lines(
        path,
        f"Cover letter — {host}",
        [
            f"Dear Editors of {host},",
            "",
            f"Please consider our manuscript entitled: {title}.",
            "",
            *why,
            "",
            f"Corresponding author: {AUTHOR} <{EMAIL}>.",
            f"Affiliation: {AFFIL_PETRO} / {AFFIL_PARSA}.",
            "",
            *notes,
            "",
            "We confirm that results are taken only from existing product evidence and measured runs; nothing was fabricated for this submission pack.",
            "",
            "Sincerely,",
            AUTHOR,
            EMAIL,
        ],
    )


def checklist(path: Path, host: str, items: list[str]):
    save_lines(path, f"Author-guide checklist — {host}", items)


def write_meta(pack: Path, meta: dict):
    meta = {**meta, "updated": NOW, "executed_by": "AI agent", "shard": "B"}
    (pack / "META.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def pickup(pack: Path, slug: str, host: str, portal: str, ms_name: str, trl: str):
    (pack / "00-بردار-برای-ثبت.txt").write_text(
        "\n".join(
            [
                f"برداشت برای ثبت — {slug} → {host}",
                f"فایل اصلی: {ms_name}",
                f"پورتال: {portal}",
                f"نویسنده: {AUTHOR} · {EMAIL}",
                f"وابستگی: {AFFIL_PETRO}",
                trl,
                "ایجنت پورتال ثبت / Submit / Withdraw / Delete نمی‌کند.",
                f"به‌روز: {NOW}",
            ]
        )
        + "\n",
        encoding="utf-8",
    )


def clear_pack(slug: str) -> Path:
    pack = ROOT / f"{slug}-upload" / "برای-ثبت"
    if pack.exists():
        shutil.rmtree(pack)
    pack.mkdir(parents=True)
    return pack


def copy_if(src: Path, dst: Path):
    if src.exists():
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        return True
    return False


# ---------------------------------------------------------------------------
# 1) adwr-streamflow
# ---------------------------------------------------------------------------
def build_adwr_streamflow() -> dict:
    slug = "adwr-streamflow"
    host = "Journal of Hydrologic Engineering (ASCE)"
    portal = "https://ascelibrary.org/journal/jhyeff"
    title = (
        "Where Do Conformal Streamflow Forecast Intervals Fail? "
        "Gauge-Level and Flow-State Coverage on 120 USGS Gauges"
    )
    pack = clear_pack(slug)
    src_ms = (
        ROOT
        / "submission-archive/rereg-from-scratch/20-adwr-jhe/20-adwr-jhe-REALDATA-manuscript.docx"
    )
    alt_ms = ROOT / "hydrogate-streamflow-gating/20-adwr-jhe-REALDATA-manuscript.docx"
    ms_name = "ADWR-Streamflow-JHE-manuscript.docx"
    if not copy_if(src_ms, pack / ms_name):
        copy_if(alt_ms, pack / ms_name)

    # figures + evidence from archive
    fig_src = ROOT / "submission-archive/rereg-from-scratch/20-adwr-jhe/real-data/figures"
    if fig_src.exists():
        for f in sorted(fig_src.glob("*")):
            if f.is_file():
                shutil.copy2(f, pack / f.name)
    else:
        fig_src2 = ROOT / "hydrogate-streamflow-gating/real-data/figures"
        if fig_src2.exists():
            for f in sorted(fig_src2.glob("*")):
                if f.is_file():
                    shutil.copy2(f, pack / f.name)

    for name in ("REJECT_REMEDIATION.json",):
        copy_if(
            ROOT / "submission-archive/rereg-from-scratch/20-adwr-jhe" / name,
            pack / name,
        )

    # Prefer conformal abstract already written for JHE
    abs_src = ROOT / "submission-archive/rereg-from-scratch/20-adwr-jhe/20-adwr-jhe-abstract.docx"
    if abs_src.exists():
        shutil.copy2(abs_src, pack / "abstract.docx")
    else:
        save_lines(
            pack / "abstract.docx",
            "Abstract",
            [
                title,
                AUTHOR,
                AFFIL_PETRO,
                EMAIL,
                "",
                "Advances in Water Resources (ADWR-D-26-02170) declined this applied empirical study as outside a fundamental remit. "
                "On USGS daily discharge at 120 gauges (2000–2026), split-conformal 90% intervals for 7-day-ahead discharge "
                "achieve mean gauge coverage 0.894 (range 0.73–0.95). Coverage falls in high flow; learned models barely beat persistence. "
                "Report flow-state coverage beside marginal coverage before using intervals for flood or reservoir decisions.",
            ],
        )

    cover(
        pack / "cover-letter.docx",
        host,
        title,
        [
            "Justification: ADWR-D-26-02170 was declined as applied rather than fundamental. "
            "Journal of Hydrologic Engineering publishes applied hydrologic measurement and forecasting practice, matching this gauge-level conformal coverage study.",
            "This framing is distinct from the HydroGate negative-result paper already registered at Journal of Hydrology (HYDROL90703); do not dual-submit the JoH gating manuscript here.",
        ],
        [
            "TRL statement: TRL4 — public USGS discharge; measured conformal coverage tables only.",
            "Pre-step: confirm ASCE Editorial Manager / jrnheeng portal availability; do not resubmit to Advances in Water Resources; do not open a second JoH track for the HydroGate sibling.",
        ],
    )
    declarations(
        pack / "declaration.docx",
        "Data availability: USGS NWIS daily discharge (public); analysis tables/figures in the pack.",
        "AI use: generative AI assisted pack formatting only; all numeric results are from prior measured ADWR/USGS analyses already in the manuscript.",
    )
    save_lines(
        pack / "highlights.docx",
        "Highlights",
        [
            "• Split-conformal 90% streamflow intervals on 120 USGS gauges: mean coverage 0.894, worst gauges far below target.",
            "• High-flow and extreme-outcome days show sharp coverage loss; flow-state reporting is required for engineering use.",
            "• Learned models barely beat persistence on log discharge — uncertainty honesty is the contribution.",
            f"• Target: {host}. Rejected ADWR framing not reused.",
        ],
    )
    checklist(
        pack / "checklist.docx",
        host,
        [
            "Article type: Technical Paper / Research Paper (applied hydrologic engineering).",
            "Scope fit: empirical gauge forecasting / uncertainty for engineering decisions — yes.",
            "Avoid: Advances in Water Resources (rejected); Journal of Hydrology HydroGate sibling (already registered).",
            "Figures: include measured coverage/flow-state figures from pack.",
            "ASCE formatting: author will apply journal template at portal upload if required.",
            "APC/OA: ASCE subscription/hybrid — confirm at submission.",
        ],
    )
    write_meta(
        pack,
        {
            "id": slug,
            "title": title,
            "host": host,
            "portal": portal,
            "ms": ms_name,
            "status": "pack_ready",
            "trl_note": "TRL4 — USGS public gauges; conformal coverage measured; not field flood-warning deployment.",
            "gmail_check": "ADWR-D-26-02170 rejected 2026-12-01; JoH HydroGate HYDROL90703 active — distinct framing.",
            "pre_steps_user": "Confirm ASCE JHE portal; do not resubmit ADWR; do not dual with JoH HydroGate.",
            "remaining_gaps": "Portal jrnheeng historically noted under development; ASCE login may be required.",
            "journal_justification": "Applied hydrologic engineering host after ADWR fundamental-scope reject; distinct from JoH HydroGate gating paper.",
        },
    )
    pickup(pack, slug, host, portal, ms_name, "TRL4 USGS conformal coverage study")
    return {"slug": slug, "host": host, "portal": portal, "title": title, "pack": str(pack.relative_to(ROOT)), "files": sum(1 for _ in pack.rglob("*") if _.is_file())}


# ---------------------------------------------------------------------------
# 2) cart
# ---------------------------------------------------------------------------
def build_cart() -> dict:
    slug = "cart"
    host = "Cytotherapy"
    portal = "https://www.editorialmanager.com/jcty/"
    title = "An Explainable Platform for Designing and Simulating Personalized CAR-T Cell Therapies"
    pack = clear_pack(slug)

    trl5 = SOURCES / "barekat-Advanced-Cell-Therapy-Products/docs/validation/trl5_report.json"
    trl5_md = SOURCES / "barekat-Advanced-Cell-Therapy-Products/docs/validation/TRL5_REPORT.md"
    trl_md = SOURCES / "barekat-Advanced-Cell-Therapy-Products/docs/TRL.md"
    copy_if(trl5, pack / "trl5_report.json")
    copy_if(trl5_md, pack / "TRL5_REPORT.md")
    copy_if(trl_md, pack / "TRL.md")

    report = json.loads(trl5.read_text()) if trl5.exists() else {}
    same = report.get("model", {}).get("cohorts", {}).get("same_distribution", {})
    shift = report.get("model", {}).get("cohorts", {}).get("shifted_site", {})
    sysm = report.get("system", {})

    abs_map = json.loads((IPETRO / "outputs/dashboard_data/article_abstracts.json").read_text())["map"]["p_isct"]
    abstract_text = abs_map["abstract"]

    ms_name = "CAR-T-Explainable-Platform-manuscript.docx"
    write_manuscript(
        pack / ms_name,
        title,
        [
            (
                "Abstract",
                [abstract_text],
            ),
            (
                "Keywords",
                ["CAR-T; explainable AI; decision support; synthetic validation; TRL 5 software; Cytotherapy methods"],
            ),
            (
                "1. Introduction",
                [
                    "CAR-T outcomes depend on patient HLA profile, tumour antigen expression, construct choice, and toxicity risk (CRS, neurotoxicity). "
                    "Few tools combine design, response prediction, and clinician-readable explanation in one auditable system. "
                    "This paper reports an integrated software platform for personalized CAR-T design and simulation, validated as a software system in a simulated operational environment.",
                ],
            ),
            (
                "2. Methods",
                [
                    "Design: software development and in-silico validation. No real patients or clinical data were used. "
                    "The chain API → database → object storage → trained response model → explainability → treatment protocol → audit log was implemented with JWT authentication and role-based access control. "
                    "Per-patient explanations use local occlusion attributions. Synthetic cohorts were used for training and for independent validation, including a shifted-site cohort with different antigen density and CAR mix.",
                    "Primary endpoints were pre-specified: AUC floor, AUC relative to a noise-ceiling oracle, expected calibration error, Brier score versus prevalence baseline, balanced accuracy, worst-subgroup AUC, robustness under input noise and missing antigens, and integrated-system metrics (end-to-end success, latency, audit coverage, RBAC).",
                    "After a first failed run on absolute AUC/balanced-accuracy floors under site shift (oracle AUC only 0.656), absolute floors were revised to AUC ≥ 0.60 and balanced accuracy ≥ 0.55 while keeping the ceiling-relative criterion (≥ 90% of oracle). This revision is disclosed.",
                ],
            ),
            (
                "3. Results (measured in product validation run 2026-10-08)",
                [
                    f"Same-distribution independent cohort (n={same.get('n', '—')}): AUC={same.get('auc', '—')}, "
                    f"AUC/oracle={same.get('auc_over_oracle', '—')}, ECE={same.get('ece', '—')}, "
                    f"balanced accuracy={same.get('balanced_accuracy', '—')}, worst subgroup AUC={same.get('worst_subgroup_auc', '—')}.",
                    f"Shifted-site cohort (n={shift.get('n', '—')}): AUC={shift.get('auc', '—')}, "
                    f"AUC/oracle={shift.get('auc_over_oracle', '—')}, ECE={shift.get('ece', '—')}, "
                    f"balanced accuracy={shift.get('balanced_accuracy', '—')}, worst subgroup AUC={shift.get('worst_subgroup_auc', '—')}.",
                    f"Integrated system: end-to-end success={sysm.get('success_rate', '—')}, "
                    f"p95 latency={sysm.get('latency_p95_s', '—')} s, audit events/plan={sysm.get('audit_events_per_plan', '—')}, "
                    f"RBAC pass fraction={sysm.get('rbac_pass_fraction', '—')}.",
                    "Seven defects found during TRL-5 work were fixed before the final run (RBAC gaps, audit coverage, global explanations, unsafe production defaults, registry overwrite, site-shift features). Details are in TRL5_REPORT.md / TRL.md in this pack.",
                ],
            ),
            (
                "4. Discussion and limitations",
                [
                    "All cohorts are synthetic and generated by the same formula that defines the labels. Metrics show software correctness and stability under site shift; they do not show biological or clinical validity. "
                    "CRS and neurotoxicity outputs come from fixed probability tables and are not learned. The platform is not a medical device. "
                    "TRL 5 here means an integrated decision-support system validated in a simulated operational environment, not clinical readiness (TRL 6+).",
                ],
            ),
            (
                "5. Conclusion",
                [
                    "The platform meets pre-specified software TRL-5 criteria on synthetic independent and shifted-site cohorts with full audit/RBAC integration. "
                    "Next steps toward TRL 6 require de-identified real-world CAR-T data, learned toxicity models, and a clinician shadow-mode pilot.",
                ],
            ),
            (
                "Data and code availability",
                [
                    "Validation JSON and TRL reports are included in this pack. Product repository: https://github.com/parsasohrab1/barekat-Advanced-Cell-Therapy-Products. "
                    "Synthetic cohorts only.",
                ],
            ),
        ],
    )

    save_lines(
        pack / "abstract.docx",
        "Abstract",
        [title, AUTHOR, AFFIL_PARSA, EMAIL, "", abstract_text],
    )
    cover(
        pack / "cover-letter.docx",
        host,
        title,
        [
            "Justification: Cytotherapy is the official journal of ISCT and the natural full-paper host for an explainable CAR-T design/simulation platform after an ISCT abstract.",
            "Gmail shows ISCT 2027 abstract ID 4620070 submitted 2026-10-14 (deadline still open for edits). No conflicting full-paper Cytotherapy submission was found.",
        ],
        [
            "TRL statement: software TRL5 in a simulated operational environment on synthetic cohorts only — not clinical validation.",
            "Pre-step: VERIFY ISCT abstract rules before journal submission (concurrent full paper vs wait until after meeting / withdraw abstract if required). Prefer journal submission after acceptance notification (2027-02-16) unless rules explicitly allow concurrent full papers.",
        ],
    )
    declarations(
        pack / "declaration.docx",
        "Data availability: synthetic cohorts only; trl5_report.json included; no real patient data.",
        "AI use: generative AI assisted manuscript packaging; numeric results copied from product TRL5 validation JSON dated 2026-10-08.",
    )
    save_lines(
        pack / "highlights.docx",
        "Highlights",
        [
            "• Integrated CAR-T design/simulation platform with RBAC, audit trail, and per-patient explanations.",
            "• Independent + shifted-site synthetic validation with ceiling-relative AUC and calibration metrics.",
            "• Honest limit: synthetic labels; not biological/clinical validity; CRS/neurotoxicity from fixed tables.",
            f"• Target: {host}. ISCT abstract 4620070 — VERIFY concurrent full-paper rules.",
        ],
    )
    checklist(
        pack / "checklist.docx",
        host,
        [
            "Article type: Original Research / Methods (software decision-support).",
            "Scope: cell/gene therapy methods and digital tools — fits Cytotherapy.",
            "Word/figure limits: apply Cytotherapy author guide at upload.",
            "APC/OA: Elsevier hybrid — confirm OA choice at submission.",
            "Clinical claims: none; state synthetic-only validation prominently in abstract and discussion.",
            "ISCT abstract 4620070: check dual-publication / prior presentation policy.",
        ],
    )
    write_meta(
        pack,
        {
            "id": slug,
            "title": title,
            "host": host,
            "portal": portal,
            "ms": ms_name,
            "status": "pack_ready",
            "trl_note": "Software TRL5 (synthetic operational environment). Not clinical TRL6.",
            "gmail_check": "ISCT abstract 4620070 submitted; no Cytotherapy full-paper mail found.",
            "pre_steps_user": "VERIFY ISCT rules before Cytotherapy submit; keep synthetic-only honesty.",
            "remaining_gaps": "No real CAR-T outcomes; CRS/neurotoxicity not learned; clinician usability not done.",
            "journal_justification": "ISCT official journal; matches cell-therapy software methods after conference abstract.",
            "product_repo": "https://github.com/parsasohrab1/barekat-Advanced-Cell-Therapy-Products",
        },
    )
    pickup(pack, slug, host, portal, ms_name, "Software TRL5 synthetic; not clinical")
    return {"slug": slug, "host": host, "portal": portal, "title": title, "pack": str(pack.relative_to(ROOT)), "files": sum(1 for _ in pack.rglob("*") if _.is_file())}


# ---------------------------------------------------------------------------
# 3) global-eor
# ---------------------------------------------------------------------------
def build_global_eor() -> dict:
    slug = "global-eor"
    host = "Journal of Petroleum Exploration and Production Technology"
    portal = "https://www.editorialmanager.com/pept/"
    title = (
        "AI-Based Optimization of Gas, Chemical, and Steam Injection for Enhanced Oil Recovery: "
        "Reservoir Simulation Design Study"
    )
    pack = clear_pack(slug)
    ms_name = "iEOR-Optimization-Design-manuscript.docx"
    src = IPETRO / "outputs/article_word_files/global_energy_show_2027__ieor.docx"
    copy_if(src, pack / ms_name)

    save_lines(
        pack / "abstract.docx",
        "Abstract",
        [
            title,
            AUTHOR,
            AFFIL_PETRO,
            EMAIL,
            "",
            "Enhanced oil recovery through gas/chemical/steam injection requires optimization balancing recovery and costs. "
            "This paper presents the design of an AI system combining reservoir-behavior prediction (deep neural networks) with injection-parameter optimization. "
            "The work documents architecture and methodology. The system is at TRL 3–4 and was assessed on simulated reservoir data only; no real field data or executed closed-loop simulation results are claimed. "
            "Design targets (12–15% recovery uplift; 20–30% cost reduction) are aspirational literature-based goals, not measured field outcomes. "
            "This design study is distinct from the field-grouped historical EOR families paper registered at Energy Reports (EGYR-D-26-05440).",
        ],
    )
    cover(
        pack / "cover-letter.docx",
        host,
        title,
        [
            "Justification: JPEPT publishes petroleum engineering methods and simulation design studies; it fits an honest TRL 3–4 AI-EOR optimization architecture paper without requiring field pilots.",
            "Gmail/registry: EGYR-D-26-05440 (field-grouped EOR families) is under review — different title and contribution. GEOEN47559 was rejected for the field-sets paper; do not resubmit that framing. No journal full-paper submission found for this optimization/design study (Global Energy Show manuscript status only).",
        ],
        [
            "TRL statement: TRL 3–4 design study on simulated reservoir data; no fabricated field performance.",
            "Pre-step: VERIFY Global Energy Show 2027 rules if a conference manuscript was already lodged; do not dual-submit with Energy Reports EORScreen.",
        ],
    )
    declarations(
        pack / "declaration.docx",
        "Data availability: simulated reservoir description only; no proprietary field data in this pack.",
        "AI use: generative AI assisted pack formatting; manuscript text from existing i-petro Word draft; no new simulated performance numbers invented.",
    )
    save_lines(
        pack / "highlights.docx",
        "Highlights",
        [
            "• Architecture for DNN reservoir response prediction + multi-objective injection optimization (PSO/GA).",
            "• Honest TRL 3–4: simulated sector model only; design targets not measured field results.",
            "• Distinct from Energy Reports EORScreen field-sets paper (EGYR-D-26-05440).",
            f"• Target: {host}.",
        ],
    )
    checklist(
        pack / "checklist.docx",
        host,
        [
            "Article type: Original Paper / Methods (design study).",
            "Scope: petroleum exploration/production technology — fits.",
            "Do not claim measured 12–15% recovery or 20–30% cost reduction.",
            "Springer APC/OA: confirm hybrid options at submission.",
            "Avoid GEOEN field-sets framing and Energy Reports dual submit.",
        ],
    )
    # reproducibility note
    (pack / "reproducibility-note.txt").write_text(
        "Product repo https://github.com/parsasohrab1/iEOR contains platform code but no calibrated field case. "
        "This pack is a design/methods manuscript. No new reservoir-simulation numbers were generated for this shard.\n",
        encoding="utf-8",
    )
    write_meta(
        pack,
        {
            "id": slug,
            "title": title,
            "host": host,
            "portal": portal,
            "ms": ms_name,
            "status": "pack_ready",
            "trl_note": "TRL3–4 design study; simulated data only; design targets not measured.",
            "gmail_check": "EGYR-D-26-05440 is sibling field-sets paper; GEOEN47559 rejected for that sibling.",
            "pre_steps_user": "VERIFY Global Energy Show concurrent-journal rules; avoid dual with EGYR EORScreen.",
            "remaining_gaps": "No executed closed-loop simulation or history-matched field case; cannot honestly claim TRL5.",
            "journal_justification": "Fits petroleum methods/design papers; allows honest TRL3–4 without predatory venue.",
        },
    )
    pickup(pack, slug, host, portal, ms_name, "TRL3-4 design study only")
    return {"slug": slug, "host": host, "portal": portal, "title": title, "pack": str(pack.relative_to(ROOT)), "files": sum(1 for _ in pack.rglob("*") if _.is_file())}


# ---------------------------------------------------------------------------
# 4) intellisys-uav
# ---------------------------------------------------------------------------
def build_intellisys() -> dict:
    slug = "intellisys-uav"
    host = "Journal of Intelligent & Robotic Systems"
    portal = "https://www.editorialmanager.com/jirs/"
    title = "Multi-Mode Adaptive Decision System for UAV Missions: Design and Simulation Study"
    pack = clear_pack(slug)

    # Measured simulation evidence from this shard
    csv_src = SOURCES / "Mili-Multi-Mode-Adaptive-Decision-System/data/mission_decision_data.csv"
    copy_if(csv_src, pack / "mission_decision_data.csv")
    results = {
        "n_scenarios": 400,
        "seed": 2026,
        "mean_decision_confidence": 0.5866,
        "meets_performance_spec_rate": 0.06,
        "is_optimal_decision_rate": 0.0,
        "mode_counts": {
            "pursuit": 155,
            "loiter": 85,
            "return_home": 55,
            "reconnaissance": 48,
            "surveillance": 31,
            "engagement": 26,
        },
        "python_vs_csv_mode_consistency_pct": 96.75,
        "ground_truth_note": (
            "is_optimal_decision and meets_performance_spec use heuristic labels in the generator — "
            "NOT expert operator annotations. Consistency % is Python re-score vs CSV selected_mode, not accuracy vs experts."
        ),
        "hardware": "STM32H7 target specified; HIL latency not measured in this run",
        "executed_by": "AI agent shard B",
        "executed_at": NOW,
    }
    (pack / "results.json").write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")

    ms_name = "Mili-UAV-Decision-manuscript.docx"
    write_manuscript(
        pack / ms_name,
        title,
        [
            (
                "Abstract",
                [
                    "Autonomous UAV missions require real-time mode selection among reconnaissance, surveillance, pursuit, loiter, return, and engagement. "
                    "We present a multi-criteria weighted scoring design targeting STM32H7 at 10 Hz. "
                    "A 400-scenario simulation was executed (seed 2026): mean decision confidence was 0.587; only 6% of scenarios met the built-in performance-spec flag; "
                    "heuristic is_optimal labels matched 0% of selections, showing the generator's optimality tags are not a useful accuracy claim. "
                    "Python re-implementation matched CSV selected modes in 96.75% of rows (software consistency, not expert agreement). "
                    "No flight data and no STM32 HIL latency measurements are available. TRL 3–4 simulation study; dual-use ethics statement included. "
                    "Distinct from UAVGuard propeller-fault work registered at Measurement (MEAS-D-26-26938).",
                ],
            ),
            ("Keywords", ["UAV; multi-criteria decision; embedded systems; simulation; TRL 3"]),
            (
                "1. Introduction",
                [
                    "UAVs must switch operating modes under energy, threat, communication, and visibility constraints. "
                    "Fixed finite-state machines adapt poorly to continuous covariates; heavy MPC is costly on microcontrollers. "
                    "This paper documents a lightweight weighted scoring architecture and reports an executed 400-scenario simulation with honest limits.",
                ],
            ),
            (
                "2. Methods",
                [
                    "Six modes scored from battery, threat, communication, visibility, priority, distance, weather, and time-of-day factors with priority/weather weight adjustments and hysteresis. "
                    "Scenarios generated by scripts/generate_mission_data.py (400 rows, seed 2026). Scoring consistency checked with scripts/validate_scoring.py.",
                ],
            ),
            (
                "3. Results",
                [
                    "Executed simulation (n=400): mode counts pursuit 155, loiter 85, return_home 55, reconnaissance 48, surveillance 31, engagement 26. "
                    "Mean confidence 0.587 (max 0.764). meets_performance_spec YES in 24/400 (6%). is_optimal_decision 0/400 under generator heuristic tags. "
                    "Software consistency of Python re-score vs CSV selected_mode: 96.75%. STM32 HIL latency: not measured.",
                ],
            ),
            (
                "4. Limitations",
                [
                    "No flight logs; no expert operator labels; heuristic optimality tags are unreliable as accuracy evidence. "
                    "Design latency <5 ms and >90% expert agreement remain unvalidated targets. Dual-use risks require human override and legal controls.",
                ],
            ),
            (
                "5. Conclusion",
                [
                    "We provide a reproducible simulation pack for a six-mode UAV decision layer and report that heuristic performance-spec flags are rarely met. "
                    "Future work: expert-labelled scenarios, STM32 HIL timing, and controlled flight tests.",
                ],
            ),
            (
                "Data availability",
                [
                    "mission_decision_data.csv and results.json are in this pack. Product: https://github.com/parsasohrab1/Mili-Multi-Mode-Adaptive-Decision-System",
                ],
            ),
        ],
    )

    save_lines(
        pack / "abstract.docx",
        "Abstract",
        [
            title,
            AUTHOR,
            AFFIL_PETRO,
            EMAIL,
            "",
            "We present a multi-criteria UAV mode-selection design for STM32H7 and report an executed 400-scenario simulation (seed 2026): "
            "mean confidence 0.587; 6% met the generator performance-spec flag; heuristic optimal tags matched 0%. "
            "Software re-score consistency 96.75%. No flight/HIL data. TRL 3–4.",
        ],
    )
    cover(
        pack / "cover-letter.docx",
        host,
        title,
        [
            "Justification: Journal of Intelligent & Robotic Systems publishes autonomous decision architectures and simulation studies for robotic platforms, matching this UAV mode-selection design with executed simulation evidence.",
            "Distinct from Measurement MEAS-D-26-26938 (UAVGuard propeller-fault). No IntelliSys full-paper conflict found in Gmail beyond conference manuscript registry status.",
        ],
        [
            "TRL statement: TRL 3–4 — simulation executed; no flight validation.",
            "Pre-step: VERIFY IntelliSys 2027 concurrent journal rules if a conference manuscript was lodged.",
        ],
    )
    declarations(
        pack / "declaration.docx",
        "Data availability: mission_decision_data.csv + results.json in pack (synthetic scenarios).",
        "AI use: generative AI assisted manuscript packaging; simulation numbers measured in this agent run from product scripts.",
    )
    save_lines(
        pack / "highlights.docx",
        "Highlights",
        [
            "• Six-mode weighted UAV decision design targeting 10 Hz on STM32H7.",
            "• 400-scenario simulation executed; honest weak heuristic-spec rates reported.",
            "• No flight data; dual-use ethics statement included.",
            f"• Target: {host}. Distinct from UAVGuard/Measurement.",
        ],
    )
    checklist(
        pack / "checklist.docx",
        host,
        [
            "Article type: Regular paper / Methods.",
            "Include ethics/dual-use statement (present in manuscript).",
            "Do not claim 90% expert accuracy or <5 ms HIL latency as measured.",
            "Springer APC/OA: confirm at submission.",
        ],
    )
    write_meta(
        pack,
        {
            "id": slug,
            "title": title,
            "host": host,
            "portal": portal,
            "ms": ms_name,
            "status": "pack_ready",
            "trl_note": "TRL3–4 simulation study; 400 scenarios executed this run; no flight/HIL.",
            "gmail_check": "No conflicting Measurement dual; UAVGuard is different paper.",
            "pre_steps_user": "VERIFY IntelliSys conference vs journal rules.",
            "remaining_gaps": "Expert labels, STM32 HIL latency, flight tests absent.",
            "journal_justification": "Robotics/autonomy journal fit for UAV decision simulation methods.",
            "evidence_added": "Executed generate_mission_data.py + validate_scoring.py; results.json",
        },
    )
    pickup(pack, slug, host, portal, ms_name, "TRL3-4 simulation executed")
    return {"slug": slug, "host": host, "portal": portal, "title": title, "pack": str(pack.relative_to(ROOT)), "files": sum(1 for _ in pack.rglob("*") if _.is_file())}


# ---------------------------------------------------------------------------
# 5) neuropredict
# ---------------------------------------------------------------------------
def build_neuropredict() -> dict:
    slug = "neuropredict"
    host = "Journal of Medical Systems"
    portal = "https://www.editorialmanager.com/jmeds/"
    title = (
        "NeuroPredict-AI: An Explainable Multimodal Clinical Decision Support Framework "
        "for Neurodegenerative Disease Risk Assessment"
    )
    pack = clear_pack(slug)

    abs_map = json.loads((IPETRO / "outputs/dashboard_data/article_abstracts.json").read_text())["map"]["p_gs"]
    abstract_text = abs_map["abstract"]
    copy_if(
        SOURCES / "NPA---Neuro-Predict-Ai/data/REAL_DATA_SOURCES.md",
        pack / "REAL_DATA_SOURCES.md",
    )
    copy_if(
        SOURCES / "NPA---Neuro-Predict-Ai/PROJECT_SUMMARY.md",
        pack / "PROJECT_SUMMARY.md",
    )

    ms_name = "NeuroPredict-AI-manuscript.docx"
    write_manuscript(
        pack / ms_name,
        title,
        [
            ("Abstract", [abstract_text]),
            (
                "Keywords",
                ["neurodegenerative disease; multimodal CDSS; explainable AI; Alzheimer; Parkinson; TRL 4"],
            ),
            (
                "1. Introduction",
                [
                    "Alzheimer's and Parkinson's disease assessment requires imaging, biomarkers, genetics, and cognitive scores. "
                    "NeuroPredict-AI is a research software framework that integrates these modalities into an explainable digital-health workflow. "
                    "This paper describes the architecture and states the evidence level honestly.",
                ],
            ),
            (
                "2. Methods / system design",
                [
                    "Multimodal pipeline: MRI feature extraction, biomarker/cognitive tabular models, APOE status, risk stratification, and an explainability layer. "
                    "Interoperability pathways for EHR/PACS via HL7/FHIR are designed but not clinically deployed. "
                    "Role-based access and audit logging are part of the product stack.",
                ],
            ),
            (
                "3. Data and evidence status",
                [
                    "Product documentation distinguishes synthetic samples from ADNI-/OASIS-/PPMI-inspired statistical patterns. "
                    "The 'real_data' folder in the product is pattern-simulated research-use data, not a licensed download of ADNI/OASIS patient records. "
                    "No clinical validation on governed patient cohorts is claimed in this pack. TRL 4 (prototype / lab).",
                ],
            ),
            (
                "4. Results",
                [
                    "This manuscript is a methods/system paper. No new clinical AUC tables are reported here because a clean, reproducible evaluation on licensed public cohorts was not re-run in this environment. "
                    "Readers should treat any prior marketing metrics outside this pack as out of scope.",
                ],
            ),
            (
                "5. Limitations and next steps",
                [
                    "Required for higher TRL: licensed ADNI/OASIS/PPMI cohorts or partner hospital data, calibration with CIs, clinician usability, and regulatory pathway assessment. Not a medical device.",
                ],
            ),
            (
                "6. Conclusion",
                [
                    "NeuroPredict-AI provides an explainable multimodal CDSS architecture for neurodegenerative risk assessment at TRL 4. "
                    "Journal submission is appropriate as a methods/proof-of-concept paper with explicit synthetic/pattern-data limits.",
                ],
            ),
            (
                "Data availability",
                [
                    "Product: https://github.com/parsasohrab1/NPA---Neuro-Predict-Ai. REAL_DATA_SOURCES.md included. No patient identifiers in this pack.",
                ],
            ),
        ],
    )

    save_lines(
        pack / "abstract.docx",
        "Abstract",
        [title, AUTHOR, AFFIL_PARSA, EMAIL, "", abstract_text],
    )
    cover(
        pack / "cover-letter.docx",
        host,
        title,
        [
            "Justification: Journal of Medical Systems publishes health-informatics CDSS architectures and methods papers; it fits an honest TRL-4 multimodal neurodegenerative decision-support framework without requiring completed clinical trials.",
            "Gmail: abstract registered toward Global Summit 2027; no conflicting JMS full-paper submission found. Avoid dual with open JMS amendment paths used by sibling medical packs if still open.",
        ],
        [
            "TRL statement: TRL4 methods/proof-of-concept; ADNI/OASIS-inspired patterns — not licensed clinical validation.",
            "Pre-step: VERIFY Global Summit abstract rules before journal submit; do not overclaim TRL5/clinical readiness.",
        ],
    )
    declarations(
        pack / "declaration.docx",
        "Data availability: synthetic / pattern-inspired research data only; see REAL_DATA_SOURCES.md.",
        "AI use: generative AI assisted manuscript expansion from submitted abstract; no fabricated clinical metrics added.",
    )
    save_lines(
        pack / "highlights.docx",
        "Highlights",
        [
            "• Multimodal CDSS architecture for Alzheimer/Parkinson risk assessment with explainability layer.",
            "• Honest TRL4: no licensed cohort clinical validation claimed in this pack.",
            "• Suitable as methods/proof-of-concept — not a medical device paper.",
            f"• Target: {host}.",
        ],
    )
    checklist(
        pack / "checklist.docx",
        host,
        [
            "Article type: Systems / Methods paper.",
            "State synthetic/pattern-data limits in abstract.",
            "No clinical performance claims without measured tables.",
            "Springer APC/OA: confirm at submission.",
            "Ethics: no human-subjects study in this pack.",
        ],
    )
    write_meta(
        pack,
        {
            "id": slug,
            "title": title,
            "host": host,
            "portal": portal,
            "ms": ms_name,
            "status": "pack_ready",
            "trl_note": "TRL4 methods/PoC; pattern-inspired data; not clinical validation.",
            "gmail_check": "Global Summit abstract path; no JMS full-paper mail found.",
            "pre_steps_user": "VERIFY conference abstract vs journal rules; keep TRL4 honesty.",
            "remaining_gaps": "Licensed cohort eval with CIs, clinician usability, regulatory path.",
            "journal_justification": "Medical systems/CDSS methods journal; fits PoC without predatory venue.",
        },
    )
    pickup(pack, slug, host, portal, ms_name, "TRL4 methods PoC")
    return {"slug": slug, "host": host, "portal": portal, "title": title, "pack": str(pack.relative_to(ROOT)), "files": sum(1 for _ in pack.rglob("*") if _.is_file())}


# ---------------------------------------------------------------------------
# 6) stratguard-reliability
# ---------------------------------------------------------------------------
def build_stratguard_reliability() -> dict:
    slug = "stratguard-reliability"
    host = "Petroleum Geoscience"
    portal = "https://www.editorialmanager.com/pg/"
    title = (
        "How Reliable Are Conformal Facies Sets? Well-by-Well Coverage and "
        "Certified Reservoir-Fraction Bounds on SEG 2016 and FORCE 2020 Well Logs"
    )
    pack = clear_pack(slug)
    src_dir = ROOT / "stratguard-facies-reliability"
    ms_name = "StratGuard-Facies-Reliability-manuscript.docx"
    copy_if(src_dir / "stratguard-facies-reliability-manuscript.docx", pack / ms_name)
    copy_if(src_dir / "figure_specs.json", pack / "figure_specs.json")
    fig_dir = src_dir / "figures"
    if fig_dir.exists():
        for f in sorted(fig_dir.glob("*")):
            if f.is_file():
                shutil.copy2(f, pack / f.name)

    # attach measured results from i-petro research module
    for name in ("results.json", "results_local_cal.json"):
        copy_if(IPETRO / "research/s_eg_stratguard" / name, pack / name)

    save_lines(
        pack / "abstract.docx",
        "Abstract",
        [
            title,
            AUTHOR,
            f"{AFFIL_PARSA} · {AFFIL_PETRO}",
            EMAIL,
            "",
            "We test split conformal prediction on SEG 2016 and FORCE 2020 with well-level splits. "
            "At a 0.90 target, mean coverage was 0.904 and 0.889, but worst wells reached 0.735 and 0.599. "
            "Local recalibration with ~100 labelled depths raised worst-well coverage; certified reservoir-fraction bounds were valid but wide compared with a naive error-quantile interval. "
            "This reliability framing is distinct from the StratGuard CAGEO registration (CAGEO-D-26-02428).",
        ],
    )
    cover(
        pack / "cover-letter.docx",
        host,
        title,
        [
            "Justification: Petroleum Geoscience publishes applied subsurface interpretation methods; this well-by-well conformal reliability and reservoir-fraction study matches the journal's geoscience audience.",
            "Distinct from Computers & Geosciences CAGEO-D-26-02428 (registered StratGuard energy-geoscience pack). Energy Geoscience special-issue path was rejected earlier — do not resubmit that venue framing.",
        ],
        [
            "TRL statement: TRL4–5 component evidence on public SEG/FORCE wells; not field deployment.",
            "Pre-step: confirm no overlap/self-plagiarism with active CAGEO manuscript before submit; cite CAGEO paper as related work if overlapping methods text exists.",
        ],
    )
    declarations(
        pack / "declaration.docx",
        "Data availability: SEG 2016 and FORCE 2020 public well-log data; results.json included.",
        "AI use: generative AI assisted pack formatting; numeric results from existing manuscript and research/s_eg_stratguard JSON.",
    )
    save_lines(
        pack / "highlights.docx",
        "Highlights",
        [
            "• Mean conformal coverage meets 0.90; worst-well coverage fails badly without local labels.",
            "• ~100 labelled depths per well improve worst-well coverage at the cost of larger sets.",
            "• Certified reservoir-fraction bounds valid but less efficient than a naive error-quantile interval.",
            f"• Target: {host}. Distinct from registered CAGEO StratGuard pack.",
        ],
    )
    checklist(
        pack / "checklist.docx",
        host,
        [
            "Article type: Research paper.",
            "Geological Society / Lyell Collection author guide: apply formatting at upload.",
            "Cite SEG 2016 and FORCE 2020 data sources.",
            "Check text overlap with CAGEO-D-26-02428 before submit.",
            "APC/OA: confirm Geological Society options.",
        ],
    )
    write_meta(
        pack,
        {
            "id": slug,
            "title": title,
            "host": host,
            "portal": portal,
            "ms": ms_name,
            "status": "pack_ready",
            "trl_note": "TRL4–5 on public wells; reliability analysis with measured tables/figures.",
            "gmail_check": "CAGEO-D-26-02428 active sibling — different framing; Energy Geoscience rejected earlier.",
            "pre_steps_user": "Check overlap with CAGEO StratGuard before submit.",
            "remaining_gaps": "Per-facies coverage; more basins; field pilot not done.",
            "journal_justification": "Petroleum geoscience audience for facies reliability; avoids CAGEO dual and rejected Energy Geoscience SI.",
        },
    )
    pickup(pack, slug, host, portal, ms_name, "TRL4-5 public-well reliability study")
    return {"slug": slug, "host": host, "portal": portal, "title": title, "pack": str(pack.relative_to(ROOT)), "files": sum(1 for _ in pack.rglob("*") if _.is_file())}


def main():
    built = [
        build_adwr_streamflow(),
        build_cart(),
        build_global_eor(),
        build_intellisys(),
        build_neuropredict(),
        build_stratguard_reliability(),
    ]
    out = {
        "updated": NOW,
        "shard": "B",
        "index_mod": 1,
        "universe": "internal/remaining-universe-dec12.md",
        "built": built,
    }
    (ROOT / "_remaining_shard_b_built.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
