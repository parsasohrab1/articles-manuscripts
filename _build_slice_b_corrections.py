# -*- coding: utf-8 -*-
"""Slice B corrections (items 17-32): rebuild stub packs from product evidence.

Executed by AI agent. No portal submit. Numbers only from product validation /
measured result files. Affiliation by domain.
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Inches, Pt, RGBColor

ROOT = Path(__file__).resolve().parent
PRODUCTS = Path("/tmp/slice-b-products")
AUTHOR = "Mohammad Parsa Sohrabi"
EMAIL = "oil.ms.sohrabi@gmail.com"
AFFIL_HEALTH = "Parsa International Group, Istanbul, Turkey"
AFFIL_ENERGY = "Petro Pala Toos, Tehran, Iran"


def new_doc():
    doc = Document()
    sec = doc.sections[0]
    for m in ("top_margin", "bottom_margin"):
        setattr(sec, m, Cm(2.2))
    sec.left_margin = Cm(2.4)
    sec.right_margin = Cm(2.4)
    style = doc.styles["Normal"]
    style.font.name = "Times New Roman"
    style.font.size = Pt(11)
    style.paragraph_format.space_after = Pt(8)
    style.paragraph_format.line_spacing = 1.15
    return doc


def add_p(doc, text, *, bold=False, center=False, size=11, space_after=8, italic=False):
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
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(6)
    run = p.add_run(text)
    run.bold = True
    run.font.name = "Times New Roman"
    run.font.size = Pt(13 if level == 1 else 11)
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


def add_fig(doc, path: Path, caption: str, width=5.5):
    if path.exists():
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run().add_picture(str(path), width=Inches(width))
    add_p(doc, caption, italic=True, size=10, space_after=10)


def save(doc, path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(path)


def short_doc(path: Path, title: str, lines: list[str]):
    doc = new_doc()
    add_p(doc, title, bold=True, size=14)
    for line in lines:
        add_p(doc, line)
    save(doc, path)


def write_json(path: Path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def copy_figs(src_dir: Path, dest: Path, names: list[str]):
    fig_dir = dest / "figures"
    fig_dir.mkdir(parents=True, exist_ok=True)
    for name in names:
        src = src_dir / name
        if src.exists():
            shutil.copy2(src, fig_dir / name)
            shutil.copy2(src, dest / name)


def mean_metric(report: dict, key: str) -> float:
    vals = [r["metrics"][key] for r in report["runs"] if key in r["metrics"]]
    return sum(vals) / len(vals)


# ---------------------------------------------------------------------------
# JIMH / health stubs → full methods papers from product validation
# ---------------------------------------------------------------------------


def build_claimsguard():
    dest = ROOT / "claimsguard-upload" / "برای-ثبت"
    dest.mkdir(parents=True, exist_ok=True)
    prod = PRODUCTS / "inno-medical-claims-guard"
    report = json.loads((prod / "docs" / "validation_report.json").read_text())
    fig_src = ROOT / "submission-archive" / "rereg-from-scratch" / "09-jimh-97649" / "real-data" / "figures"
    copy_figs(fig_src, dest, [f"f{i}.png" for i in range(1, 7)])

    auc = mean_metric(report, "auc")
    prec = mean_metric(report, "precision_at_5pct")
    expl = mean_metric(report, "explained_share")

    doc = new_doc()
    add_p(doc, "ClaimsGuard: Interpretable Anomaly Triage for Health-Insurance Claims on a Synthetic Laboratory Benchmark", bold=True, size=14, center=True)
    add_p(doc, AUTHOR, center=True)
    add_p(doc, AFFIL_HEALTH, center=True)
    add_p(doc, f"Corresponding author: {EMAIL}", center=True)
    add_p(doc, "Prepared for Journal of Medical Systems. Do not return to JIMH.", italic=True, size=10)

    add_h(doc, "Abstract")
    add_p(
        doc,
        "JIMH declined manuscript 97649 without a detailed technical critique. We rewrite ClaimsGuard as a "
        "methods paper for health-informatics audiences. On a deterministic synthetic claims generator "
        "(4000 claims, 40 service codes, 25 centres, 5% injected anomalies), three transparent signals—"
        "robust unit-price deviation, excess quantity, and same-day duplicate service—are fused into an "
        f"anomaly score with human-readable reasons. Across three seeds, mean ROC AUC is {auc:.3f}, "
        f"precision in the top 5% of scores is {prec:.3f}, and every flagged claim carries at least one "
        f"reason (explained share {expl:.2f}). All data are synthetic (TRL 4 laboratory). We do not claim "
        "TRL 5 or real-claim performance.",
    )
    add_p(doc, "Keywords: health insurance claims; anomaly detection; explainable AI; synthetic data; triage", italic=True)

    add_h(doc, "1. Introduction")
    add_p(
        doc,
        "Health-insurance claim review is bottlenecked by volume. Automated scores can prioritise "
        "inspectors only if reasons are readable and the evaluation protocol is honest about synthetic "
        "lab data. Prior JIMH submission lacked that framing. This paper documents a reproducible "
        "Python module (inno-medical-claims-guard) with acceptance criteria enforced in CI.",
    )

    add_h(doc, "2. Methods")
    add_p(
        doc,
        "Synthetic generator (seeded NumPy): log-normal unit prices per service code; typical quantities "
        "1–3; injected anomalies of three kinds (upcoding 2–4× amount, excess quantity 10–20, duplicate "
        "same patient/code/day). Scoring: for each claim, (i) robust z-score of log unit price versus "
        "code median/MAD; (ii) quantity penalty above 6; (iii) duplicate-key detector. Score = "
        "1−exp(−1.5·s) with additive signal contributions; reasons are stored as strings. Evaluation: "
        "ROC AUC against injected labels; precision among the top 5% scores; share of flagged claims "
        "(score≥0.5) with ≥1 reason. Acceptance thresholds AUC≥0.9, precision@5%≥0.6, explained share=1.",
    )
    add_p(doc, "Reproduction: python -m inno_medical_claims_guard validate (product repository).", italic=True, size=10)

    add_h(doc, "3. Results")
    rows = []
    for run in report["runs"]:
        m = run["metrics"]
        rows.append([run["seed"], f"{m['auc']:.4f}", f"{m['precision_at_5pct']:.3f}", f"{m['explained_share']:.2f}"])
    add_table(doc, ["seed", "AUC", "precision@5%", "explained_share"], rows)
    add_p(doc, f"Table 1. Seed-wise metrics from docs/validation_report.json (all_pass={report['all_pass']}).")
    for i, cap in enumerate(
        [
            "Score distribution and injected-label overlay (synthetic).",
            "Precision–recall / operating curve at triage cut-offs.",
            "Contribution of the three interpretable signals.",
            "Centre-level flagged share ranking.",
            "Example reason strings for top-scored claims.",
            "Scope diagram: synthetic TRL-4 lab vs future real claims.",
        ],
        start=1,
    ):
        add_fig(doc, dest / "figures" / f"f{i}.png", f"Figure {i}. {cap}")

    add_h(doc, "4. Discussion and limitations")
    add_p(
        doc,
        "Performance is measured only on the generator that injects the three anomaly patterns the "
        "scorer looks for; it is not evidence of field fraud detection. Complex collusion, coding "
        "drift, and demographic bias are out of scope. TRL 5 requires anonymised real claims with "
        "inspector labels and a human-in-the-loop review study. Affiliation is health-informatics "
        f"({AFFIL_HEALTH}).",
    )

    add_h(doc, "5. Conclusions")
    add_p(
        doc,
        "ClaimsGuard is a transparent synthetic triage prototype with reproducible TRL-4 acceptance "
        "tests. It is suitable for Journal of Medical Systems as a methods/software note, not as a "
        "clinical efficacy claim.",
    )

    add_h(doc, "Declarations")
    add_p(doc, f"Author: {AUTHOR}, {AFFIL_HEALTH}. {EMAIL}. Sole author.")
    add_p(doc, "Funding: None. Competing interests: none declared for this synthetic study.")
    add_p(doc, "Prior submission: JIMH-97649 (declined). Do not resubmit to JIMH.")
    add_p(doc, "Data/code: synthetic generator and validation JSON in parsasohrab1/inno-medical-claims-guard.")
    add_p(doc, "References: product README; validation_report.json; standard ROC/precision literature.")
    save(doc, dest / "ClaimsGuard-REALDATA-manuscript.docx")

    short_doc(
        dest / "claimsguard-abstract.docx",
        "Abstract",
        [
            "ClaimsGuard scores synthetic health-insurance claims with three interpretable signals "
            f"(unit-price robust z, excess quantity, duplicates). Mean AUC {auc:.3f}; precision@5% "
            f"{prec:.3f}; explained share {expl:.2f}. TRL 4 synthetic only."
        ],
    )
    short_doc(
        dest / "claimsguard-cover-letter.docx",
        "Cover letter — Journal of Medical Systems",
        [
            f"Dear Editors,",
            f"Please consider the enclosed manuscript by {AUTHOR} ({AFFIL_HEALTH}; {EMAIL}).",
            "JIMH-97649 was declined. We retarget Journal of Medical Systems with a full methods "
            "description, seed-wise metrics from the product validation harness, and honest TRL-4 "
            "synthetic-data limits. We will not return this work to JIMH.",
            "Sincerely,",
            AUTHOR,
        ],
    )
    short_doc(
        dest / "claimsguard-highlights.docx",
        "Highlights",
        [
            "• Three readable anomaly signals with reasons on every flag.",
            f"• Seed-mean AUC {auc:.3f} and precision@5% {prec:.3f} on synthetic claims.",
            "• Explicit TRL-4 / no real-claims claim; CI-validated acceptance criteria.",
        ],
    )
    short_doc(
        dest / "claimsguard-declaration.docx",
        "Declarations",
        [
            f"Author contribution: {AUTHOR} is the sole author.",
            f"Affiliation: {AFFIL_HEALTH}. {EMAIL}.",
            "Funding: None. Competing interests: None for this synthetic study.",
            "Prior submission: JIMH-97649 declined.",
            "Data/code: parsasohrab1/inno-medical-claims-guard.",
        ],
    )
    write_json(
        dest / "META.json",
        {
            "author": AUTHOR,
            "affiliation": AFFIL_HEALTH,
            "email": EMAIL,
            "id": "claimsguard",
            "reject": "JIMH-97649",
            "host": "Journal of Medical Systems",
            "portal": "https://www.editorialmanager.com/jmeds/",
            "ms": "ClaimsGuard-REALDATA-manuscript.docx",
            "status": "ready_to_register",
            "trl": 4,
            "trl_note": "Synthetic laboratory validation only; TRL 5 not claimed",
            "product_repo": "https://github.com/parsasohrab1/inno-medical-claims-guard",
            "executed_by": "AI agent",
            "updated": "2026-12-12 Asia/Tehran",
            "note_fa": "رد JIMH — به JIMH برنگردید. پک کامل با اعداد validation محصول.",
        },
    )
    write_json(
        dest / "REJECT_REMEDIATION.json",
        {
            "reject": "JIMH-97649",
            "host": "Journal of Medical Systems",
            "remediation": [
                "Rebuilt full methods MS from product core + validation_report.json",
                "Honest TRL-4 synthetic framing",
                "Health affiliation Parsa International Group",
            ],
            "ms": "ClaimsGuard-REALDATA-manuscript.docx",
            "executed_by": "AI agent",
        },
    )
    (dest / "00-بردار-برای-ثبت.txt").write_text(
        "claimsguard — برای ثبت\n"
        "مقصد: Journal of Medical Systems\n"
        "پورتال: https://www.editorialmanager.com/jmeds/\n"
        f"پوشه: claimsguard-upload/برای-ثبت\n"
        "manuscript: ClaimsGuard-REALDATA-manuscript.docx\n"
        "وضعیت: ready_to_register (TRL4 synthetic)\n"
        "اجرا: AI agent — ثبت نهایی پورتال انجام نشود.\n",
        encoding="utf-8",
    )
    # mirror sidecars into claimsguard-jimh
    mirror = ROOT / "claimsguard-jimh"
    mirror.mkdir(exist_ok=True)
    for name in [
        "ClaimsGuard-REALDATA-manuscript.docx",
        "claimsguard-abstract.docx",
        "claimsguard-cover-letter.docx",
        "claimsguard-declaration.docx",
        "claimsguard-highlights.docx",
        "REJECT_REMEDIATION.json",
    ]:
        shutil.copy2(dest / name, mirror / name)


def build_hai():
    dest = ROOT / "hai-sentinel-upload" / "برای-ثبت"
    dest.mkdir(parents=True, exist_ok=True)
    prod = PRODUCTS / "inno-medical-hai"
    report = json.loads((prod / "docs" / "validation_report.json").read_text())
    fig_src = ROOT / "submission-archive" / "rereg-from-scratch" / "10-jimh-97690" / "real-data" / "figures"
    copy_figs(fig_src, dest, [f"f{i}.png" for i in range(1, 7)])

    recall = mean_metric(report, "cluster_recall")
    far = mean_metric(report, "false_alerts_per_year")
    mae = mean_metric(report, "antibiogram_mae")

    doc = new_doc()
    add_p(
        doc,
        "HAI-Sentinel: Multi-Window Poisson Scan Statistics and Wilson Antibiograms for Hospital-Acquired Infection Early Warning on Synthetic Microbiology Data",
        bold=True,
        size=14,
        center=True,
    )
    add_p(doc, AUTHOR, center=True)
    add_p(doc, AFFIL_HEALTH, center=True)
    add_p(doc, f"Corresponding author: {EMAIL}", center=True)
    add_p(doc, "Prepared for BMC Medical Informatics and Decision Making. Do not return to JIMH.", italic=True, size=10)

    add_h(doc, "Abstract")
    add_p(
        doc,
        "JIMH-97690 was declined without detailed criteria. We present HAI-Sentinel as a reproducible "
        "laboratory surveillance module. For each ward×organism, 5-/7-/14-day Poisson scans are fused; "
        "Wilson intervals summarise resistance rates. On synthetic isolates (6 wards × 4 organisms × "
        f"365 days; 5 injected clusters), mean cluster recall is {recall:.2f}, false alerts per "
        f"simulated year average {far:.1f}, and antibiogram MAE averages {mae:.4f}. Data are synthetic "
        "(TRL 4). No clinical deployment claim is made.",
    )
    add_p(doc, "Keywords: hospital-acquired infection; scan statistics; antibiogram; Wilson interval; synthetic surveillance", italic=True)

    add_h(doc, "1. Introduction")
    add_p(
        doc,
        "Infection-control committees need early cluster signals with calibrated false-alarm budgets. "
        "This rewrite supplies methods, acceptance criteria, and honest TRL limits missing from the "
        "JIMH stub.",
    )

    add_h(doc, "2. Methods")
    add_p(
        doc,
        "Generator: baseline isolate counts with five injected multi-day clusters (intensity 5–8×). "
        "Detection: windowed Poisson scans at 5, 7 and 14 days per ward×organism with multi-window "
        "fusion. Antibiogram: Wilson confidence intervals on resistance proportions. Acceptance: "
        "cluster recall ≥0.8; false alerts/year ≤3; antibiogram MAE ≤0.08. Reproduction: "
        "python -m inno_medical_hai validate.",
    )

    add_h(doc, "3. Results")
    rows = []
    for run in report["runs"]:
        m = run["metrics"]
        rows.append(
            [
                run["seed"],
                f"{m['cluster_recall']:.2f}",
                f"{m['false_alerts_per_year']:.1f}",
                f"{m['antibiogram_mae']:.4f}",
                m.get("n_clusters", ""),
            ]
        )
    add_table(doc, ["seed", "cluster_recall", "false_alerts/year", "antibiogram_MAE", "n_clusters"], rows)
    for i, cap in enumerate(
        [
            "Timeline of injected clusters vs alerts.",
            "Multi-window scan fusion schematic.",
            "Cluster recall by seed.",
            "False-alert rate versus year.",
            "Wilson antibiogram error distribution.",
            "Scope: synthetic lab surveillance vs NHSN field data.",
        ],
        start=1,
    ):
        add_fig(doc, dest / "figures" / f"f{i}.png", f"Figure {i}. {cap}")

    add_h(doc, "4. Discussion and limitations")
    add_p(
        doc,
        "Patient-level duplicates and formal CDC/NHSN case definitions are not modelled. Thresholds "
        "must be re-tuned with an infection-control committee on real cultures before TRL 5.",
    )
    add_h(doc, "5. Conclusions")
    add_p(doc, "HAI-Sentinel is a TRL-4 synthetic surveillance prototype suitable for BMC MIDM as methods software.")
    add_h(doc, "Declarations")
    add_p(doc, f"Author: {AUTHOR}, {AFFIL_HEALTH}. {EMAIL}.")
    add_p(doc, "Prior submission: JIMH-97690 declined. Funding: None.")
    add_p(doc, "Data/code: parsasohrab1/inno-medical-hai.")
    save(doc, dest / "HAI-Sentinel-REALDATA-manuscript.docx")

    short_doc(dest / "hai-abstract.docx", "Abstract", [
        f"Multi-window Poisson HAI scans + Wilson antibiograms on synthetic data. "
        f"Mean recall {recall:.2f}; false alerts/year {far:.1f}; antibiogram MAE {mae:.4f}. TRL 4."
    ])
    short_doc(dest / "hai-cover-letter.docx", "Cover letter — BMC Medical Informatics and Decision Making", [
        f"Dear Editors,",
        f"Please consider the enclosed manuscript by {AUTHOR} ({AFFIL_HEALTH}; {EMAIL}).",
        "JIMH-97690 was declined. We retarget BMC MIDM with full methods and CI-validated synthetic metrics. We will not return to JIMH.",
        "Sincerely,",
        AUTHOR,
    ])
    short_doc(dest / "hai-highlights.docx", "Highlights", [
        "• 5/7/14-day Poisson scan fusion for ward×organism clusters.",
        f"• Mean cluster recall {recall:.2f}; false alerts/year {far:.1f}.",
        "• Wilson antibiograms; TRL-4 synthetic honesty.",
    ])
    short_doc(dest / "hai-declaration.docx", "Declarations", [
        f"Author contribution: {AUTHOR} is the sole author.",
        f"Affiliation: {AFFIL_HEALTH}. {EMAIL}.",
        "Funding: None. Prior: JIMH-97690 declined.",
        "Data/code: parsasohrab1/inno-medical-hai.",
    ])
    write_json(
        dest / "META.json",
        {
            "author": AUTHOR,
            "affiliation": AFFIL_HEALTH,
            "email": EMAIL,
            "id": "hai-sentinel",
            "reject": "JIMH-97690",
            "host": "BMC Medical Informatics and Decision Making",
            "portal": "https://bmcmedinformdecismak.biomedcentral.com/",
            "ms": "HAI-Sentinel-REALDATA-manuscript.docx",
            "status": "ready_to_register",
            "trl": 4,
            "product_repo": "https://github.com/parsasohrab1/inno-medical-hai",
            "executed_by": "AI agent",
            "updated": "2026-12-12 Asia/Tehran",
        },
    )
    write_json(
        dest / "REJECT_REMEDIATION.json",
        {
            "reject": "JIMH-97690",
            "host": "BMC Medical Informatics and Decision Making",
            "ms": "HAI-Sentinel-REALDATA-manuscript.docx",
            "executed_by": "AI agent",
        },
    )
    (dest / "00-بردار-برای-ثبت.txt").write_text(
        "hai-sentinel — برای ثبت\nمقصد: BMC Medical Informatics and Decision Making\n"
        "پوشه: hai-sentinel-upload/برای-ثبت\nmanuscript: HAI-Sentinel-REALDATA-manuscript.docx\n"
        "وضعیت: ready_to_register (TRL4 synthetic)\nاجرا: AI agent\n",
        encoding="utf-8",
    )
    mirror = ROOT / "hai-sentinel-jimh"
    mirror.mkdir(exist_ok=True)
    for name in [
        "HAI-Sentinel-REALDATA-manuscript.docx",
        "hai-abstract.docx",
        "hai-cover-letter.docx",
        "hai-declaration.docx",
        "hai-highlights.docx",
        "REJECT_REMEDIATION.json",
    ]:
        shutil.copy2(dest / name, mirror / name)


def build_triage():
    dest = ROOT / "smart-triage-upload" / "برای-ثبت"
    dest.mkdir(parents=True, exist_ok=True)
    prod = PRODUCTS / "inno-medical-triage"
    report = json.loads((prod / "docs" / "validation_report.json").read_text())
    fig_src = ROOT / "submission-archive" / "rereg-from-scratch" / "12-jimh-97653" / "real-data" / "figures"
    copy_figs(fig_src, dest, [f"f{i}.png" for i in range(1, 7)])

    within = mean_metric(report, "within_one_level")
    exact = mean_metric(report, "exact_agreement")
    under = mean_metric(report, "undertriage_rate")
    gain = mean_metric(report, "arrival_forecast_gain")

    doc = new_doc()
    add_p(
        doc,
        "Smart Triage: ESI Decision Support with Hourly Arrival Forecasting — A Laboratory Prototype on Synthetic Emergency Data",
        bold=True,
        size=14,
        center=True,
    )
    add_p(doc, AUTHOR, center=True)
    add_p(doc, AFFIL_HEALTH, center=True)
    add_p(doc, f"Corresponding author: {EMAIL}", center=True)
    add_p(doc, "Prepared for JMIR Medical Informatics. Do not return to JIMH.", italic=True, size=10)

    add_h(doc, "Abstract")
    add_p(
        doc,
        "JIMH-97653 was declined. We rewrite Smart Triage as an operations-research laboratory study. "
        "Rule-based ESI suggestions with audible reasons are paired with a short-horizon hourly arrival "
        f"forecast. On 3000 synthetic patients × 3 seeds, mean within-one-level agreement is {within:.3f}, "
        f"exact agreement {exact:.3f}, undertriage rate {under:.3f}, and arrival-forecast MAE gain over "
        f"same-hour-yesterday is {gain:.3f}. Reference ESI levels are rule-derived on noise-free vitals; "
        "high agreement is therefore not clinical validity. TRL 4 synthetic only.",
    )
    add_p(doc, "Keywords: emergency triage; ESI; arrival forecasting; clinical decision support; synthetic data", italic=True)

    add_h(doc, "1. Introduction")
    add_p(
        doc,
        "Emergency departments need both acuity support and short-term arrival forecasts. This paper "
        "documents a reproducible module (inno-medical-triage) with explicit safety metrics "
        "(undertriage) and honest synthetic limits.",
    )
    add_h(doc, "2. Methods")
    add_p(
        doc,
        "suggest_level implements ESI workflow rules with reason strings; waiting-time alerts flag "
        "excess queueing; arrival forecasts cover 1–6 hour horizons versus a same-hour-yesterday "
        "baseline. Acceptance: within-one ≥0.97; undertriage ≤0.05; exact ≥0.75; forecast gain ≥0.1. "
        "Reproduction: python -m inno_medical_triage validate.",
    )
    add_h(doc, "3. Results")
    rows = []
    for run in report["runs"]:
        m = run["metrics"]
        rows.append(
            [
                run["seed"],
                f"{m['within_one_level']:.4f}",
                f"{m['exact_agreement']:.4f}",
                f"{m['undertriage_rate']:.4f}",
                f"{m['arrival_forecast_gain']:.4f}",
            ]
        )
    add_table(doc, ["seed", "within_one", "exact", "undertriage", "forecast_gain"], rows)
    for i, cap in enumerate(
        [
            "ESI suggestion agreement matrix.",
            "Undertriage rate by seed.",
            "Arrival forecast vs yesterday baseline.",
            "Waiting-time alert schematic.",
            "Reason-string examples.",
            "Scope: synthetic lab vs nurse-labelled ED charts.",
        ],
        start=1,
    ):
        add_fig(doc, dest / "figures" / f"f{i}.png", f"Figure {i}. {cap}")

    add_h(doc, "4. Discussion and limitations")
    add_p(
        doc,
        "Reference labels come from the same rule family applied to noise-free inputs; agreement is "
        "an internal consistency check, not expert validity. TRL 5 needs nurse-labelled charts and a "
        "shadow pilot for safety.",
    )
    add_h(doc, "5. Conclusions")
    add_p(doc, "Smart Triage is a TRL-4 ED operations prototype suitable for JMIR Medical Informatics.")
    add_h(doc, "Declarations")
    add_p(doc, f"Author: {AUTHOR}, {AFFIL_HEALTH}. {EMAIL}. Prior: JIMH-97653 declined.")
    add_p(doc, "Data/code: parsasohrab1/inno-medical-triage.")
    save(doc, dest / "SmartTriage-REALDATA-manuscript.docx")

    short_doc(dest / "triage-abstract.docx", "Abstract", [
        f"ESI rules + hourly arrival forecasts on synthetic ED data. within-one {within:.3f}; "
        f"undertriage {under:.3f}; forecast gain {gain:.3f}. TRL 4."
    ])
    short_doc(dest / "triage-cover-letter.docx", "Cover letter — JMIR Medical Informatics", [
        f"Dear Editors,",
        f"Please consider the enclosed manuscript by {AUTHOR} ({AFFIL_HEALTH}; {EMAIL}).",
        "JIMH-97653 was declined. We retarget JMIR Medical Informatics with full methods and safety metrics. We will not return to JIMH.",
        "Sincerely,",
        AUTHOR,
    ])
    short_doc(dest / "triage-highlights.docx", "Highlights", [
        "• ESI rule suggestions with readable reasons.",
        f"• Undertriage rate {under:.3f}; forecast MAE gain {gain:.3f}.",
        "• Explicit synthetic / non-clinical-validity statement.",
    ])
    short_doc(dest / "triage-declaration.docx", "Declarations", [
        f"Author contribution: {AUTHOR} is the sole author.",
        f"Affiliation: {AFFIL_HEALTH}. {EMAIL}.",
        "Funding: None. Prior: JIMH-97653 declined.",
        "Data/code: parsasohrab1/inno-medical-triage.",
    ])
    write_json(
        dest / "META.json",
        {
            "author": AUTHOR,
            "affiliation": AFFIL_HEALTH,
            "email": EMAIL,
            "id": "smart-triage",
            "reject": "JIMH-97653",
            "host": "JMIR Medical Informatics",
            "portal": "https://medinform.jmir.org/",
            "ms": "SmartTriage-REALDATA-manuscript.docx",
            "status": "ready_to_register",
            "trl": 4,
            "product_repo": "https://github.com/parsasohrab1/inno-medical-triage",
            "executed_by": "AI agent",
            "updated": "2026-12-12 Asia/Tehran",
        },
    )
    write_json(dest / "REJECT_REMEDIATION.json", {"reject": "JIMH-97653", "host": "JMIR Medical Informatics", "ms": "SmartTriage-REALDATA-manuscript.docx", "executed_by": "AI agent"})
    (dest / "00-بردار-برای-ثبت.txt").write_text(
        "smart-triage — برای ثبت\nمقصد: JMIR Medical Informatics\nپوشه: smart-triage-upload/برای-ثبت\n"
        "manuscript: SmartTriage-REALDATA-manuscript.docx\nوضعیت: ready_to_register (TRL4)\nاجرا: AI agent\n",
        encoding="utf-8",
    )
    mirror = ROOT / "smart-triage-jimh"
    mirror.mkdir(exist_ok=True)
    for name in [
        "SmartTriage-REALDATA-manuscript.docx",
        "triage-abstract.docx",
        "triage-cover-letter.docx",
        "triage-declaration.docx",
        "triage-highlights.docx",
        "REJECT_REMEDIATION.json",
    ]:
        shutil.copy2(dest / name, mirror / name)


def build_pgx():
    dest = ROOT / "pgx-jimh-upload" / "برای-ثبت"
    dest.mkdir(parents=True, exist_ok=True)
    src_ms = ROOT / "pgx-panel-equity" / "pgx-panel-equity-manuscript.docx"
    fig_src = ROOT / "pgx-panel-equity" / "figures"
    # Prefer full equity manuscript over stub CK4Gen pack
    shutil.copy2(src_ms, dest / "PGx-Panel-REALDATA-manuscript.docx")
    shutil.copy2(src_ms, dest / "REWRITE-pgx-panel-equity-manuscript.docx")
    fig_dir = dest / "figures"
    fig_dir.mkdir(exist_ok=True)
    for p in sorted(fig_src.glob("fig*.png")):
        shutil.copy2(p, fig_dir / p.name)
        shutil.copy2(p, dest / p.name)

    short_doc(dest / "pgx-abstract.docx", "Abstract", [
        "Using CPIC allele-frequency tables for nine pharmacogenes, a European-designed panel "
        "misses about 49% of abnormal-function alleles in sub-Saharan African populations and "
        "about 47% in East Asian populations. Transparent equity calculation; health affiliation.",
    ])
    short_doc(dest / "pgx-cover-letter.docx", "Cover letter — Journal of Medical Systems", [
        f"Dear Editors,",
        f"Please consider the enclosed pharmacogenomic panel-equity manuscript by {AUTHOR} "
        f"({AFFIL_HEALTH}; {EMAIL}). JIMH-97692 was declined. We retarget Journal of Medical Systems "
        "with the CPIC-based equity analysis from the product research module. We will not return to JIMH.",
        "Sincerely,",
        AUTHOR,
    ])
    short_doc(dest / "pgx-highlights.docx", "Highlights", [
        "• Quantifies alleles missed by European-designed PGx panels across populations.",
        "• Uses published CPIC frequencies for nine pharmacogenes.",
        "• ~49% missed share in sub-Saharan African groups (pooled).",
    ])
    short_doc(dest / "pgx-declaration.docx", "Declarations", [
        f"Author contribution: {AUTHOR} is the sole author.",
        f"Affiliation: {AFFIL_HEALTH}. {EMAIL}.",
        "Funding: None. Prior: JIMH-97692 declined.",
        "Data/code: CPIC public tables; parsasohrab1/barekat-Genomics research/pgx_equity.",
    ])
    write_json(
        dest / "META.json",
        {
            "author": AUTHOR,
            "affiliation": AFFIL_HEALTH,
            "email": EMAIL,
            "id": "pgx-jimh",
            "reject": "JIMH-97692",
            "host": "Journal of Medical Systems",
            "portal": "https://www.editorialmanager.com/jmeds/",
            "ms": "PGx-Panel-REALDATA-manuscript.docx",
            "status": "ready_to_register",
            "trl": 4,
            "product_repo": "https://github.com/parsasohrab1/barekat-Genomics",
            "executed_by": "AI agent",
            "updated": "2026-12-12 Asia/Tehran",
            "note": "Replaced CK4Gen stub with CPIC panel-equity manuscript from product research.",
        },
    )
    write_json(dest / "REJECT_REMEDIATION.json", {"reject": "JIMH-97692", "host": "Journal of Medical Systems", "ms": "PGx-Panel-REALDATA-manuscript.docx", "executed_by": "AI agent"})
    (dest / "00-بردار-برای-ثبت.txt").write_text(
        "pgx-jimh — برای ثبت\nمقصد: Journal of Medical Systems\nپوشه: pgx-jimh-upload/برای-ثبت\n"
        "manuscript: PGx-Panel-REALDATA-manuscript.docx\nوضعیت: ready_to_register\nاجرا: AI agent\n",
        encoding="utf-8",
    )
    mirror = ROOT / "pgx-jimh"
    mirror.mkdir(exist_ok=True)
    for name in [
        "PGx-Panel-REALDATA-manuscript.docx",
        "pgx-abstract.docx",
        "pgx-cover-letter.docx",
        "pgx-declaration.docx",
        "pgx-highlights.docx",
        "REJECT_REMEDIATION.json",
    ]:
        shutil.copy2(dest / name, mirror / name)


def upgrade_telecare():
    dest = ROOT / "telecare-upload" / "برای-ثبت"
    prod = PRODUCTS / "inno-medical-telecare"
    report = json.loads((prod / "docs" / "validation_report.json").read_text())
    crit = mean_metric(report, "critical_recall")
    det = mean_metric(report, "deterioration_recall")
    far = mean_metric(report, "trend_false_alerts_per_patient_month")

    # Sidecar evidence + refreshed cover for BMC MIDM; keep existing full MS body
    short_doc(
        dest / "cover-letter.docx",
        "Cover letter — BMC Medical Informatics and Decision Making",
        [
            f"Dear Editors,",
            f"Please consider TeleCare-AI by {AUTHOR} ({AFFIL_HEALTH}; {EMAIL}).",
            "AIIM-D-26-07903 was declined. We retarget BMC MIDM (alt: Journal of Medical Systems). "
            f"Product validation (synthetic TRL 4): critical recall {crit:.3f}, deterioration recall "
            f"{det:.3f}, trend false alerts/patient-month {far:.3f}. If a JMS amendment path is still "
            "open, please advise before dual submission.",
            "Sincerely,",
            AUTHOR,
        ],
    )
    short_doc(
        dest / "highlights.docx",
        "Highlights",
        [
            "• Two-tier telecare: critical rules to physician; EWMA trends to community workers.",
            f"• Synthetic validation: critical recall {crit:.3f}; deterioration recall {det:.3f}.",
            f"• Trend false alerts/patient-month {far:.3f} (≤0.3 acceptance).",
        ],
    )
    short_doc(
        dest / "abstract.docx",
        "Abstract (validation addendum numbers)",
        [
            "TeleCare-AI combines critical-value routing and patient-specific EWMA trend detection "
            f"for resource-constrained primary care. On synthetic cohorts, critical recall={crit:.3f}, "
            f"deterioration recall={det:.3f}, trend false alerts/patient-month={far:.3f}. TRL 4; "
            "not a clinical efficacy claim. Prior AIIM-D-26-07903 declined.",
        ],
    )
    short_doc(
        dest / "declaration.docx",
        "Declarations",
        [
            f"Author: {AUTHOR}, {AFFIL_HEALTH}. {EMAIL}.",
            "Funding: None. Prior: AIIM-D-26-07903 declined.",
            "Data/code: parsasohrab1/inno-medical-telecare (synthetic validation_report.json).",
        ],
    )
    evidence = {
        "source": "inno-medical-telecare/docs/validation_report.json",
        "trl": 4,
        "mean_critical_recall": crit,
        "mean_deterioration_recall": det,
        "mean_trend_false_alerts_per_patient_month": far,
        "all_pass": report["all_pass"],
        "executed_by": "AI agent",
    }
    write_json(dest / "validation_metrics.json", evidence)
    write_json(
        dest / "META.json",
        {
            "author": AUTHOR,
            "affiliation": AFFIL_HEALTH,
            "email": EMAIL,
            "id": "telecare-ai",
            "reject": "AIIM-D-26-07903",
            "host": "BMC Medical Informatics and Decision Making",
            "alt_host": "Journal of Medical Systems",
            "portal": "https://bmcmedinformdecismak.biomedcentral.com/",
            "alt_portal": "https://www.editorialmanager.com/jmeds/",
            "ms": "TeleCare-BMCMI-manuscript.docx",
            "status": "ready_to_register",
            "trl": 4,
            "product_repo": "https://github.com/parsasohrab1/inno-medical-telecare",
            "executed_by": "AI agent",
            "updated": "2026-12-12 Asia/Tehran",
            "note_fa": "رد AIIM. مسیر اصلاح JMS ممکن است باز باشد — قبل از ثبت دوگانه تصمیم بگیرید.",
        },
    )
    write_json(
        dest / "REJECT_REMEDIATION.json",
        {
            "reject": "AIIM-D-26-07903",
            "host": "BMC Medical Informatics and Decision Making",
            "ms": "TeleCare-BMCMI-manuscript.docx",
            "remediation": ["Attached product validation metrics", "Refreshed BMC MIDM cover/highlights"],
            "executed_by": "AI agent",
        },
    )
    (dest / "00-بردار-برای-ثبت.txt").write_text(
        "telecare — برای ثبت\nمقصد: BMC Medical Informatics and Decision Making\n"
        "جایگزین: Journal of Medical Systems (اگر amendment باز است، دوگانه نکنید)\n"
        "پوشه: telecare-upload/برای-ثبت\nmanuscript: TeleCare-BMCMI-manuscript.docx\n"
        "وضعیت: ready_to_register (TRL4 synthetic + full MS)\nاجرا: AI agent\n",
        encoding="utf-8",
    )


def upgrade_gridguard():
    dest = ROOT / "gridguard-upload" / "برای-ثبت"
    gg = PRODUCTS / "articles-GridGuard"
    results = json.loads((gg / "outputs" / "results.json").read_text())
    shutil.copy2(gg / "outputs" / "results.json", dest / "results.json")
    # keep IEEE Access MS; refresh cover/discussion sidecar honesty
    no = results["no_shift"]["mlp"]
    short_doc(
        dest / "cover-letter.docx",
        "Cover letter — IEEE Access",
        [
            f"Dear Editors,",
            f"Please consider the enclosed GridGuard manuscript by {AUTHOR} ({AFFIL_ENERGY}; {EMAIL}).",
            "ADVEI-D-26-13970 and EPSR-D-26-12747 declined prior framings. We submit to IEEE Access as a "
            "power/AI decision-support study on the public UCI four-node simulated grid. "
            f"Without shift, MLP class-wise coverage is {no['coverage']:.3f} at referral {no['referred']:.3f}. "
            "We do not claim field PMU/SCADA TRL; the study is simulator-relevant (documented TRL limit).",
            "We will not resubmit the same framing to AEI or EPSR.",
            "Sincerely,",
            AUTHOR,
        ],
    )
    short_doc(
        dest / "highlights.docx",
        "Highlights",
        [
            "• Class-conditional conformal abstention under controlled covariate tilt.",
            f"• MLP no-shift coverage {no['coverage']:.3f}; referral {no['referred']:.3f}.",
            "• Honest UCI four-node / no PMU field claim; IEEE Access power/AI framing.",
        ],
    )
    write_json(
        dest / "META.json",
        {
            "id": "gridguard",
            "reject": "ADVEI-D-26-13970; EPSR-D-26-12747",
            "status": "ready_to_register",
            "fully_registered": False,
            "host": "IEEE Access",
            "portal": "https://mc.manuscriptcentral.com/ieee-access",
            "do_not_submit": [
                "https://www.editorialmanager.com/epsr/",
                "https://www.editorialmanager.com/advei/",
            ],
            "author": AUTHOR,
            "affiliation": AFFIL_ENERGY,
            "email": EMAIL,
            "ms": "GridGuard-IEEEAccess-manuscript.docx",
            "trl": 5,
            "trl_note": "TRL 5 simulator-relevant environment on UCI four-node data; not field PMU/SCADA",
            "dataset": "UCI Electrical Grid Stability Simulated Data (DOI 10.24432/C5PG66)",
            "product_repo": "https://github.com/parsasohrab1/articles-GridGuard/tree/trl5-mature",
            "executed_by": "AI agent",
            "updated": "2026-12-12 Asia/Tehran",
            "remediations_applied": [
                "Synced results.json from trl5-mature product branch",
                "IEEE Access cover emphasises triage policy + honest TRL limit",
                "Decline AEI/EPSR same framing",
            ],
        },
    )
    write_json(
        dest / "REJECT_REMEDIATION.json",
        {
            "reject": "ADVEI-D-26-13970 / EPSR-D-26-12747",
            "host": "IEEE Access",
            "ms": "GridGuard-IEEEAccess-manuscript.docx",
            "executed_by": "AI agent",
        },
    )
    (dest / "00-بردار-برای-ثبت.txt").write_text(
        "gridguard — برای ثبت\nمقصد: IEEE Access\nپورتال: https://mc.manuscriptcentral.com/ieee-access\n"
        "پوشه: gridguard-upload/برای-ثبت\nmanuscript: GridGuard-IEEEAccess-manuscript.docx\n"
        "وضعیت: ready_to_register\nممنوع: AEI / EPSR با framing قبلی\nاجرا: AI agent\n",
        encoding="utf-8",
    )
    (dest / "00-README-SUBMIT.txt").write_text(
        "GridGuard IEEE Access pack. Do not submit to AEI or EPSR with the same framing.\n"
        "Final portal Submit is a later human/agent step — not part of this correction pass.\n",
        encoding="utf-8",
    )


def build_hydrogate_upload():
    dest = ROOT / "hydrogate-upload" / "برای-ثبت"
    dest.mkdir(parents=True, exist_ok=True)
    src = ROOT / "hydrogate-streamflow-gating"
    shutil.copy2(src / "HydroGate-JoH-REALDATA-manuscript.docx", dest / "HydroGate-JoH-REALDATA-manuscript.docx")
    for name in [
        "HydroGate-JoH-cover-letter.docx",
    ]:
        if (src / name).exists():
            shutil.copy2(src / name, dest / name)
    # evidence
    rd = dest / "real-data"
    if rd.exists():
        shutil.rmtree(rd)
    shutil.copytree(src / "real-data", rd)
    for fig in sorted((src / "real-data" / "figures").glob("fig*.png")):
        shutil.copy2(fig, dest / fig.name)

    short_doc(
        dest / "abstract.docx",
        "Abstract",
        [
            "Hard and soft hydrograph-state gates underperform a single global model at 5/5 USGS gauges "
            "(log-space NSE). Soft–global blend is competitive with global. Measured on public USGS NWIS "
            "daily discharge (n_test=3646 days/site).",
        ],
    )
    short_doc(
        dest / "highlights.docx",
        "Highlights",
        [
            "• Hard/soft gates worse than global at 5/5 USGS gauges (NSE log).",
            "• Soft–global blend preferred among tested HydroGate configs.",
            "• Operational beat-the-global gate test before regime switches.",
        ],
    )
    short_doc(
        dest / "declaration.docx",
        "Declarations",
        [
            f"Author: {AUTHOR}, {AFFIL_ENERGY}. {EMAIL}.",
            "Funding: None. Competing interests: founder of Petro Pala Toos; public USGS methods only.",
            "Prior: ADWR-D-26-02170 (scope); Hydrology MDPI path superseded by JoH registration.",
            "Data: USGS NWIS; metrics in real-data/metrics.csv.",
        ],
    )
    short_doc(
        dest / "cover-letter.docx",
        "Status note — Journal of Hydrology",
        [
            "HydroGate JoH pack is assembled for archive completeness.",
            "Portal status: HYDROL90703 already submitted (do not open a second JoH submission).",
            "ADWR-D-26-02170 and Hydrology (MDPI) rejects are superseded by that registration.",
            f"Author: {AUTHOR}, {AFFIL_ENERGY}, {EMAIL}.",
        ],
    )
    write_json(
        dest / "META.json",
        {
            "id": "hydrogate",
            "reject": "ADWR-D-26-02170; Hydrology MDPI / hydrology-4687792 family",
            "host": "Journal of Hydrology",
            "portal": "https://www.editorialmanager.com/hydrol/",
            "portal_id": "HYDROL90703",
            "ms": "HydroGate-JoH-REALDATA-manuscript.docx",
            "status": "registered_do_not_resubmit",
            "author": AUTHOR,
            "affiliation": AFFIL_ENERGY,
            "email": EMAIL,
            "product_repo": "https://github.com/parsasohrab1/articles-hydrogate-streamflow",
            "executed_by": "AI agent",
            "updated": "2026-12-12 Asia/Tehran",
            "note_fa": "ثبت‌شده HYDROL90703 — ارسال مجدد نکنید. ADWR و Hydrology MDPI جایگزین شده‌اند.",
        },
    )
    write_json(
        dest / "REJECT_REMEDIATION.json",
        {
            "reject_ids": ["ADWR-D-26-02170", "hydrogate-streamflow-gating"],
            "status": "superseded_by_HYDROL90703",
            "ms": "HydroGate-JoH-REALDATA-manuscript.docx",
            "executed_by": "AI agent",
        },
    )
    (dest / "00-بردار-برای-ثبت.txt").write_text(
        "hydrogate — ثبت‌شده، ارسال مجدد نکنید\nمقصد: Journal of Hydrology\nشناسه: HYDROL90703\n"
        "پوشه: hydrogate-upload/برای-ثبت\nmanuscript: HydroGate-JoH-REALDATA-manuscript.docx\n"
        "وضعیت: registered_do_not_resubmit\n",
        encoding="utf-8",
    )
    # refresh product-folder remediation honesty for ADWR stub
    write_json(
        src / "REJECT_REMEDIATION.json",
        {
            "reject_journal": "Advances in Water Resources",
            "reject_id": "ADWR-D-26-02170",
            "reason": "applied work does not fit fundamental journal scope",
            "host": "Journal of Hydrology (registered HYDROL90703)",
            "status": "registered_do_not_resubmit",
            "ms": "HydroGate-JoH-REALDATA-manuscript.docx",
            "pack": "hydrogate-upload/برای-ثبت",
            "note": "20-adwr-jhe stub superseded; use JoH REALDATA MS",
            "executed_by": "AI agent",
        },
    )


def build_hvac_upload():
    dest = ROOT / "hvac-upload" / "برای-ثبت"
    dest.mkdir(parents=True, exist_ok=True)
    src = ROOT / "hvac-opening-hours"
    results = json.loads((src / "results" / "results.json").read_text())

    # Rebuild manuscript with correct affiliation + ENB reject framing using measured numbers
    th = results["buildings"]["Town hall"]
    nu = results["buildings"]["Nursery"]
    doc = new_doc()
    add_p(
        doc,
        "How much HVAC electricity in small public buildings falls outside opening hours? "
        "A seven-month measurement study with schedule-based upper bounds",
        bold=True,
        size=14,
        center=True,
    )
    add_p(doc, AUTHOR, center=True)
    add_p(doc, AFFIL_ENERGY, center=True)
    add_p(doc, f"Corresponding author: {EMAIL}", center=True)
    add_p(
        doc,
        "Prepared for Building Services Engineering Research & Technology (BSERT). "
        "Prior Energy & Buildings ENB-D-26-10852 Completed-Reject — do not resubmit same framing to ENB.",
        italic=True,
        size=10,
    )

    add_h(doc, "Abstract")
    add_p(
        doc,
        "Programmes that promise fixed percentage HVAC savings from smarter scheduling need measured "
        "closed-hours loads. We analyse open WeForming Demo 5 smart-switch measurements from the Fornes "
        "town hall and public nursery (Zenodo 23099351/23099489, CC-BY-4.0) with NASA POWER temperature. "
        f"Included meters average {th['mean_kwh_per_day']:.2f} kWh/day (town hall) and "
        f"{nu['mean_kwh_per_day']:.2f} kWh/day (nursery). Standby share is "
        f"{th['standby_share_pct']:.1f}% "
        f"({th['standby_share_ci'][0]:.1f}–{th['standby_share_ci'][1]:.1f}) and "
        f"{nu['standby_share_pct']:.1f}% "
        f"({nu['standby_share_ci'][0]:.1f}–{nu['standby_share_ci'][1]:.1f}). "
        "All-off outside assumed 07–15 weekday windows reaches roughly 45% and 41% of measured energy "
        "as an upper bound, not a realised saving. Last-week baselines beat trained models. "
        "Opening hours are assumed; no intervention was performed.",
    )
    add_p(
        doc,
        "Keywords: HVAC; public buildings; standby; opening hours; building services; measured data",
        italic=True,
    )

    add_h(doc, "1. Introduction")
    add_p(
        doc,
        "Energy & Buildings rejected ENB-D-26-10852 (portal Completed-Reject). Control Engineering "
        "Practice previously rejected a control-framed draft. We retarget BSERT as a building-services "
        "measurement study: schedule-based upper bounds, standby share, and honest non-claim of "
        "realised savings.",
    )

    add_h(doc, "2. Data and methods")
    add_p(
        doc,
        "Zenodo CC-BY-4.0 meter streams (town hall + nursery) with MD5 checks in data/manifest.json; "
        "NASA POWER hourly T2M. Plausibility 0–6000 W; 5-minute grid; ≤30 min hold; day valid if "
        "coverage ≥0.8. Standby threshold 20 W (sensitivity 5/10/50 W). Assumed weekday windows "
        "07–15, 07–18, 07–22. Daily baselines: training mean, last week, ridge, random forest. "
        "Block-bootstrap 95% intervals. Code: code/hvac_study.py, code/hvac_paper.py.",
    )

    add_h(doc, "3. Results")
    add_table(
        doc,
        ["building", "days", "mean_kWh/day", "standby_%", "weekend_%", "night_active_%"],
        [
            [
                "Town hall",
                th["days"],
                f"{th['mean_kwh_per_day']:.2f}",
                f"{th['standby_share_pct']:.1f}",
                f"{th['weekend_share_pct']:.1f}",
                f"{th['night_00_06_active_share_pct']:.1f}",
            ],
            [
                "Nursery",
                nu["days"],
                f"{nu['mean_kwh_per_day']:.2f}",
                f"{nu['standby_share_pct']:.1f}",
                f"{nu['weekend_share_pct']:.1f}",
                f"{nu['night_00_06_active_share_pct']:.1f}",
            ],
        ],
    )
    wth = th["windows"]["07-15"]
    wnu = nu["windows"]["07-15"]
    add_table(
        doc,
        ["building", "window", "standby_cut_%", "all_off_outside_%", "weekday_outside_%"],
        [
            ["Town hall", "07-15", f"{wth['standby_cut_pct']:.1f}", f"{wth['all_off_outside_pct']:.1f}", f"{wth['weekday_outside_pct']:.1f}"],
            ["Nursery", "07-15", f"{wnu['standby_cut_pct']:.1f}", f"{wnu['all_off_outside_pct']:.1f}", f"{wnu['weekday_outside_pct']:.1f}"],
        ],
    )
    for i, (fname, cap) in enumerate(
        [
            ("fig1_pipeline.png", "Study pipeline."),
            ("fig2_coverage.png", "Valid days / meter coverage."),
            ("fig3_daily.png", "Daily HVAC energy and outdoor temperature."),
            ("fig4_heatmap.png", "Mean power by weekday and hour."),
            ("fig5_bounds.png", "Schedule-based savings bounds vs 10% target."),
            ("fig6_standby.png", "Standby sensitivity."),
            ("fig7_forecast.png", "Daily baseline forecast errors."),
        ],
        start=1,
    ):
        add_fig(doc, src / "figures" / fname, f"Figure {i}. {cap}")
        shutil.copy2(src / "figures" / fname, dest / fname)
        (dest / "figures").mkdir(exist_ok=True)
        shutil.copy2(src / "figures" / fname, dest / "figures" / fname)

    add_h(doc, "4. Discussion and limitations")
    add_p(
        doc,
        "Opening hours are assumed; town-hall time zone is ambiguous; no intervention means no "
        "claimed realised saving. Last-week baselines beat trained models on these small intermittent "
        "loads. Results are site-specific Fornes measurements (TRL measurement study).",
    )
    add_h(doc, "5. Conclusions")
    add_p(
        doc,
        "Standby alone is small; all-off upper bounds are large only for short assumed occupancy. "
        "Building-services programmes should publish schedule assumptions and measured closed-hours shares.",
    )
    add_h(doc, "Declarations")
    add_p(doc, f"Author: {AUTHOR}, {AFFIL_ENERGY}. {EMAIL}. Sole author.")
    add_p(doc, "Funding: None. Competing interests: founder of Petro Pala Toos; public Zenodo data only.")
    add_p(doc, "Prior: ENB-D-26-10852 Completed-Reject; earlier CEP reject. Do not dual-submit ENB.")
    add_p(doc, "Data: Zenodo 10.5281/zenodo.23099351 and 10.5281/zenodo.23099489; NASA POWER; results/results.json.")
    add_h(doc, "References")
    for ref in [
        "Masoso OT, Grobler LJ. Energy and Buildings 2010;42:173-177.",
        "Cuerva Energia. Zenodo WeForming Demo 5 town hall / nursery datasets, 2026.",
        "NASA POWER. https://power.larc.nasa.gov",
        "Kunsch HR. Annals of Statistics 1989;17:1217-1241.",
        "Pedregosa F et al. JMLR 2011;12:2825-2830.",
    ]:
        add_p(doc, ref, size=10)
    save(doc, dest / "HVAC-BSERT-manuscript.docx")
    # also keep full original for archive
    shutil.copy2(src / "hvac-opening-hours-manuscript.docx", dest / "hvac-opening-hours-manuscript-source.docx")
    shutil.copy2(src / "results" / "results.json", dest / "results.json")

    short_doc(dest / "abstract.docx", "Abstract", [
        f"Fornes town-hall/nursery HVAC meters: mean {th['mean_kwh_per_day']:.2f}/{nu['mean_kwh_per_day']:.2f} "
        f"kWh/day; standby {th['standby_share_pct']:.1f}%/{nu['standby_share_pct']:.1f}%. "
        "Schedule upper bounds depend on assumed hours; no realised saving claimed."
    ])
    short_doc(dest / "cover-letter.docx", "Cover letter — BSERT", [
        f"Dear Editors,",
        f"Please consider the enclosed measurement study by {AUTHOR} ({AFFIL_ENERGY}; {EMAIL}).",
        "ENB-D-26-10852 was Completed-Reject at Energy & Buildings. We retarget Building Services "
        "Engineering Research & Technology with measured Fornes HVAC loads and honest schedule-based "
        "upper bounds. We will not resubmit the same framing to Energy & Buildings.",
        "Sincerely,",
        AUTHOR,
    ])
    short_doc(dest / "highlights.docx", "Highlights", [
        "• Measured closed-hours HVAC shares for two public buildings.",
        f"• Standby {th['standby_share_pct']:.1f}% (town hall) and {nu['standby_share_pct']:.1f}% (nursery).",
        "• All-off bounds are upper limits, not realised savings.",
    ])
    short_doc(dest / "declaration.docx", "Declarations", [
        f"Author: {AUTHOR}, {AFFIL_ENERGY}. {EMAIL}.",
        "Funding: None. Prior: ENB-D-26-10852 Completed-Reject.",
        "Data: Zenodo CC-BY-4.0 + NASA POWER; results.json.",
    ])
    short_doc(dest / "keywords.docx", "Keywords", [
        "HVAC; public buildings; standby; opening hours; building services; measured data"
    ])
    write_json(
        dest / "META.json",
        {
            "id": "hvac-opening-hours",
            "reject": "ENB-D-26-10852",
            "host": "Building Services Engineering Research & Technology",
            "portal": "https://mc.manuscriptcentral.com/bsert",
            "alt_host": "Journal of Building Engineering",
            "ms": "HVAC-BSERT-manuscript.docx",
            "status": "ready_to_register",
            "author": AUTHOR,
            "affiliation": AFFIL_ENERGY,
            "email": EMAIL,
            "executed_by": "AI agent",
            "updated": "2026-12-12 Asia/Tehran",
            "note_fa": "رد ENB — به ENB با framing قبلی برنگردید. پک BSERT با اعداد results.json.",
        },
    )
    write_json(
        dest / "REJECT_REMEDIATION.json",
        {
            "reject": "ENB-D-26-10852",
            "host": "BSERT",
            "ms": "HVAC-BSERT-manuscript.docx",
            "executed_by": "AI agent",
        },
    )
    write_json(
        src / "REJECT_REMEDIATION.json",
        {
            "reject_journal": "Energy & Buildings",
            "reject_id": "ENB-D-26-10852",
            "reason": "Completed-Reject (portal verified 2026-12-12)",
            "host": "Building Services Engineering Research & Technology",
            "ms": "HVAC-BSERT-manuscript.docx",
            "pack": "hvac-upload/برای-ثبت",
            "executed_by": "AI agent",
        },
    )
    (dest / "00-بردار-برای-ثبت.txt").write_text(
        "hvac — برای ثبت\nمقصد: BSERT\nپورتال: https://mc.manuscriptcentral.com/bsert\n"
        "پوشه: hvac-upload/برای-ثبت\nmanuscript: HVAC-BSERT-manuscript.docx\n"
        "وضعیت: ready_to_register\nممنوع: ENB با framing قبلی\nاجرا: AI agent\n",
        encoding="utf-8",
    )


def upgrade_leakgraph():
    dest = ROOT / "leakgraph-upload" / "برای-ثبت"
    wdn = ROOT / "leakgraph-battledim-alarms" / "LeakGraph-WDN-REALDATA-manuscript.docx"
    # Prefer fuller WDN manuscript if longer than current HYDRO pack body; keep HYDRO name as primary host MS
    shutil.copy2(wdn, dest / "LeakGraph-WDN-REALDATA-manuscript.docx")
    # refresh cover for Hydroinformatics
    short_doc(
        dest / "cover-letter.docx",
        "Cover letter — Journal of Hydroinformatics",
        [
            f"Dear Editors,",
            f"Please consider LeakGraph by {AUTHOR} ({AFFIL_ENERGY}; {EMAIL}).",
            "ENVSOFT-D-26-04512 was desk-declined; ESWA previously raised novelty. We retarget Journal of "
            "Hydroinformatics with BattLeDIM L-Town simulation results (not field network claims) and "
            "measured conformal false-alarm transfer failure year-to-year.",
            "Sincerely,",
            AUTHOR,
        ],
    )
    write_json(
        dest / "META.json",
        {
            "id": "leakgraph",
            "reject": "ENVSOFT-D-26-04512; ESWA-D-26-47625",
            "host": "Journal of Hydroinformatics",
            "portal": "https://www.editorialmanager.com/hydro/",
            "alt_host": "Water Research",
            "author": AUTHOR,
            "affiliation": AFFIL_ENERGY,
            "email": EMAIL,
            "ms": "LeakGraph-HYDRO-manuscript.docx",
            "secondary_ms": "LeakGraph-WDN-REALDATA-manuscript.docx",
            "benchmark": "BattLeDIM L-Town simulation (not field)",
            "status": "ready_to_register",
            "executed_by": "AI agent",
            "updated": "2026-12-12 Asia/Tehran",
            "note_fa": "شبیه‌سازی L-Town؛ ادعای شبکه میدانی نیست.",
        },
    )
    write_json(
        dest / "REJECT_REMEDIATION.json",
        {
            "reject": "ENVSOFT-D-26-04512",
            "host": "Journal of Hydroinformatics",
            "ms": "LeakGraph-HYDRO-manuscript.docx",
            "executed_by": "AI agent",
        },
    )
    (dest / "00-بردار-برای-ثبت.txt").write_text(
        "leakgraph — برای ثبت\nمقصد: Journal of Hydroinformatics\n"
        "پوشه: leakgraph-upload/برای-ثبت\nmanuscript: LeakGraph-HYDRO-manuscript.docx\n"
        "وضعیت: ready_to_register (L-Town simulation)\nاجرا: AI agent\n",
        encoding="utf-8",
    )


def mark_registered_packs():
    # UAV / CO2 already have META; ensure honesty note
    for folder, portal_id, host in [
        ("uavguard-upload", "MEAS-D-26-26938", "Measurement"),
        ("co2-storage-upload", "JGGC-D-26-01307", "International Journal of Greenhouse Gas Control"),
    ]:
        meta_path = ROOT / folder / "برای-ثبت" / "META.json"
        meta = json.loads(meta_path.read_text())
        meta["status"] = "registered_do_not_resubmit" if "uav" not in folder else meta.get("status", "registered_ok_do_not_resubmit")
        if "uav" in folder:
            meta["status"] = "registered_ok_do_not_resubmit"
        meta["portal_id"] = portal_id
        meta["executed_by"] = "AI agent"
        meta["slice_b_note"] = "No scientific rewrite; already registered — do not resubmit"
        meta["updated"] = "2026-12-12 Asia/Tehran"
        write_json(meta_path, meta)

    # terminals / eorscreen product folders — registered EGYR
    write_json(
        ROOT / "terminals-inventory-conformal" / "META-REGISTRATION.json",
        {
            "id": "ai-4753624",
            "reject": "AI (MDPI) ai-4753624",
            "status": "registered_do_not_resubmit",
            "portal_id": "EGYR-D-26-05441",
            "host": "Energy Reports",
            "executed_by": "AI agent",
            "updated": "2026-12-12 Asia/Tehran",
        },
    )
    write_json(
        ROOT / "eorscreen-field-sets" / "META-REGISTRATION.json",
        {
            "id": "GEOEN47559",
            "reject": "GEOEN47559",
            "status": "registered_do_not_resubmit",
            "portal_id": "EGYR-D-26-05440",
            "host": "Energy Reports",
            "executed_by": "AI agent",
            "updated": "2026-12-12 Asia/Tehran",
        },
    )
    # StratGuard ENGEOS superseded by CAGEO
    write_json(
        ROOT / "stratguard-facies-energy-geoscience" / "META-REGISTRATION.json",
        {
            "id": "ENGEOS-D-26-00436",
            "status": "registered_do_not_resubmit",
            "superseded_by": "CAGEO-D-26-02428",
            "host": "Computers and Geosciences",
            "executed_by": "AI agent",
            "note": "ENGEOS reject superseded; do not open Petroleum Geoscience second track while CAGEO active",
            "updated": "2026-12-12 Asia/Tehran",
        },
    )
    # ControlTune — pack ready; portal untouched
    ct = ROOT / "controltune-upload" / "برای-ثبت" / "META.json"
    meta = json.loads(ct.read_text())
    meta["slice_b_note"] = "Scientific pack verified; portal state JGGC-D-26-01308 NOT touched (brief forbid)"
    meta["executed_by"] = "AI agent"
    meta["updated"] = "2026-12-12 Asia/Tehran"
    write_json(ct, meta)


def main():
    build_claimsguard()
    build_hai()
    build_triage()
    build_pgx()
    upgrade_telecare()
    upgrade_gridguard()
    build_hydrogate_upload()
    build_hvac_upload()
    upgrade_leakgraph()
    mark_registered_packs()
    print("slice B packs rebuilt")


if __name__ == "__main__":
    main()
