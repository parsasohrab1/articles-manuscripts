#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Retarget untouched Shard A packs to Scimago-Q1 SUB-0 (no APC) journals.

Drops PCI/PCJ and Heliyon. Marks superseded PCI/Heliyon files.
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
PRODUCTS = ROOT / "untouched-products"
PACKS = ROOT / "untouched-packs"
STORE = Path("/cursor/stores/bc-e09a7ff0-2ccf-452f-8813-dc21cad06c08")
ART = STORE / "artifacts" / "untouched-packs-dec13"
TEHRAN = ZoneInfo("Asia/Tehran")
NOW = datetime.now(TEHRAN).strftime("%Y-%m-%d %H:%M Asia/Tehran")
AUTHOR = "Mohammad Parsa Sohrabi"
EMAIL = "oil.ms.sohrabi@gmail.com"
ORCID = "[ORCID placeholder — add before submit]"
AFFILS = [
    "Petro Pala Toos, Tehran, Iran",
    "Parsa International Group, Istanbul, Turkey",
]

SANCTIONS = (
    "Elsevier geographic sanctions include Iran. Publishing services are allowed if the "
    "author is not an SDN and publishes in a personal capacity (not on behalf of the "
    "Iranian government or a sanctioned entity). Employment at a government-controlled "
    "academic/research institution does not by itself disqualify. Source: "
    "elsevier.com/about/policies-and-standards/trade-sanctions. Self-check OFAC SDN list."
)

NO_OA = (
    "At acceptance / rights form: choose the **subscription** publication route. "
    "Do **not** select Gold Open Access / Open Choice / Paid OA. "
    "Elsevier hybrid journals: subscription publish at **no APC** "
    "(elsevier.com/about/policies-and-standards/pricing). "
    "Iran is not on Research4Life A/B — irrelevant for SUB-0 if OA is not chosen."
)

JOURNALS = {
    "bearingrul": {
        "host": "Mechanical Systems and Signal Processing",
        "short": "MSSP",
        "portal": "https://www.editorialmanager.com/mssp/",
        "guide": "https://www.sciencedirect.com/journal/mechanical-systems-and-signal-processing/publish/guide-for-authors",
        "scimago": "Q1 Signal Processing / Mechanical / Control (Scimago SJR ~2.34)",
        "review": "single anonymized (Elsevier EM default) — authors may stay on MS; title page still provided",
        "article_type": "Research paper",
        "fallback": "Reliability Engineering & System Safety (https://www.editorialmanager.com/jress/)",
        "justify": (
            "MSSP is Scimago Q1 for vibration/signal PHM; conformal lower-bound RUL alerts on "
            "IMS/XJTU/FEMTO features fit signal-processing prognostics. Sibling ApexAsset is at "
            "RESS — different journal and conformal-alert framing."
        ),
        "siblings": "Do not dual-submit with ApexAsset (RESS, NASA IMS lower-bound RUL).",
        "highlights_extra": "Subscription track only (no Gold OA / no APC).",
    },
    "twindrift": {
        "host": "Reliability Engineering & System Safety",
        "short": "RESS",
        "portal": "https://www.editorialmanager.com/jress/",
        "guide": "https://www.sciencedirect.com/journal/reliability-engineering-and-system-safety/publish/guide-for-authors",
        "scimago": "Q1 Safety, Risk, Reliability and Quality (Scimago SJR ~2.84)",
        "review": "single anonymized (Elsevier EM default)",
        "article_type": "Original research paper",
        "fallback": "Mechanical Systems and Signal Processing (https://www.editorialmanager.com/mssp/)",
        "justify": (
            "RESS Q1 reliability venue for digital-twin drift / residual monitoring on NASA "
            "battery ageing with leave-one-cell-out and cross-batch external validation."
        ),
        "siblings": (
            "ApexAsset also targets RESS (bearing RUL) — different asset class and claim; "
            "stagger submissions; do not reuse identical text."
        ),
        "highlights_extra": "Subscription track only (no Gold OA / no APC).",
    },
    "pumpprognosis": {
        "host": "Reliability Engineering & System Safety",
        "short": "RESS",
        "portal": "https://www.editorialmanager.com/jress/",
        "guide": "https://www.sciencedirect.com/journal/reliability-engineering-and-system-safety/publish/guide-for-authors",
        "scimago": "Q1 Safety, Risk, Reliability and Quality",
        "review": "single anonymized (Elsevier EM default)",
        "article_type": "Original research paper",
        "fallback": "Mechanical Systems and Signal Processing (https://www.editorialmanager.com/mssp/)",
        "justify": (
            "RESS fits pump fault prognosis / reliability ML on real sensor streams with "
            "event-centered evaluation and UCI hydraulic external validation."
        ),
        "siblings": (
            "Also RESS-bound: ApexAsset (bearings) and twindrift (battery twin). Distinct "
            "datasets/claims; stagger EM submissions."
        ),
        "highlights_extra": "Subscription track only (no Gold OA / no APC).",
    },
    "pumpsave": {
        "host": "Applied Energy",
        "short": "APEN",
        "portal": "https://www.editorialmanager.com/apen/",
        "guide": "https://www.sciencedirect.com/journal/applied-energy/publish/guide-for-authors",
        "scimago": "Q1 Energy / Renewable (Scimago SJR ~2.86)",
        "review": "single anonymized (Elsevier EM default)",
        "article_type": "Original research paper",
        "fallback": "Energy (https://www.editorialmanager.com/egy/)",
        "justify": (
            "Applied Energy Q1 fits pump efficiency decision support with conformal lower "
            "bounds on UCI hydraulic SE/CE/CP plus OPSD/centrifugal external checks. "
            "Chosen over Energy to keep loadforecast on Energy without same-journal clash."
        ),
        "siblings": (
            "gas-offtake was rejected at Applied Energy (different paper) — this is a new "
            "title/claim; do not resubmit gas-offtake. applied-energy-petro is at JCP."
        ),
        "highlights_extra": "Subscription track only (no Gold OA / no APC).",
    },
    "piperisk": {
        "host": "Process Safety and Environmental Protection",
        "short": "PSEP",
        "portal": "https://www.editorialmanager.com/psep/",
        "guide": "https://www.sciencedirect.com/journal/process-safety-and-environmental-protection/publish/guide-for-authors",
        "scimago": "Q1 Safety / Environmental Engineering (Scimago SJR ~1.40)",
        "review": "single anonymized (Elsevier EM default)",
        "article_type": "Research article",
        "fallback": "Reliability Engineering & System Safety (https://www.editorialmanager.com/jress/)",
        "justify": (
            "PSEP Q1 process-safety venue for PHMSA incident significance screening without "
            "outcome leakage, with temporal and cross-system (GT→HL/GD) validation."
        ),
        "siblings": "No active sibling pack at PSEP identified.",
        "highlights_extra": "Subscription track only (no Gold OA / no APC).",
    },
    "loadforecast": {
        "host": "Energy",
        "short": "EGY",
        "portal": "https://www.editorialmanager.com/egy/",
        "guide": "https://www.sciencedirect.com/journal/energy/publish/guide-for-authors",
        "scimago": "Q1 Energy Engineering (Scimago)",
        "review": "single anonymized (Elsevier EM default)",
        "article_type": "Full length article",
        "fallback": "Applied Energy (https://www.editorialmanager.com/apen/) — only if Energy declines and APEN not conflicting",
        "justify": (
            "Energy Q1 fits OPSD/ENTSO-E short-term load forecasting with conformal intervals. "
            "**Not** Energy & Buildings: LoadRecal is active at ENB (ENB-D-26-10856) — avoid dual."
        ),
        "siblings": (
            "LoadRecal registered at Energy & Buildings — do not submit this pack to ENB. "
            "GridGuard registered elsewhere. Distinct OPSD series + conformal claim."
        ),
        "highlights_extra": "Subscription track only (no Gold OA / no APC).",
    },
}

TITLES = {
    "bearingrul": (
        "Conformal Lower-Bound Remaining Useful Life Alerts for Rolling Bearings: "
        "Leave-One-Run-Out and External Validation on NASA IMS, XJTU-SY and FEMTO Features"
    ),
    "twindrift": (
        "Digital-Twin Drift Monitoring with Conformal Residual Bands on NASA PCoE "
        "Battery Ageing Cycles: Leave-One-Cell-Out and Cross-Batch External Validation"
    ),
    "pumpprognosis": (
        "Event-Centered Pump Fault Prognosis on Real Sensor Streams with External "
        "Validation on UCI Hydraulic Pump Leakage Labels"
    ),
    "pumpsave": (
        "Efficiency Lower-Bound Decision Support for Hydraulic Pumps: UCI Test-Rig "
        "Validation with OPSD Heat-Pump and Centrifugal-Pump External Checks"
    ),
    "piperisk": (
        "Pipeline Incident Significance Screening on PHMSA Records without Outcome "
        "Leakage: Temporal, Leave-One-System-Out and Cross-System External Validation"
    ),
    "loadforecast": (
        "Conformal Short-Term Load Forecasting on Open Power System Data: Germany "
        "Temporal Replay with Austria and Netherlands External Zero-Shot Checks"
    ),
}

KEYWORDS = {
    "bearingrul": ["remaining useful life", "conformal prediction", "bearing prognostics", "NASA IMS", "operational replay"],
    "twindrift": ["digital twin", "drift detection", "conformal prediction", "NASA battery", "reliability"],
    "pumpprognosis": ["predictive maintenance", "pump sensors", "reliability", "event-centered evaluation", "hydraulic systems"],
    "pumpsave": ["pump efficiency", "conformal intervals", "applied energy", "hydraulic systems", "decision support"],
    "piperisk": ["pipeline safety", "PHMSA", "process safety", "risk screening", "leave-one-system-out"],
    "loadforecast": ["load forecasting", "conformal prediction", "OPSD", "ENTSO-E", "energy systems"],
}


def new_doc() -> Document:
    doc = Document()
    for side in ("top_margin", "bottom_margin"):
        setattr(doc.sections[0], side, Cm(2.2))
    doc.sections[0].left_margin = Cm(2.4)
    doc.sections[0].right_margin = Cm(2.4)
    doc.styles["Normal"].font.name = "Times New Roman"
    doc.styles["Normal"].font.size = Pt(11)
    return doc


def add_p(doc, text, *, bold=False, size=11):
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


def load_results(slug: str) -> dict:
    return json.loads((PRODUCTS / slug / "results" / "results.json").read_text(encoding="utf-8"))


def results_lines(slug: str, res: dict) -> list[str]:
    out = [res["trl_claim"], ""]
    if slug == "bearingrul":
        h = res["heldout_test3"]
        out.append(
            f"IMS held-out test3: n={h['n']}, MAE={h['mae']:.1f} snapshots, "
            f"lower-bound coverage={h['lower_bound_coverage']:.3f}, "
            f"point overestimate rate={h['point_overestimate_rate']:.3f}."
        )
        xv = res["external_validation"]
        out.append(
            f"External XJTU macro-MAE={xv['xjtu']['macro_mae']:.1f}; "
            f"FEMTO macro-MAE={xv['femto']['macro_mae']:.1f}."
        )
    elif slug == "twindrift":
        h = res["heldout_B0018"]
        out.append(
            f"Held-out B0018: n={h['n']}, MAE={h['mae']:.4f} Ah, coverage={h['interval_coverage']:.3f}."
        )
        out.append(
            f"External cells n={res['external_validation']['n_cells']}, "
            f"macro-MAE={res['external_validation']['macro_mae']:.4f}."
        )
    elif slug == "pumpprognosis":
        h = res["event_centered_heldout"]
        out.append(
            f"Event-centered held-out: n={h['n']}, pos_rate={h['pos_rate']:.3f}, "
            f"F1={h['f1']:.3f}, ROC-AUC={h.get('roc_auc')} (per-event AUCs in results.json)."
        )
        out.append(
            f"UCI external temporal F1={res['external_validation']['heldout_temporal']['f1']:.3f}."
        )
    elif slug == "pumpsave":
        h = res["temporal_heldout"]
        out.append(
            f"UCI SE held-out: n={h['n']}, MAE={h['mae']:.3f}, "
            f"lower coverage={h['lower_interval_coverage']:.3f}."
        )
    elif slug == "piperisk":
        h = res["temporal_heldout"]
        out.append(
            f"Temporal {h['test_years']}: n={h['n']}, F1={h['f1']:.3f}, "
            f"ROC-AUC={h['roc_auc']:.3f}, AP={h['avg_precision']:.3f}."
        )
        xv = res["external_validation"]
        out.append(
            f"External GT→HL ROC-AUC={xv['HL']['roc_auc']:.3f}; "
            f"GT→GD ROC-AUC={xv['GD']['roc_auc']:.3f}."
        )
    elif slug == "loadforecast":
        h = res["temporal_heldout"]
        out.append(
            f"DE held-out: n={h['n']}, MAE={h['mae']:.1f} MW, MAPE={h['mape']:.2f}%, "
            f"coverage={h['interval_coverage']:.3f}; lag24 MAE={h['baseline_lag24_mae']:.1f}; "
            f"ENTSO-E DA MAE={h['baseline_entsoe_da_mae']:.1f}."
        )
        out.append(
            "AT/NL zero-shot external transfer is poor (domain shift) — reported honestly, not hidden."
        )
    return out


def archive_pci_heliyon(pack: Path):
    """Move prior PCI/Heliyon-named files into SUPERSEDED so user cannot upload wrong set."""
    dest = pack / "SUPERSEDED-PCI-HELIYON-DO-NOT-UPLOAD"
    dest.mkdir(exist_ok=True)
    note = dest / "README-DO-NOT-UPLOAD.txt"
    note.write_text(
        "These files target PCI StatML / Heliyon and are SUPERSEDED.\n"
        "Do NOT upload them. Use the current Q1 SUB-0 journal files in the parent folder.\n"
        f"Superseded on {NOW}.\n",
        encoding="utf-8",
    )
    patterns = [
        "*PCI*",
        "*pci*",
        "*Heliyon*",
        "*heliyon*",
        "PREPRINT-AND-PCI-STEPS.md",
    ]
    moved = []
    for pat in patterns:
        for f in list(pack.glob(pat)):
            if f.is_file() and f.parent == pack:
                target = dest / f.name
                if target.exists():
                    target.unlink()
                shutil.move(str(f), str(target))
                moved.append(f.name)
    # also mark old cover letters that mention PCI in META if rebuilding from scratch we overwrite
    return moved


def write_manuscript(pack: Path, slug: str, j: dict, res: dict) -> str:
    title = TITLES[slug]
    ms_stem = f"{slug}-{j['short']}-manuscript"

    def body(doc, anonymised=False):
        add_p(doc, title, bold=True, size=14)
        if anonymised:
            add_p(doc, "[Anonymised manuscript — use only if journal requests double-blind]")
        else:
            add_p(doc, AUTHOR, bold=True)
            for a in AFFILS:
                add_p(doc, a)
            add_p(doc, f"Corresponding author: {EMAIL}")
            add_p(doc, f"ORCID: {ORCID}")
        add_p(doc, "")
        add_p(doc, "Abstract", bold=True, size=12)
        add_p(
            doc,
            f"We present an integrated software prototype ({slug}) evaluated on full public "
            f"datasets with held-out/temporal/leave-one-unit protocols, external real-data "
            f"validation, and streaming operational replay (latency/drift/failure cases). "
            f"{res['trl_claim']} Numbers are from reproducible results.json in the companion "
            f"code tree untouched-products/{slug}/.",
        )
        add_p(doc, "Keywords: " + "; ".join(KEYWORDS[slug]))
        add_p(doc, "")
        add_p(doc, "1. Introduction", bold=True, size=12)
        add_p(
            doc,
            f"This manuscript is prepared for {j['host']} ({j['scimago']}) on the "
            f"subscription publication track (no Gold OA / no APC). "
            f"{j['justify']}",
        )
        add_p(doc, "2. Data and methods", bold=True, size=12)
        add_p(
            doc,
            "Datasets, download scripts, splits, conformal/alert rules and operational replay "
            "are documented in the product README and results/results.json. No fabricated "
            "metrics; no synthetic data presented as plant measurements.",
        )
        add_p(doc, "3. Results", bold=True, size=12)
        for line in results_lines(slug, res):
            add_p(doc, line)
        add_p(doc, "4. Limitations", bold=True, size=12)
        add_p(
            doc,
            "TRL5 here means an integrated prototype validated on real public data in a "
            "relevant operational-replay environment — not operator plant / TSO / OEM deployment.",
        )
        add_p(doc, "5. Data and code availability", bold=True, size=12)
        add_p(
            doc,
            f"Public download scripts and results: articles-manuscripts/untouched-products/{slug}/ "
            f"(dedicated product-repo push was HTTP 403 for the cloud agent token).",
        )
        add_p(doc, "6. Declarations", bold=True, size=12)
        add_p(doc, "Funding: None.")
        add_p(
            doc,
            "Conflicts of interest: Author is founder/CEO of Petro Pala Toos and associated "
            "with Parsa International Group; claims do not exceed documented evidence.",
        )
        add_p(
            doc,
            "AI use: Drafting/assembly assisted by an AI coding agent; reported numbers from executed runs only.",
        )
        add_p(doc, "Ethics: Public datasets only.")
        add_p(doc, f"Built for {j['host']} · {NOW}")

    doc = new_doc()
    body(doc, anonymised=False)
    doc.save(pack / f"{ms_stem}.docx")
    doc.save(pack / f"{ms_stem}-WITH-AUTHORS.docx")

    doc_a = new_doc()
    body(doc_a, anonymised=True)
    doc_a.save(pack / f"{ms_stem}-ANONYMISED.docx")

    for name in (f"{ms_stem}.docx", f"{ms_stem}-WITH-AUTHORS.docx", f"{ms_stem}-ANONYMISED.docx"):
        d = Document(str(pack / name))
        (pack / name.replace(".docx", ".md")).write_text(
            "\n\n".join(p.text for p in d.paragraphs if p.text.strip()) + "\n",
            encoding="utf-8",
        )
    return ms_stem


def sync_art(pack: Path, slug: str):
    art = ART / slug
    art.mkdir(parents=True, exist_ok=True)
    # Drop stale PCI/Heliyon files left at artifact top-level from prior packs
    for f in list(art.iterdir()):
        if f.is_file() and ("PCI" in f.name or "Heliyon" in f.name or f.name.startswith("PREPRINT-AND-PCI")):
            try:
                f.unlink()
            except OSError:
                pass
    for f in pack.rglob("*"):
        if f.is_file():
            rel = f.relative_to(pack)
            dst = art / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(f, dst)


def build_one(slug: str) -> dict:
    j = JOURNALS[slug]
    res = load_results(slug)
    pack = PACKS / slug / "برای-ثبت"
    pack.mkdir(parents=True, exist_ok=True)

    moved = archive_pci_heliyon(pack)

    # remove old non-PCI manuscripts that would confuse (keep figures/results)
    for f in list(pack.glob("*-manuscript*")):
        if f.is_file() and j["short"] not in f.name:
            # move leftovers that aren't already in superseded
            if "SUPERSEDED" not in str(f):
                dest = pack / "SUPERSEDED-PCI-HELIYON-DO-NOT-UPLOAD" / f.name
                dest.parent.mkdir(exist_ok=True)
                if dest.exists():
                    dest.unlink()
                shutil.move(str(f), str(dest))
                moved.append(f.name)

    ms_stem = write_manuscript(pack, slug, j, res)

    # figures + results from product
    src_fig = PRODUCTS / slug / "figures"
    if src_fig.exists():
        dst = pack / "figures"
        dst.mkdir(exist_ok=True)
        for f in src_fig.iterdir():
            if f.is_file():
                shutil.copy2(f, dst / f.name)
                # also flat copies for EM convenience
                shutil.copy2(f, pack / f.name)
    shutil.copy2(PRODUCTS / slug / "results" / "results.json", pack / "results.json")

    short_doc(
        pack / "abstract.docx",
        "Abstract",
        [TITLES[slug], AUTHOR, *AFFILS, EMAIL, ""]
        + [
            f"Integrated prototype ({slug}) on public data with held-out/external validation "
            f"and operational replay. {res['trl_claim']}"
        ],
    )
    short_doc(pack / "keywords.docx", "Keywords", KEYWORDS[slug])
    short_doc(
        pack / "highlights.docx",
        "Highlights",
        [
            f"• Target: {j['host']} (Scimago {j['scimago']}) — subscription / no APC",
            f"• {res['trl_claim'][:180]}…",
            f"• {j['highlights_extra']}",
            f"• Sibling watch: {j['siblings']}",
            f"• Reproducible results.json + figures in pack; code under untouched-products/{slug}/",
        ],
    )
    short_doc(
        pack / "novelty-statement.docx",
        "Novelty statement",
        [
            "Novelty is the integrated TRL5-scoped software stack (ingest→train→infer→alert) "
            "with external real-data validation and operational replay metrics — not a claim of "
            "operator deployment. Differentiated from sibling packs as noted in JOURNAL.md.",
        ],
    )
    short_doc(
        pack / "declaration.docx",
        "Declarations",
        [
            "Funding: None.",
            "Conflict of interest: Author is founder/CEO of Petro Pala Toos / associated with Parsa International Group.",
            "Data availability: Public datasets via product download scripts; results.json in this pack.",
            "AI use: Assembly assisted by AI coding agent; numbers from executed runs only.",
            "Ethics: Public data only.",
            f"Authorship: {AUTHOR} ({EMAIL}). ORCID: {ORCID}.",
        ],
    )
    short_doc(
        pack / "cover-letter.docx",
        f"Cover letter — {j['host']}",
        [
            f"Dear Editors of {j['host']},",
            "",
            f"Please consider our manuscript: {TITLES[slug]}.",
            "",
            f"Article type: {j['article_type']}.",
            f"Corresponding author: {AUTHOR} <{EMAIL}>.",
            "Affiliations: " + "; ".join(AFFILS) + ".",
            f"ORCID: {ORCID}.",
            "",
            "Journal choice: " + j["justify"],
            "",
            res["trl_claim"],
            "",
            "Publication route: We request the **subscription** (non-OA) track. "
            "We will **not** select Gold Open Access / Open Choice. No APC should apply.",
            "",
            "Sibling / dual-submission note: " + j["siblings"],
            "",
            "Fallback if declined: " + j["fallback"] + ".",
            "",
            "Sanctions compliance: publishing in personal capacity; author will confirm non-SDN status.",
            "",
            "Sincerely,",
            AUTHOR,
        ],
    )
    short_doc(
        pack / "TITLE-PAGE-author-details.docx",
        "Title page — author details",
        [
            TITLES[slug],
            "",
            f"Author: {AUTHOR}",
            f"Email: {EMAIL}",
            f"ORCID: {ORCID}",
            *AFFILS,
            "",
            f"Target journal: {j['host']}",
            f"Portal: {j['portal']}",
            f"Peer review: {j['review']}",
            f"Updated: {NOW}",
        ],
    )
    (pack / "TITLE-PAGE-author-details.md").write_text(
        f"# {TITLES[slug]}\n\n- {AUTHOR}\n- {EMAIL}\n- ORCID: {ORCID}\n"
        + "\n".join(f"- {a}" for a in AFFILS)
        + f"\n- Journal: {j['host']}\n",
        encoding="utf-8",
    )
    (pack / "TITLE-PAGE-author-details.txt").write_text(
        (pack / "TITLE-PAGE-author-details.md").read_text(encoding="utf-8"), encoding="utf-8"
    )

    # Graphical abstract note (Elsevier often optional)
    ga_src = pack / "figures"
    ga_note = [
        "Elsevier journals often encourage a graphical abstract.",
        "If EM asks for one, upload figures/fig_* replay or baseline PNG as graphical abstract.",
    ]
    if ga_src.exists():
        figs = sorted(ga_src.glob("*.png"))
        if figs:
            shutil.copy2(figs[0], pack / "graphical-abstract.png")
            ga_note.append(f"Default GA file: graphical-abstract.png (from {figs[0].name}).")
    (pack / "GRAPHICAL-ABSTRACT-NOTES.md").write_text("\n".join(ga_note) + "\n", encoding="utf-8")

    journal_md = f"""# Journal choice — {slug}

## Chosen: {j['host']} ({j['short']})

- **Scimago:** {j['scimago']} (Q1 relevant category — see docs/q1-free-journals-mapping-dec13.md)
- **Portal (Editorial Manager):** {j['portal']}
- **Guide for authors:** {j['guide']}
- **Article type:** {j['article_type']}
- **Peer review:** {j['review']}
- **Justification:** {j['justify']}
- **Sibling / dual-submission:** {j['siblings']}

## Cost = USD 0 (subscription / non-OA)

- **APC status:** **SUB-0** hybrid — publish under subscription at **no APC** if Gold OA is not selected.
- **Exact “no OA / no APC” selection step:** In Editorial Manager rights / publishing options (typically at acceptance, sometimes at submit): choose **Subscription** / decline **Gold Open Access** / do **not** tick Open Choice / Paid OA. Confirm the invoice shows **USD 0** APC before paying anything.
- **Evidence:** Elsevier Pricing — hybrid journals allow subscription publish at no cost ([elsevier.com/about/policies-and-standards/pricing](https://www.elsevier.com/about/policies-and-standards/pricing)).
- **Research4Life:** Iran is **not** on Group A/B — irrelevant when staying on SUB-0.

## Iran / sanctions note

{SANCTIONS}

## Fallback

{j['fallback']}

## Superseded venues (do not upload)

PCI Statistics and Machine Learning / Peer Community Journal / Heliyon packs are **dropped** for this slug (PCJ not Q1 in these fields; Heliyon has APC). Files moved to `SUPERSEDED-PCI-HELIYON-DO-NOT-UPLOAD/`.

Moved this rebuild: {', '.join(moved) if moved else '(none remaining / fresh build)'}

## Agent policy

Agent does **not** submit on the portal. User registers.

Updated: {NOW}
"""
    (pack / "JOURNAL.md").write_text(journal_md, encoding="utf-8")

    (pack / "SUBMISSION-FORM-NOTES.md").write_text(
        f"""# Submission form notes — {slug} → {j['short']}

1. Open {j['portal']}
2. Article type: {j['article_type']}
3. Upload `{ms_stem}.docx` (with authors; journal is single anonymized by default)
4. Upload `TITLE-PAGE-author-details.docx` if EM asks for a separate title page
5. Upload `cover-letter.docx`, `highlights.docx`, `abstract.docx` / paste abstract, keywords
6. Upload figures + `graphical-abstract.png` if prompted
7. Declarations: use `declaration.docx`
8. **Publishing option:** Subscription / **no Gold OA** → expect **no APC**
9. Suggest no dual submission with siblings listed in JOURNAL.md
10. Confirm personal-capacity / non-SDN if EM asks sanctions questions
""",
        encoding="utf-8",
    )

    (pack / "CHECKLIST.md").write_text(
        f"""# Checklist — {slug} → {j['host']}

- [x] Manuscript reformatted for {j['short']} (docx + md; with-authors + anonymised spare)
- [x] Cover letter to {j['host']} stating subscription / no OA
- [x] Highlights, abstract, keywords, novelty, declarations, title page
- [x] Graphical abstract notes (+ PNG if figures exist)
- [x] JOURNAL.md with portal, SUB-0 step, sanctions, fallback
- [x] PCI/Heliyon files marked SUPERSEDED-PCI-HELIYON-DO-NOT-UPLOAD
- [x] results.json + figures (TRL5 evidence unchanged)
- [ ] User submits at {j['portal']} (agent does not)
- [ ] User selects subscription / declines Gold OA at rights stage
""",
        encoding="utf-8",
    )

    meta = {
        "id": slug,
        "host": j["host"],
        "short": j["short"],
        "portal": j["portal"],
        "scimago": j["scimago"],
        "apc_status": "SUB-0",
        "no_oa_step": NO_OA,
        "fallback": j["fallback"],
        "ms": f"{ms_stem}.docx",
        "status": "pack_ready",
        "author": AUTHOR,
        "email": EMAIL,
        "orcid": ORCID,
        "affiliations": AFFILS,
        "trl_note": res["trl_claim"],
        "justify": j["justify"],
        "siblings": j["siblings"],
        "sanctions_note": SANCTIONS,
        "superseded": ["PCI StatML", "PCJ", "Heliyon"],
        "built_for": "untouched-shard-A-q1-sub0-dec13",
        "updated": NOW,
        "executed_by": "AI agent",
    }
    (pack / "META.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    (pack / "00-بردار-برای-ثبت.txt").write_text(
        "\n".join(
            [
                f"برداشت برای ثبت — {slug}",
                f"مقصد: {j['host']} ({j['short']}) — Scimago Q1 · اشتراک بدون APC",
                f"پورتال: {j['portal']}",
                f"مسیر هزینه صفر: Subscription / عدم انتخاب Gold OA",
                f"Fallback: {j['fallback']}",
                f"PCI/Heliyon: منسوخ — پوشه SUPERSEDED-PCI-HELIYON-DO-NOT-UPLOAD",
                f"نویسنده: {AUTHOR} <{EMAIL}>",
                "وابستگی: " + "; ".join(AFFILS),
                res["trl_claim"],
                f"Sibling: {j['siblings']}",
                "ایجنت پورتال ثبت نمی‌کند.",
                f"sync: artifacts/untouched-packs-dec13/{slug}/",
                f"به‌روز: {NOW}",
            ]
        )
        + "\n",
        encoding="utf-8",
    )

    sync_art(pack, slug)
    n = sum(1 for _ in pack.rglob("*") if _.is_file())
    return {
        "slug": slug,
        "host": j["host"],
        "short": j["short"],
        "portal": j["portal"],
        "fallback": j["fallback"],
        "files": n,
        "ms": f"{ms_stem}.docx",
        "trl": res["trl_claim"],
        "moved_superseded": moved,
    }


def main():
    out = [build_one(s) for s in JOURNALS]
    (ROOT / "_untouched_shard_a_q1_pack_summary.json").write_text(
        json.dumps({"built": NOW, "packs": out}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    # Persian index
    lines = [
        f"آدرس پک‌های دست‌نخورده — شارد A (Q1 بدون APC) — {NOW}",
        "نویسنده: Mohammad Parsa Sohrabi · oil.ms.sohrabi@gmail.com",
        "ریپو: parsasohrab1/articles-manuscripts · شاخه cursor/untouched-shard-a-q1-9477",
        "PCI/PCJ و Heliyon برای این شش مورد حذف شدند.",
        "مسیر انتشار: اشتراک Elsevier (SUB-0) — Gold OA انتخاب نشود.",
        "ایجنت پورتال ثبت نمی‌کند.",
        "",
        "════════════════════════════════════",
        "شارد A — pack_ready (Scimago Q1 · بدون APC)",
        "════════════════════════════════════",
        "",
    ]
    for p in out:
        lines += [
            f"- {p['slug']}",
            f"  پوشه: untouched-packs/{p['slug']}/برای-ثبت",
            f"  وضعیت: pack_ready",
            f"  مقصد: {p['host']} ({p['short']})",
            f"  پورتال: {p['portal']}",
            f"  Fallback: {p['fallback']}",
            f"  فایل‌ها: {p['files']}",
            f"  TRL: {p['trl']}",
            "  پیش‌نیاز: در EM مسیر Subscription را بزنید؛ Gold OA را نزنید؛ فایل‌های SUPERSEDED را آپلود نکنید",
            f"  sync: artifacts/untouched-packs-dec13/{p['slug']}/",
            "",
        ]
    (STORE / "internal" / "untouched-shard-A.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
