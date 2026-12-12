# -*- coding: utf-8 -*-
"""Build remaining-packs shard A registration packs (Dec 12).

Universe: internal/remaining-universe-dec12.md (shard A = idx % 3 == 0)
Slugs: adwr-jhe, avguard, eign-methanol, inescape, lnp-stereo, spe-routing

Honest TRL only. No fabricated results. No portal Submit/Withdraw.
Executed by AI agent.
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
BUILT_FOR = "remaining-packs-dec12-shard-A"

SHARDS = [
    {
        "slug": "adwr-jhe",
        "title": (
            "Where Do Conformal Streamflow Forecast Intervals Fail? "
            "Gauge-Level and Flow-State Coverage on 120 USGS Gauges"
        ),
        "host": "Journal of Hydrologic Engineering (ASCE)",
        "portal": "https://ascelibrary.org/journal/jhyeff",
        "affiliation": "Petro Pala Toos, Tehran, Iran",
        "trl_note": (
            "TRL4 — public USGS daily discharge (120 gauges); numbers from prior ADWR-D-26-02170 "
            "empirical run retained; rewritten for hydrologic engineering practice after ADWR "
            "out-of-scope reject. Sibling HydroGate gating paper is active at Journal of Hydrology "
            "(HYDROL90703) — different framing; do not dual-submit the same study."
        ),
        "status": "pack_ready",
        "pre_steps": (
            "Do not resubmit ADWR. Do not dual-submit with HydroGate HYDROL90703. "
            "Register at JHE as applied hydrologic-engineering paper."
        ),
        "gaps": "Optional: add precipitation/snow forcing and LSTM baseline in a follow-up.",
        "justify": (
            "ADWR declined the work as applied rather than fundamental. JHE is the practice-facing "
            "ASCE hydrology journal for gauge-level coverage diagnostics operators can use."
        ),
    },
    {
        "slug": "avguard",
        "title": (
            "What Share of Field Values Stated by a Language Model Match the NTSB Record? "
            "A Sample of Public Occurrence Narratives"
        ),
        "host": "Safety Science",
        "portal": "https://www.editorialmanager.com/safsci/",
        "affiliation": "Parsa International Group, Istanbul, Türkiye · Petro Pala Toos",
        "trl_note": (
            "TRL4 — public NTSB pre-2008 narratives (sample of 200) plus full-database verifier "
            "outputs in results.json from articles-avguard-grounding; no operational ATC claims."
        ),
        "status": "pack_ready",
        "pre_steps": "No active journal submission found in Gmail for this framing.",
        "gaps": "Confirm repository visibility before submission; larger LLM comparison optional.",
        "justify": (
            "Safety Science publishes empirical aviation-safety methods. The work audits LLM-stated "
            "facts against NTSB structured fields — a safety assurance question, not a new aircraft model."
        ),
    },
    {
        "slug": "eign-methanol",
        "title": (
            "Predictive Monitoring of Reformer Tube Creep and Methanol Catalyst Degradation: "
            "Generic Methods for Natural Gas to Methanol Plants"
        ),
        "host": "Chemical Engineering Research and Design",
        "portal": "https://www.editorialmanager.com/cherd/",
        "affiliation": "Petro Pala Toos, Tehran, Iran",
        "trl_note": (
            "TRL3 — design/methods paper on simulated single-train data only; all MAPE/warning "
            "numbers are design targets from requirements, not plant-measured results. "
            "No client-confidential Apadana data disclosed."
        ),
        "status": "pack_ready",
        "pre_steps": (
            "VERIFY EIGN-2027 conference manuscript/abstract status before journal full-paper "
            "submit; if conference paper is under review, wait for dual-publication clearance."
        ),
        "gaps": (
            "Needs ≥2 years plant history with UT tube inspections and catalyst activity trends "
            "before TRL4/5 claims."
        ),
        "justify": (
            "ChERD fits process monitoring design studies. Framed as methods/design with explicit "
            "TRL3 honesty rather than a field-validated performance paper."
        ),
    },
    {
        "slug": "inescape",
        "title": (
            "INEsCape: An Open-Source AI Platform for Esophageal Cancer Risk Prediction and "
            "Clinical Decision Support, with a Pre-Registered Retrospective Validation of its "
            "Prognostic Module"
        ),
        "host": "Artificial Intelligence in Medicine",
        "portal": "https://www.editorialmanager.com/aiim/",
        "affiliation": "Parsa International Group, Istanbul, Türkiye · Petro Pala Toos",
        "trl_note": (
            "TRL5 (software-adapted, retrospective) for the prognostic Cox module — leave-one-"
            "cohort-out on TCGA-ESCA / GSE53624 / ICGC-ESCC (n=391), all 8 pre-registered "
            "criteria passed (pooled C-index 0.616 [0.572–0.659]). Other platform modules remain "
            "lower TRL / synthetic."
        ),
        "status": "pack_ready",
        "pre_steps": (
            "AIMed Global Forum 2027 abstract is under_review (Gmail successful submission "
            "2026-10-13). Confirm AIMed dual-publication policy before journal full-paper submit; "
            "journal pack expands the validated prognostic study."
        ),
        "gaps": (
            "Model not clearly better than AJCC stage alone (post-hoc ΔC +0.017, CI crosses 0). "
            "Prospective clinical validation not done."
        ),
        "justify": (
            "AIIM fits clinical AI platforms with real multi-cohort validation. Distinct from "
            "blocked NPP/HMI nuclear work and from user-registered medical packs."
        ),
    },
    {
        "slug": "lnp-stereo",
        "title": (
            "Stereochemistry-Aware Representations for Predicting Lipid-Nanoparticle Transfection: "
            "A Preliminary Study on Cis/Trans Lipids"
        ),
        "host": "Journal of Chemical Information and Modeling",
        "portal": "https://pubs.acs.org/journal/jcisd8",
        "affiliation": "Parsa International Group, Istanbul, Türkiye",
        "trl_note": (
            "TRL3–4 preliminary — single-seed stereo-aware Morgan RF transfer from AGILE-style "
            "public lipids to a cis/trans library (author-reported RMSE 2.24→1.83; Spearman "
            "0.50→0.58). Multi-seed CIs, GNN/ChemBERTa, and matched isomer pairs not yet measured "
            "in this environment. Distinct from blocked IPIND / JMADE transfection platform paper."
        ),
        "status": "pack_ready",
        "pre_steps": (
            "AiMH 2027 abstract deadline 2027-02-28 (ثبت خلاصه). Journal full paper only after "
            "confirming no conflicting full-paper submission and attorney review of stereo "
            "featurisation vs patent claims."
        ),
        "gaps": "Repeat ≥10 seeds with CIs; matched cis/trans pairs; GNN baselines.",
        "justify": (
            "JCIM is the natural home for fingerprint/representation ablations on public chemistry "
            "data. Avoids IJP (IPIND target) and Materials & Design (IPIND reject)."
        ),
    },
    {
        "slug": "spe-routing",
        "title": (
            "Adaptive Multi-Criteria Data Routing for Heterogeneous Oil & Gas Field Telecom: "
            "A Design Study"
        ),
        "host": "Journal of Petroleum Exploration and Production Technology",
        "portal": "https://link.springer.com/journal/13202",
        "affiliation": "Petro Pala Toos, Tehran, Iran",
        "trl_note": (
            "TRL3 — architecture/design paper. SPE OE 2027 abstract text contained simulated "
            "uptime/cost figures; those are NOT treated as measured evidence here (articles-"
            "adaptive-data-routing-og-telecom has README only). All performance numbers marked "
            "as design targets."
        ),
        "status": "pack_ready",
        "pre_steps": (
            "VERIFY SPE Offshore Europe 2027 abstract status (registry: ثبت خلاصه). Prefer journal "
            "full paper after conference decision or with SPE dual-publication clearance. Do not "
            "claim field-measured 99.97% uptime / 40% cost cut without runnable evidence."
        ),
        "gaps": "Runnable simulator + public/synthetic link traces with CIs required for TRL4.",
        "justify": (
            "JPEPT accepts petroleum digitalisation design studies. Keeps SPE Journal path open "
            "after OE 2027; avoids JPSE (user-registered iLift)."
        ),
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


def write_md(path: Path, title: str, body: str):
    path.write_text(f"# {title}\n\n{body.strip()}\n", encoding="utf-8")


def paras_to_md(doc_path: Path) -> str:
    try:
        doc = Document(str(doc_path))
        return "\n\n".join(p.text.strip() for p in doc.paragraphs if p.text.strip())
    except Exception:
        return ""


def first_abstract_paras(ms_path: Path, limit: int = 8) -> list[str]:
    try:
        doc = Document(str(ms_path))
        paras = [p.text.strip() for p in doc.paragraphs if p.text.strip()]
    except Exception:
        return ["See manuscript abstract."]
    out: list[str] = []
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


def copy_figures(src_dir: Path, pack: Path):
    fig = src_dir / "figures"
    if not fig.exists():
        return
    dst = pack / "figures"
    dst.mkdir(exist_ok=True)
    for f in fig.iterdir():
        if f.is_file():
            shutil.copy2(f, dst / f.name)


def finish_pack(cfg: dict, pack: Path, ms_name: str, extra_meta: dict | None = None) -> dict:
    ms_path = pack / ms_name
    abs_lines = first_abstract_paras(ms_path)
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
            "Journal choice (2 lines):",
            cfg["justify"],
            "",
            cfg["trl_note"],
            "",
            f"Pre-steps for the user: {cfg['pre_steps']}",
            "",
            "We confirm the work uses only existing public/product evidence already in the pack; "
            "no fabricated results. AI-use declaration: drafting/assembly assisted by AI agent; "
            "all reported numbers are from cited product runs or explicitly labelled design targets.",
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
            "Conflicts of interest: The author is founder/CEO of Petro Pala Toos / Parsa International "
            "Group; no competing product claim is made that exceeds the evidence.",
            "Data availability: As stated in the manuscript / pack META.",
            "AI use: Manuscript assembly assisted by an AI coding agent; scientific claims limited to "
            "documented evidence.",
            f"Authorship: Conceptualization, methodology, writing — {AUTHOR} ({EMAIL}).",
        ],
    )
    short_doc(
        pack / "highlights.docx",
        "Highlights",
        [
            f"• Target journal: {cfg['host']}",
            f"• {cfg['trl_note']}",
            f"• Registration pack built by AI agent on {NOW}.",
            "• Honest framing only — no fabricated metrics.",
            f"• Remaining gaps: {cfg['gaps']}",
        ],
    )
    md_body = paras_to_md(ms_path)
    write_md(pack / (ms_name.replace(".docx", ".md")), cfg["title"], md_body or cfg["trl_note"])

    meta = {
        "id": cfg["slug"],
        "host": cfg["host"],
        "portal": cfg["portal"],
        "ms": ms_name,
        "status": cfg["status"],
        "affiliation": cfg["affiliation"],
        "author": AUTHOR,
        "email": EMAIL,
        "trl_note": cfg["trl_note"],
        "justify": cfg["justify"],
        "pre_steps": cfg["pre_steps"],
        "gaps": cfg["gaps"],
        "built_for": BUILT_FOR,
        "shard": "A",
        "updated": NOW,
        "executed_by": "AI agent",
    }
    if extra_meta:
        meta.update(extra_meta)
    (pack / "META.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    (pack / "00-بردار-برای-ثبت.txt").write_text(
        "\n".join(
            [
                f"برداشت برای ثبت — {cfg['slug']} → {cfg['host']}",
                f"فایل اصلی: {ms_name}",
                f"پورتال: {cfg['portal']}",
                f"نویسنده: {AUTHOR} · {EMAIL}",
                f"وابستگی: {cfg['affiliation']}",
                cfg["trl_note"],
                f"پیش‌نیاز کاربر: {cfg['pre_steps']}",
                f"شکاف باقی: {cfg['gaps']}",
                "ایجنت پورتال ثبت نمی‌کند.",
                f"به‌روز: {NOW}",
            ]
        )
        + "\n",
        encoding="utf-8",
    )
    n = sum(1 for _ in pack.rglob("*") if _.is_file())
    return {
        "slug": cfg["slug"],
        "title": cfg["title"],
        "host": cfg["host"],
        "portal": cfg["portal"],
        "pack": f"{cfg['slug']}-upload/برای-ثبت",
        "files": n,
        "trl_note": cfg["trl_note"],
        "pre_steps": cfg["pre_steps"],
        "gaps": cfg["gaps"],
        "justify": cfg["justify"],
        "status": cfg["status"],
    }


def clean_pack(slug: str) -> Path:
    pack = ROOT / f"{slug}-upload" / "برای-ثبت"
    if pack.exists():
        shutil.rmtree(pack)
    pack.mkdir(parents=True)
    return pack


def build_adwr_jhe(cfg: dict) -> dict:
    pack = clean_pack(cfg["slug"])
    src_root = ROOT / "فایل مقالات اصلاح شده"
    # Prefer fuller PDF-backed rewrite assembled into docx
    ms_name = "ADWR-JHE-streamflow-coverage-manuscript.docx"
    pdf_txt = Path("/tmp/adwr_full.txt")
    body = pdf_txt.read_text(encoding="utf-8", errors="replace") if pdf_txt.exists() else ""
    # Strip EM draft header noise
    body = re.sub(r"Powered by Editorial Manager.*", "", body)
    body = re.sub(r"Manuscript\s+Click here to view linked References", "", body)
    body = re.sub(r"(?m)^\s*\d+\s*$", "", body)
    body = re.sub(r"\n{3,}", "\n\n", body).strip()

    doc = new_doc()
    add_p(doc, cfg["title"], bold=True, size=14)
    add_p(doc, f"{AUTHOR} · {cfg['affiliation']} · {EMAIL}")
    add_p(
        doc,
        "Note for editors: Advances in Water Resources (ADWR-D-26-02170) declined this applied "
        "empirical study as outside a fundamental remit. This pack retargets the same measured "
        "USGS evidence to Journal of Hydrologic Engineering. Sibling HydroGate (hydrograph-state "
        "gating) is a different study already at Journal of Hydrology (HYDROL90703).",
    )
    # Keep measured abstract/results from ADWR PDF (honest reuse)
    if "Abstract" in body:
        # Write cleaned paragraphs from PDF text
        for block in body.split("\n"):
            t = block.strip()
            if not t:
                continue
            if t.startswith("--Manuscript") or t.startswith("Article Type") or t.startswith("First Author"):
                continue
            if t.startswith("Order of Authors") or t.startswith("Corresponding Author"):
                continue
            if t.startswith("Keywords:") and "Conformal prediction;" in t:
                continue
            add_p(doc, t)
    else:
        # Fallback: copy existing REALDATA docx
        src = src_root / "20-adwr-jhe-REALDATA-manuscript.docx"
        shutil.copy2(src, pack / ms_name)
        for aux in [
            "20-adwr-jhe-abstract.docx",
            "20-adwr-jhe-cover-letter.docx",
            "20-adwr-jhe-declaration.docx",
            "20-adwr-jhe-highlights.docx",
        ]:
            sp = src_root / aux
            if sp.exists():
                shutil.copy2(sp, pack / aux)
        write_md(pack / ms_name.replace(".docx", ".md"), cfg["title"], paras_to_md(pack / ms_name))
        return finish_pack(cfg, pack, ms_name, {"source": "20-adwr-jhe REALDATA + ADWR PDF"})

    add_p(doc, "Declarations")
    add_p(
        doc,
        f"Funding: None. Competing interests: None beyond affiliation. Author: {AUTHOR} ({EMAIL}). "
        "Data: public USGS NWIS daily discharge. Code: articles-hydrogate-streamflow / related "
        "streamflow tooling (see product map).",
    )
    doc.save(pack / ms_name)
    write_md(pack / ms_name.replace(".docx", ".md"), cfg["title"], paras_to_md(pack / ms_name))
    return finish_pack(cfg, pack, ms_name, {"source": "ADWR-D-26-02170.pdf text retargeted to JHE"})


def build_avguard(cfg: dict) -> dict:
    pack = clean_pack(cfg["slug"])
    src_dir = ROOT / "avguard-ntsb-claims"
    ms_name = "AvGuard-NTSB-claims-manuscript.docx"
    shutil.copy2(src_dir / "avguard-ntsb-claims-manuscript.docx", pack / ms_name)
    copy_figures(src_dir, pack)
    if (src_dir / "figure_specs.json").exists():
        shutil.copy2(src_dir / "figure_specs.json", pack / "figure_specs.json")
    # Product evidence
    results = Path("/tmp/shardA-repos/articles-avguard-grounding/outputs/results.json")
    if results.exists():
        shutil.copy2(results, pack / "results.json")
    write_md(pack / ms_name.replace(".docx", ".md"), cfg["title"], paras_to_md(pack / ms_name))
    return finish_pack(
        cfg,
        pack,
        ms_name,
        {
            "source_manuscript": "avguard-ntsb-claims/avguard-ntsb-claims-manuscript.docx",
            "product_repo": "https://github.com/parsasohrab1/articles-avguard-grounding",
        },
    )


def build_inescape(cfg: dict) -> dict:
    pack = clean_pack(cfg["slug"])
    src_dir = ROOT / "inescape-prognostic-validation"
    ms_name = "INEsCape-prognostic-validation-manuscript.docx"
    shutil.copy2(src_dir / "inescape-prognostic-validation-manuscript.docx", pack / ms_name)
    copy_figures(src_dir, pack)
    if (src_dir / "figure_specs.json").exists():
        shutil.copy2(src_dir / "figure_specs.json", pack / "figure_specs.json")
    val = Path(
        "/tmp/shardA-repos/Intelligent-software-for-diagnosing-and-treating-esophageal-cancer/"
        "docs/validation/real_data_validation_results_v2.json"
    )
    if val.exists():
        shutil.copy2(val, pack / "real_data_validation_results_v2.json")
    write_md(pack / ms_name.replace(".docx", ".md"), cfg["title"], paras_to_md(pack / ms_name))
    return finish_pack(
        cfg,
        pack,
        ms_name,
        {
            "source_manuscript": "inescape-prognostic-validation/inescape-prognostic-validation-manuscript.docx",
            "product_repo": "https://github.com/parsasohrab1/Intelligent-software-for-diagnosing-and-treating-esophageal-cancer",
            "aimed_status": "abstract_under_review_2026-10-13",
        },
    )


def build_eign(cfg: dict) -> dict:
    pack = clean_pack(cfg["slug"])
    ms_name = "EIGN-Methanol-creep-catalyst-manuscript.docx"
    src = Path(
        "/agent/repos/i-petro/outputs/article_word_files/"
        "eign_2027_gas__khalij-apadana-reformer-methanol-loop-digital-twin-system.docx"
    )
    if not src.exists():
        src = Path("/agent/repos/i-petro/outputs/manuscripts/artifacts/eign_2027_gas-manuscript.docx")
    shutil.copy2(src, pack / ms_name)
    # Honest TRL note file
    (pack / "TRL-HONEST.txt").write_text(
        "TRL3 design/methods only. No plant-measured MAPE. Client Apadana data excluded.\n",
        encoding="utf-8",
    )
    write_md(pack / ms_name.replace(".docx", ".md"), cfg["title"], paras_to_md(pack / ms_name))
    return finish_pack(
        cfg,
        pack,
        ms_name,
        {
            "source_manuscript": str(src),
            "product_repo": "https://github.com/parsasohrab1/-Khalij-Apadana-Reformer-Methanol-Loop-Digital-Twin-System-",
            "article_type": "methods_design",
        },
    )


def build_lnp(cfg: dict) -> dict:
    pack = clean_pack(cfg["slug"])
    ms_name = "LNP-Stereo-transfection-manuscript.docx"
    checklist = (ROOT / "paper-drafts" / "LNP-AiMH2027-abstract-and-checklist.md").read_text(
        encoding="utf-8"
    )
    doc = new_doc()
    add_p(doc, cfg["title"], bold=True, size=14)
    add_p(doc, f"{AUTHOR} · {cfg['affiliation']} · {EMAIL}")
    add_p(doc, "Abstract", bold=True)
    add_p(
        doc,
        "Ionizable lipids with cis or trans unsaturation can differ in potency, but common "
        "fingerprints may ignore double-bond geometry. Using public data (about 1,100 lipids for "
        "training; a 200-lipid cis/trans library for testing, with constitutional overlaps removed), "
        "a random-forest regressor with a stereo-aware Morgan fingerprint reduced transfer RMSE on "
        "pure isomers from 2.24 to 1.83 and raised Spearman correlation from 0.50 to 0.58 relative "
        "to a stereo-blind fingerprint in a single-seed author run, whereas explicit Z/E counts did "
        "not help. The training set contains no isomer-only pairs, so isomer discrimination itself "
        "remains untested. Multi-seed confidence intervals, GNN/ChemBERTa baselines, and matched "
        "cis/trans pairs are not measured in this pack environment and are listed as gaps. This "
        "study is distinct from the blocked IPIND nanocarrier-design platform paper.",
    )
    add_p(doc, "Keywords: lipid nanoparticles; stereochemistry; Morgan fingerprint; transfection; TRL3")
    add_p(doc, "1. Introduction", bold=True)
    add_p(
        doc,
        "Machine-learning models for ionisable-lipid transfection often use topology-only "
        "fingerprints. Double-bond geometry (cis/trans) can change potency, so a representation "
        "that is blind to geometry may transfer poorly to isomer libraries. We report a preliminary "
        "stereo-aware fingerprint study on public AGILE-style data.",
    )
    add_p(doc, "2. Methods (as documented)", bold=True)
    add_p(
        doc,
        "Training: public ionisable-lipid transfection set (~1,100 lipids). Test: 200-lipid "
        "cis/trans library with constitutional overlaps removed. Model: random forest on "
        "stereo-aware Morgan fingerprints vs stereo-blind Morgan and explicit Z/E counts. "
        "Product component: barekat-gen-therapy research/lnp_shift (TRL4 for a related conformal "
        "shift component; stereo numbers below are author-reported preliminary).",
    )
    add_p(doc, "3. Results (preliminary, single seed)", bold=True)
    add_p(
        doc,
        "Author-reported single-seed transfer: stereo-aware RF RMSE 1.83 vs stereo-blind 2.24; "
        "Spearman 0.58 vs 0.50. Explicit Z/E counts did not help. These figures are NOT "
        "re-run in this Cloud Agent environment (public LANTERN/AGILE files not available here).",
    )
    add_p(doc, "4. Limitations and gaps", bold=True)
    add_p(
        doc,
        "Single seed; no matched isomer-only pairs; no GNN/ChemBERTa; attorney review of stereo "
        "featurisation vs patent claims required before submission. AiMH 2027 abstract track is "
        "separate (deadline 2027-02-28).",
    )
    add_p(doc, "5. Conclusion", bold=True)
    add_p(
        doc,
        "Stereo-aware fingerprints may improve transfer to cis/trans LNP libraries in a preliminary "
        "single-seed study. The honest next step is multi-seed CIs and matched pairs before claiming "
        "a journal-grade methods result beyond proof-of-concept.",
    )
    add_p(doc, "Declarations", bold=True)
    add_p(doc, f"Author: {AUTHOR} ({EMAIL}). Funding: None. Competing interests: as in cover letter.")
    add_p(doc, "Appendix — source checklist excerpt", bold=True)
    for line in checklist.splitlines()[:40]:
        if line.strip():
            add_p(doc, line.strip())
    doc.save(pack / ms_name)
    shutil.copy2(ROOT / "paper-drafts" / "LNP-AiMH2027-abstract-and-checklist.md", pack / "source-checklist.md")
    write_md(pack / ms_name.replace(".docx", ".md"), cfg["title"], paras_to_md(pack / ms_name))
    return finish_pack(
        cfg,
        pack,
        ms_name,
        {
            "product_repo": "https://github.com/parsasohrab1/barekat-gen-therapy",
            "article_type": "preliminary_methods",
        },
    )


def build_spe(cfg: dict) -> dict:
    pack = clean_pack(cfg["slug"])
    ms_name = "SPE-Routing-og-telecom-design-manuscript.docx"
    abs_path = Path("/agent/repos/i-petro/outputs/dashboard_data/article_abstracts.json")
    spe_abs = ""
    if abs_path.exists():
        m = json.loads(abs_path.read_text(encoding="utf-8")).get("map", {})
        spe_abs = (m.get("p_spe") or {}).get("abstract") or ""

    doc = new_doc()
    add_p(doc, cfg["title"], bold=True, size=14)
    add_p(doc, f"{AUTHOR} · {cfg['affiliation']} · {EMAIL}")
    add_p(doc, "Abstract", bold=True)
    add_p(
        doc,
        "Oil and gas field telecom often spans heterogeneous links (industrial Ethernet, cellular/5G, "
        "satellite) with unequal latency, cost and reliability. This design paper specifies an adaptive "
        "multi-criteria routing architecture: continuous link monitoring, criticality classification of "
        "streams, Fuzzy-AHP utility scoring, and dual-mode failover (event-driven for critical streams, "
        "timeout-based for non-critical). No field-measured uptime or cost-reduction results are claimed "
        "in this pack. Figures previously stated in a conference abstract (e.g. 40% cost cut, 99.97% "
        "uptime) are treated as design targets / unverified abstract text because the companion repository "
        "articles-adaptive-data-routing-og-telecom currently contains only a README. TRL3.",
    )
    add_p(
        doc,
        "Keywords: oil and gas telecom; multi-criteria routing; Fuzzy AHP; failover; TRL3; design study",
    )
    add_p(doc, "1. Introduction", bold=True)
    add_p(
        doc,
        "Upstream sites need uninterrupted delivery of PLC/safety traffic while non-critical "
        "telemetry can tolerate cheaper, higher-latency paths. Equal treatment of all streams wastes "
        "cost or risks control traffic. We document a criticality-aware routing design for heterogeneous "
        "field networks.",
    )
    add_p(doc, "2. Related practice", bold=True)
    add_p(
        doc,
        "Industrial QoS and SDN-style path selection exist, but petroleum field constraints combine "
        "scarce bandwidth, satellite outage modes and safety-critical classes. This paper focuses on "
        "the decision layer, not a new radio PHY.",
    )
    add_p(doc, "3. System design", bold=True)
    add_p(
        doc,
        "(1) Network monitoring: bandwidth, latency, loss, cost, QoS per link. "
        "(2) Data classification: critical vs non-critical streams. "
        "(3) Fuzzy AHP multi-criteria utility for path scores. "
        "(4) Adaptive routing with event-driven failover for critical streams and timeout-based "
        "switching for non-critical streams. Design target for critical failover latency: <50 ms "
        "(requirement, not measured here).",
    )
    add_p(doc, "4. Evaluation status", bold=True)
    add_p(
        doc,
        "Honest status: no runnable simulator or public link-trace results are packaged in this "
        "repository snapshot. Conference abstract text that reported simulated offshore-platform "
        "uptime/cost improvements is retained only as historical abstract wording and is NOT "
        "promoted to Results. Required for TRL4: open scenario generator, baseline equal-QoS "
        "routing, and CIs over seeds.",
    )
    add_p(doc, "5. Conclusion", bold=True)
    add_p(
        doc,
        "We provide a journal-oriented design manuscript for adaptive multi-criteria field telecom "
        "routing with explicit TRL3 honesty. Suitable as a methods/design article pending simulation "
        "evidence; SPE OE 2027 abstract track remains a separate VERIFY item for the user.",
    )
    if spe_abs:
        add_p(doc, "Appendix — SPE-style abstract text on file (not elevated to Results)", bold=True)
        # Strip result claims emphasis by labelling
        add_p(doc, spe_abs[:2500])
    add_p(doc, "Declarations", bold=True)
    add_p(doc, f"Author: {AUTHOR} ({EMAIL}). Funding: None.")
    doc.save(pack / ms_name)
    readme = Path("/tmp/shardA-repos/articles-adaptive-data-routing-og-telecom/README.md")
    if readme.exists():
        shutil.copy2(readme, pack / "product-README.md")
    write_md(pack / ms_name.replace(".docx", ".md"), cfg["title"], paras_to_md(pack / ms_name))
    return finish_pack(
        cfg,
        pack,
        ms_name,
        {
            "product_repo": "https://github.com/parsasohrab1/articles-adaptive-data-routing-og-telecom",
            "article_type": "methods_design",
            "spe_oe_2027": "abstract_registered_verify",
        },
    )


BUILDERS = {
    "adwr-jhe": build_adwr_jhe,
    "avguard": build_avguard,
    "eign-methanol": build_eign,
    "inescape": build_inescape,
    "lnp-stereo": build_lnp,
    "spe-routing": build_spe,
}


def main():
    built = []
    by_slug = {c["slug"]: c for c in SHARDS}
    for slug, fn in BUILDERS.items():
        info = fn(by_slug[slug])
        built.append(info)
        print(f"built {slug}: {info['files']} files → {info['pack']}")
    out = ROOT / "_remaining_shard_a_built.json"
    out.write_text(
        json.dumps({"updated": NOW, "shard": "A", "built": built}, ensure_ascii=False, indent=2)
        + "\n",
        encoding="utf-8",
    )
    print(json.dumps(built, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
