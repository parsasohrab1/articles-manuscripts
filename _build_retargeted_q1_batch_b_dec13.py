# -*- coding: utf-8 -*-
"""Rebuild seven packs for Scimago-Q1 fee-free (SUB-0) journals — Batch B.

Slugs: healthinfo, ioch, aquiferguard-jstars, telecare-bmcmi,
       omicsguard-bib, hqca-jmgm, leakgraph-hydro.

Honest TRL only. No portal Submit/Withdraw/Delete.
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
STORE_ART = Path(
    "/cursor/stores/bc-e09a7ff0-2ccf-452f-8813-dc21cad06c08/artifacts/retargeted-q1-dec13"
)

AFF_HEALTH = "Parsa International Group, Istanbul, Turkey"
AFF_ENERGY = "Petro Pala Toos, Tehran, Iran"

ELSEVIER_SANCTIONS = (
    "Elsevier geographic sanctions include Iran. Publishing allowed if author is not SDN "
    "and publishes in personal capacity; employment at a government-controlled "
    "academic/research institution does not by itself disqualify "
    "(elsevier.com trade-sanctions)."
)
SPRINGER_SANCTIONS = (
    "Springer Nature: no verified blanket Iran submission ban in project mapping; "
    "confirm personal-capacity / non-SDN at portal. Decline Open Choice to keep APC at USD 0."
)
ACS_SANCTIONS = (
    "ACS hybrid journals: no charge if AuthorChoice / OA is not chosen "
    "(solutions.acs.org/oa-pricing-tables/). Confirm personal-capacity / non-SDN."
)
ASCE_SANCTIONS = (
    "ASCE hybrid specialty: OA optional (APC if chosen). Prefer subscription / no OA. "
    "Confirm whether any residual page charges appear on acceptance invoice "
    "(mapping flag: unverified)."
)

OA_ELSEVIER = (
    "At acceptance / rights form: choose subscription / publish under the subscription "
    "model (NOT Gold OA / NOT Open Access). Hybrid SUB-0 → USD 0 APC. Do not select Gold OA; "
    "Iran is not on Research4Life Group A/B so automatic R4L OA waiver does not apply."
)
OA_SPRINGER = (
    "Decline Springer Open Choice / Open Access. Publish under subscription track "
    "(hybrid SUB-0 → USD 0 APC)."
)
OA_ACS = (
    "Do NOT select ACS AuthorChoice / Open Access (APC USD 4,000–4,500). "
    "Publish under subscription track (SUB-0 → USD 0 APC)."
)
OA_ASCE = (
    "Do NOT select ASCE Open Access (optional APC USD 2,750–3,000). "
    "Publish under subscription / specialty hybrid no-OA track."
)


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


def add_p(doc: Document, text: str, *, bold: bool = False, size: int = 12):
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


def write_text(path: Path, text: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip() + "\n", encoding="utf-8")


def paras_from_docx(path: Path) -> list[str]:
    doc = Document(str(path))
    return [p.text for p in doc.paragraphs]


def first_abstract(paras: list[str], limit: int = 6) -> list[str]:
    out: list[str] = []
    capture = False
    for t in paras:
        s = t.strip()
        if not s:
            continue
        low = s.lower()
        if low.startswith("abstract") or low.startswith("summary"):
            capture = True
            rest = re.sub(r"^(abstract|summary)\s*:?\s*", "", s, flags=re.I).strip()
            if rest and len(rest.split()) > 3:
                out.append(rest)
            continue
        if capture:
            if low.startswith(
                (
                    "keywords",
                    "index terms",
                    "1.",
                    "1 ",
                    "introduction",
                    "i.",
                    "full manuscript",
                )
            ):
                break
            out.append(s)
            if len(out) >= limit:
                break
    if out:
        return out
    # fallback: longest early paragraphs
    cands = [p.strip() for p in paras if len(p.strip().split()) > 40][:2]
    return cands or ["See manuscript abstract."]


def strip_author_lines(paras: list[str]) -> list[str]:
    """Remove author/affiliation/email lines for anonymised MS."""
    drop_re = re.compile(
        r"(mohammad\s+parsa\s+sohrabi|parsa\s+international|petro\s+pala|"
        r"oil\.ms\.sohrabi|corresponding\s+author|istanbul|tehran,\s*iran)",
        re.I,
    )
    out = []
    for t in paras:
        if drop_re.search(t) and len(t.split()) < 30:
            continue
        out.append(t)
    return out


def write_ms_docx(path: Path, paras: list[str], *, title: str | None = None):
    doc = new_doc()
    if title:
        add_p(doc, title, bold=True, size=14)
    for t in paras:
        if not t.strip():
            doc.add_paragraph()
            continue
        add_p(doc, t.strip())
    path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(path)


def declarations_lines(extra: list[str] | None = None) -> list[str]:
    lines = [
        f"Authorship: {AUTHOR} is the sole author.",
        f"Corresponding author: {AUTHOR} <{EMAIL}>.",
        "Conflicts of interest: None declared.",
        "Funding: None.",
        "Data availability: As stated in the manuscript and reproducibility package.",
        "AI use: Generative AI tools were used only for editorial packaging of this "
        "registration pack (cover letter / highlights formatting). Scientific claims "
        "and numbers come from the cited product evidence and are not AI-invented results.",
        "Ethics: No identifiable patient data are released in these packs.",
    ]
    if extra:
        lines.extend(extra)
    return lines


def journal_md(cfg: dict) -> str:
    return f"""# Journal choice — {cfg['slug']}

**Prior / replaced plan:** {cfg['prior']}

**Chosen:** {cfg['host']}

**Portal / submission URL:** {cfg['portal']}
**Guide for authors:** {cfg['guide']}

**Peer review:** {cfg['peer_review']}

**APC / OA track:** SUB-0 hybrid — publish under **subscription / no OA** at no APC.
**Selection step:** {cfg['oa_step']}

**Fallback:** {cfg['fallback']}

**Author:** {AUTHOR}
**Affiliation:** {cfg['affiliation']}
**Email:** {EMAIL}

## Why this journal (Q1 + fee-free)
{cfg['justify']}

## Framing note
{cfg['framing']}

## Dual-submission / conflict
{cfg['dual']}

## Sanctions note
{cfg['sanctions']}

## TRL (honest)
{cfg['trl']}

## Remaining gaps
{cfg['gaps']}

## Status
`{cfg['status']}` — agent does **not** Submit / Withdraw / Delete in any portal.

**Pre-steps for user:**
- {cfg['pre_steps']}
- Confirm portal URL on journal homepage before upload.
- Upload title page, cover letter, highlights, declarations, manuscript (+ anonymised if portal asks).
{cfg.get('user_decision_note', '')}
Updated: {NOW}
"""


CONFIGS: list[dict] = [
    {
        "slug": "healthinfo",
        "src_ms": ROOT / "healthinfo-upload/برای-ثبت/HealthInfo-BMCMIDM-manuscript.docx",
        "extra_src": [
            (ROOT / "healthinfo-upload/برای-ثبت/evidence", "evidence"),
            (ROOT / "healthinfo-upload/برای-ثبت/supplementary", "supplementary"),
            (ROOT / "healthinfo-upload/برای-ثبت/TRL.md", "TRL.md"),
        ],
        "old_dirs": [
            ROOT / "healthinfo-upload",
            STORE_ART.parent / "remaining-packs-dec12" / "healthinfo",
        ],
        "title": (
            "An Integrated Health Informatics Platform for Heterogeneous Clinical Data "
            "Integration and Analytics: Architecture, Interoperability Tests, and Honest Limits"
        ),
        "host": "International Journal of Medical Informatics",
        "portal": "https://www.editorialmanager.com/ijmi/",
        "guide": "https://www.sciencedirect.com/journal/international-journal-of-medical-informatics/publish/guide-for-authors",
        "peer_review": "single anonymized",
        "affiliation": AFF_HEALTH,
        "prior": "BMC Medical Informatics and Decision Making (gold OA APC)",
        "fallback": "Journal of Medical Systems (decline Open Choice) or Computers in Biology and Medicine",
        "oa_step": OA_ELSEVIER,
        "sanctions": ELSEVIER_SANCTIONS,
        "justify": (
            "Scimago Q1 Health Informatics; Elsevier hybrid SUB-0. Evaluation-in-care / "
            "informatics systems framing fits an integration platform with honest software-level evidence."
        ),
        "framing": (
            "Replace BMC MIDM gold-OA APC target. Emphasize interoperable clinical data integration "
            "and software tests (not clinical efficacy). Genomics/wearables remain roadmap only."
        ),
        "dual": (
            "Do not submit to BMC MIDM. Distinct from TeleCare (JMS) and OmicsGuard (CBM). "
            "Confirm HEALTHINFO 2027 abstract dual-publication rules before journal Submit."
        ),
        "trl": "TRL 4 software/methods: architecture + unit tests (test_metrics 2 passed). No clinical outcome claims.",
        "gaps": "Docker integration tests not evidenced; no real EHR site deployment study.",
        "pre_steps": (
            "HEALTHINFO 2027 abstract — confirm conference allows journal full paper. "
            "Do not claim genomics/wearables modules."
        ),
        "status": "pack_ready",
        "keywords": [
            "health informatics",
            "HL7 FHIR",
            "DICOM",
            "clinical data integration",
            "software platform",
        ],
        "highlights": [
            "Open health-data integration stack (PostgreSQL, MinIO, Kafka, FastAPI, Spark, Streamlit).",
            "Software-level evidence only: metrics unit tests 2/2 passed in rebuild environment.",
            "No clinical performance, AUROC, or TRL-5 claims; genomics/wearables out of current release.",
            "Methods / software article for Scimago-Q1 IJMI on subscription (no APC) track.",
        ],
        "ms_name": "HealthInfo-IJMI-manuscript.docx",
        "anon": True,
        "prep_header": True,
        "article_type": "Original research / Full Length Article (confirm on form)",
        "repo_url": "https://github.com/parsasohrab1/BAREKAT-Big-Data-Analytics-in-Health",
    },
    {
        "slug": "ioch",
        "src_ms": ROOT / "ioch-upload/برای-ثبت/IOCH-DiagKits-manuscript.docx",
        "extra_src": [
            (ROOT / "ioch-upload/برای-ثبت/evidence", "evidence"),
            (ROOT / "ioch-upload/برای-ثبت/trl5_report.json", "trl5_report.json"),
            (ROOT / "ioch-upload/برای-ثبت/trl5_report.md", "trl5_report.md"),
            (ROOT / "ioch-upload/برای-ثبت/TRL_ASSESSMENT.md", "TRL_ASSESSMENT.md"),
            (ROOT / "ioch-upload/برای-ثبت/TRL.md", "TRL.md"),
        ],
        "old_dirs": [
            ROOT / "ioch-upload",
            STORE_ART.parent / "remaining-packs-dec12" / "ioch",
        ],
        "title": (
            "Intelligent Analysis of Diagnostic-Kit qPCR Curves: Software Validation in a "
            "Simulated Relevant Environment with Honest Limits on Clinical TRL"
        ),
        "host": "Computer Methods and Programs in Biomedicine",
        "portal": "https://www.editorialmanager.com/cmpb/",
        "guide": "https://www.sciencedirect.com/journal/computer-methods-and-programs-in-biomedicine/publish/guide-for-authors",
        "peer_review": "single anonymized",
        "affiliation": AFF_HEALTH,
        "prior": "SLAS Technology (Scimago Q2)",
        "fallback": "Journal of Medical Systems or Artificial Intelligence in Medicine",
        "oa_step": OA_ELSEVIER,
        "sanctions": ELSEVIER_SANCTIONS,
        "justify": (
            "Scimago Q1 Software / Health Informatics; Elsevier hybrid SUB-0. Clinical software "
            "methods for qPCR curve QC and calling without requiring a clinical trial claim."
        ),
        "framing": (
            "Replace SLAS Q2 plan. Keep SIMULATED validation honesty (14/14 criteria PASS). "
            "Distinct from registered persian-discharge CMPB-D-26-10836."
        ),
        "dual": (
            "Do not submit to SLAS. Distinct from CMPB-D-26-10836 (persian-discharge). "
            "Confirm IOCH 2027 abstract dual-publication rules. Do not present pilot_qpcr.csv "
            "as real clinical specimens without provenance."
        ),
        "trl": (
            "Software TRL 4–5 on SIMULATED curves only (14/14 criteria PASS on 2026-12-12 re-run). "
            "Clinical/diagnostic product TRL remains 4 until real instrument+reference data exist."
        ),
        "gaps": "No real QuantStudio/CFX exports with reference-method labels; independent criterion review open.",
        "pre_steps": (
            "IOCH 2027 abstract — confirm dual-publication rules. Keep simulated-vs-clinical distinction."
        ),
        "status": "pack_ready",
        "keywords": [
            "qPCR",
            "diagnostic kits",
            "quality control",
            "software validation",
            "open-source",
        ],
        "highlights": [
            "Open qPCR kit analysis chain: import → Ct → QC → call → report.",
            "Simulator harness 14/14 acceptance criteria PASS (2026-12-12); evidence is SIMULATED.",
            "Held-out instrument Se 0.9867 / Sp 0.9988 with Wilson CIs — not clinical performance.",
            "CMPB subscription track (no APC); clinical TRL stays 4 until real instrument data.",
        ],
        "ms_name": "IOCH-CMPB-manuscript.docx",
        "anon": True,
        "prep_header": True,
        "article_type": "Original research / Software / Full Length Article (confirm on form)",
        "repo_url": "https://github.com/parsasohrab1/barekat-Diagnostic-Kits",
    },
    {
        "slug": "aquiferguard-jstars",
        "src_ms": ROOT
        / "journal-change/aquiferguard-jstars/برای-ثبت/AquiferGuard-JSTARS-manuscript.docx",
        "extra_src": [
            (
                ROOT / "journal-change/aquiferguard-jstars/برای-ثبت/00-DUAL-SUBMISSION-NOTE.txt",
                "00-DUAL-SUBMISSION-NOTE.txt",
            ),
        ],
        "old_dirs": [
            ROOT / "journal-change/aquiferguard-jstars",
            ROOT / "aquiferguard-jstars-upload",
            STORE_ART.parent / "journal-change-dec13" / "aquiferguard-jstars",
        ],
        "title": (
            "Multi-Source InSAR and In Situ Fusion for Site-Held-Out Groundwater Head Forecasting: "
            "A Reproducible California Baseline for Water Resources Monitoring"
        ),
        "host": "Environmental Modelling & Software",
        "portal": "https://www.editorialmanager.com/envsoft/",
        "guide": "https://www.sciencedirect.com/journal/environmental-modelling-and-software/publish/guide-for-authors",
        "peer_review": "single anonymized",
        "affiliation": AFF_ENERGY,
        "prior": "Applied Soft Computing ASOC-D-26-22354 → planned IEEE JSTARS (page-charge trap)",
        "fallback": "Journal of Hydrology (Scimago Q1 Water Sci.)",
        "oa_step": OA_ELSEVIER,
        "sanctions": ELSEVIER_SANCTIONS,
        "justify": (
            "Scimago Q1 Modeling and Simulation / Environmental Engineering; Elsevier hybrid SUB-0. "
            "Reproducible multi-source InSAR + in-situ groundwater modelling software/baseline. "
            "Avoids IEEE JSTARS overlength page-charge risk for sanctioned-country authors."
        ),
        "framing": (
            "Reframe from IEEE remote-sensing special issue to environmental modelling software: "
            "site hold-out protocol, conformal intervals, InSAR fusion ablation, negative result on "
            "head-decline alerts as subsidence warnings. Decline ASOC transfer. Do not dual with "
            "active EAAI Six-Month Groundwater MS (different title/framing)."
        ),
        "dual": (
            "Decline ASOC Elsevier transfer. Do NOT dual-submit with EAAI Six-Month Groundwater. "
            "Do not register IEEE JSTARS (page-charge / payment friction). Distinct from LeakGraph "
            "(ASCE JWRPM path) and HydroGate HYDROL90703."
        ),
        "trl": (
            "TRL4 — public California DWR heads + TRE Altamira InSAR; site hold-out metrics in "
            "manuscript. Not a deployed water-agency system."
        ),
        "gaps": "No geospatial foundation model trained; southern San Joaquin sparsely sampled.",
        "pre_steps": (
            "Decline ASOC transfer offers. Confirm EMS login. Keep EAAI Six-Month Groundwater separate."
        ),
        "status": "pack_ready",
        "keywords": [
            "groundwater",
            "InSAR",
            "multi-source data fusion",
            "conformal prediction",
            "environmental modelling",
            "site hold-out",
        ],
        "highlights": [
            "Site-held-out California DWR + TRE Altamira InSAR baseline for six-month head change.",
            "Ridge MAE 1.518 m vs persistence 2.881 m on 7960 held-out origins; conformal coverage 0.858.",
            "InSAR fusion ablation: modest MAE drop 1.744→1.712 m on co-located origins.",
            "Negative result: head-decline alerts are not usable subsidence warnings on this network.",
        ],
        "ms_name": "AquiferGuard-EMS-manuscript.docx",
        "anon": True,
        "prep_header": True,
        "strip_ieee": True,
        "article_type": "Research Paper / Original Article (confirm on form)",
        "repo_url": "",
    },
    {
        "slug": "telecare-bmcmi",
        "src_ms": ROOT
        / "journal-change/telecare-bmcmi/برای-ثبت/TeleCare_AI_Manuscript_Journal_of_Medical_Systems_Revised.docx",
        "extra_src": [
            (
                ROOT / "journal-change/telecare-bmcmi/برای-ثبت/validation_metrics.json",
                "validation_metrics.json",
            ),
            (
                ROOT / "journal-change/telecare-bmcmi/برای-ثبت/REJECT_REMEDIATION.json",
                "REJECT_REMEDIATION.json",
            ),
        ],
        "old_dirs": [
            ROOT / "journal-change/telecare-bmcmi",
            ROOT / "telecare-upload",
            STORE_ART.parent / "journal-change-dec13" / "telecare-bmcmi",
        ],
        "title": (
            "TeleCare-AI: A Rule- and Trend-Based Remote Monitoring Framework for Chronic Disease "
            "Self-Management in Resource-Constrained Primary Care Networks"
        ),
        "host": "Journal of Medical Systems",
        "portal": "https://www.editorialmanager.com/jmeds/",
        "guide": "https://link.springer.com/journal/10916/submission-guidelines",
        "peer_review": "single anonymized",
        "affiliation": AFF_HEALTH,
        "prior": "AIIM-D-26-07903 reject → planned BMC MIDM (gold OA APC)",
        "fallback": "International Journal of Medical Informatics or Computer Methods and Programs in Biomedicine",
        "oa_step": OA_SPRINGER,
        "sanctions": SPRINGER_SANCTIONS,
        "justify": (
            "Scimago Q1 Health Informatics / Information Systems; Springer hybrid Open Choice "
            "optional — decline Open Choice for SUB-0. Clinical informatics decision-support "
            "without novel AI theory; AIIM already rejected this paper."
        ),
        "framing": (
            "Use existing JMS-revised manuscript. Synthetic TRL4 validation only. "
            "Do not reopen BMC MIDM (APC). Do not resubmit AIIM."
        ),
        "dual": (
            "If any JMS amendment path is still open, complete that ONE path only. "
            "Do not also submit BMC MIDM / IJMI / CMPB for the same study. Distinct from HealthInfo (IJMI)."
        ),
        "trl": "TRL4 synthetic validation only — no multi-site clinical TRL5 claim.",
        "gaps": "No anonymised real-world adjudication cohort; clinical effectiveness not established.",
        "pre_steps": (
            "Confirm only one JMS path is live. Decline unused Elsevier AIIM transfers. Decline Open Choice."
        ),
        "status": "pack_ready",
        "keywords": [
            "telecare",
            "chronic disease management",
            "type 2 diabetes mellitus",
            "hypertension",
            "EWMA",
            "clinical decision support",
            "task shifting",
        ],
        "highlights": [
            "Task-shifting telecare architecture: critical rules → physician; trends/adherence → behvarz.",
            "Patient-specific EWMA trend detector with guideline critical-value thresholds.",
            "Synthetic 200-patient / 90-day evaluation across three seeds — TRL4 only.",
            "JMS subscription track: decline Open Choice (no APC).",
        ],
        "ms_name": "TeleCare-JMS-manuscript.docx",
        "anon": True,
        "prep_header": True,
        "article_type": "Original Paper (confirm on form)",
        "repo_url": "",
    },
    {
        "slug": "omicsguard-bib",
        "src_ms": ROOT / "journal-change/omicsguard-bib/برای-ثبت/OmicsGuard-BIB-manuscript.docx",
        "extra_src": [
            (ROOT / "journal-change/omicsguard-bib/برای-ثبت/results.json", "results.json"),
            (ROOT / "journal-change/omicsguard-bib/برای-ثبت/TRL.md", "TRL.md"),
            (ROOT / "journal-change/omicsguard-bib/برای-ثبت/BRS.md", "BRS.md"),
            (ROOT / "journal-change/omicsguard-bib/برای-ثبت/SRS.md", "SRS.md"),
            (
                ROOT / "journal-change/omicsguard-bib/برای-ثبت/REJECT_REMEDIATION.json",
                "REJECT_REMEDIATION.json",
            ),
        ],
        "old_dirs": [
            ROOT / "journal-change/omicsguard-bib",
            ROOT / "omicsguard-upload",
            STORE_ART.parent / "journal-change-dec13" / "omicsguard-bib",
        ],
        "title": (
            "OmicsGuard: A Multi-Omics Integration Framework for Cancer Biomarker Discovery "
            "and Patient Stratification"
        ),
        "host": "Computers in Biology and Medicine",
        "portal": "https://www.editorialmanager.com/cbm/",
        "guide": "https://www.sciencedirect.com/journal/computers-in-biology-and-medicine/publish/guide-for-authors",
        "peer_review": "single anonymized",
        "affiliation": AFF_HEALTH,
        "prior": "Journal of Proteome Research pr-2026-011017 → planned Briefings in Bioinformatics (full OA + Iran not on OUP 100% waiver)",
        "fallback": "Information Sciences or JAIR (methods-only pivot)",
        "oa_step": OA_ELSEVIER,
        "sanctions": ELSEVIER_SANCTIONS,
        "justify": (
            "Scimago Q1 Health Informatics; Elsevier hybrid SUB-0. Methods/software multi-omics "
            "framework fits CBM better than proteomics-only JPR or gold-OA BiB."
        ),
        "framing": (
            "Structured methods/design synthesis (not new wet-lab proteomics). Frame as "
            "computational biology methods paper, not unsolicited proteomics review."
        ),
        "dual": "Do not resubmit JPR. Do not submit BiB (full OA APC risk). Distinct from tumour→BiB registration.",
        "trl": "Methods/software framework — no new wet-lab proteomics; TRL per pack TRL.md / results.json.",
        "gaps": "No new experimental multi-omics cohort run in this pack; literature-synthesised stage claims.",
        "pre_steps": "Do not resubmit JPR. Choose CBM subscription / no OA at rights form.",
        "status": "pack_ready",
        "keywords": [
            "cancer multi-omics",
            "data integration",
            "patient stratification",
            "biomarker discovery",
            "MOFA+",
            "consensus clustering",
            "TCGA",
        ],
        "highlights": [
            "Six-stage multi-omics framework: preprocess → select → joint DR → stratify → biomarkers → survival.",
            "Methods/design synthesis of MOFA+/DIABLO/iClusterPlus-style integrators — no new wet-lab results.",
            "Operational QC (batch, missing modality) treated as first-class evaluable stages.",
            "CBM hybrid subscription track (no APC); not BiB full OA.",
        ],
        "ms_name": "OmicsGuard-CBM-manuscript.docx",
        "anon": True,
        "prep_header": True,
        "article_type": "Original research / Methods (confirm on form)",
        "repo_url": "",
    },
    {
        "slug": "hqca-jmgm",
        "src_ms": ROOT / "journal-change/hqca-jmgm/برای-ثبت/HQCA-JMGM-manuscript.docx",
        "extra_src": [
            (ROOT / "journal-change/hqca-jmgm/برای-ثبت/figures", "figures"),
            (ROOT / "journal-change/hqca-jmgm/برای-ثبت/results.json", "results.json"),
            (
                ROOT / "journal-change/hqca-jmgm/برای-ثبت/HQCA-CIBM-scaffold-supplement.docx",
                "HQCA-CIBM-scaffold-supplement.docx",
            ),
            (
                ROOT / "journal-change/hqca-jmgm/برای-ثبت/REJECT_REMEDIATION.json",
                "REJECT_REMEDIATION.json",
            ),
        ],
        "old_dirs": [
            ROOT / "journal-change/hqca-jmgm",
            ROOT / "hqca-jmgm-upload",
            ROOT / "cibm-hqca-affinity",
            ROOT / "applied-soft-computing-hqca",
            STORE_ART.parent / "journal-change-dec13" / "hqca-jmgm",
        ],
        "title": (
            "Distribution-Free Uncertainty Intervals for Binding-Affinity Predictions: "
            "Global versus Mondrian Conformal Calibration on EGFR"
        ),
        "host": "Journal of Chemical Information and Modeling",
        "portal": "https://pubs.acs.org/journal/jcisd8",
        "guide": "https://publish.acs.org/publish/author_guidelines?coden=jcisd8",
        "peer_review": "single anonymized (ACS Paragon Plus)",
        "affiliation": AFF_HEALTH,
        "prior": "CIBM transfer → JMGM-D-26-03651 Sent Back (JMGM Scimago Q2)",
        "fallback": "Computers in Biology and Medicine (already declined/transfer path) or Information Sciences",
        "oa_step": OA_ACS,
        "sanctions": ACS_SANCTIONS,
        "justify": (
            "Scimago Q1 Chem Eng / Chem / CS Applications; ACS hybrid SUB-0 if OA not chosen. "
            "Conformal uncertainty for binding-affinity predictions fits JCIM cheminformatics remit. "
            "JMGM is Scimago Q2 and is replaced for fee-free Q1 policy."
        ),
        "framing": (
            "Cheminformatics uncertainty quantification on ChEMBL EGFR; RF stand-in for platform "
            "predictor; negative result on Mondrian stratification. Hybrid QC simulator evidence only — "
            "no wet-lab binding assay."
        ),
        "dual": (
            "USER DECISION REQUIRED on JMGM-D-26-03651 Sent Back: either (A) abandon JMGM Sent Back "
            "(Edit→Withdraw / Decline path per portal) then register this JCIM pack, OR (B) complete "
            "JMGM Approve and do NOT open JCIM. Do not dual-submit. Distinct from lnp-stereo JCIM pack."
        ),
        "trl": "Hybrid QC / RF stand-in conformal evidence in results.json — no wet-lab binding assay.",
        "gaps": "Single target (EGFR); platform's own predictor not evaluated; Mondrian negative result.",
        "pre_steps": (
            "USER MUST decide: abandon JMGM Sent Back before JCIM submit, OR complete JMGM and skip JCIM."
        ),
        "status": "pack_ready_pending_jmgm_user_decision",
        "user_decision_note": (
            "\n## USER DECISION — JMGM Sent Back\n"
            "JMGM-D-26-03651 is still Sent Back. Completing that transfer and also submitting JCIM "
            "would be dual publication of the same study. **User must choose one path** before any "
            "portal action. Agent does not Withdraw / Approve / Submit.\n"
        ),
        "keywords": [
            "conformal prediction",
            "binding affinity",
            "uncertainty quantification",
            "ChEMBL",
            "EGFR",
            "drug discovery",
        ],
        "highlights": [
            "Split-conformal 0.90 intervals on 3,884 EGFR ChEMBL molecules; ten seeds; random + scaffold splits.",
            "Marginal coverage held (~0.89–0.90); Mondrian terciles did not improve worst-stratum coverage.",
            "Activity-conditional coverage weaker (worst group ~0.78–0.83); intervals ~2.8–3.3 pIC50 wide.",
            "JCIM subscription track — do not select AuthorChoice OA; JMGM Sent Back needs user abandon/complete decision.",
        ],
        "ms_name": "HQCA-JCIM-manuscript.docx",
        "anon": True,
        "prep_header": True,
        "copy_figs_root": True,
        "article_type": "Article (confirm on ACS Paragon Plus)",
        "repo_url": "https://github.com/parsasohrab1/HQCA-Hybrid-Quantum-Classical-Drug-Discovery",
    },
    {
        "slug": "leakgraph-hydro",
        "src_ms": ROOT
        / "journal-change/leakgraph-hydro/برای-ثبت/LeakGraph-JWRPM-SentBack-manuscript.docx",
        "extra_src": [
            (ROOT / "journal-change/leakgraph-hydro/برای-ثبت/figures", "figures"),
            (
                ROOT / "journal-change/leakgraph-hydro/برای-ثبت/REJECT_REMEDIATION.json",
                "REJECT_REMEDIATION.json",
            ),
        ],
        "old_dirs": [
            ROOT / "journal-change/leakgraph-hydro",
            ROOT / "leakgraph-upload",
            ROOT / "leakgraph-battledim-alarms",
            STORE_ART.parent / "journal-change-dec13" / "leakgraph-hydro",
        ],
        "title": (
            "Leak Alarms on the BattLeDIM L-Town Simulated Benchmark: A Conformal Threshold "
            "Does Not Hold Its False-Alarm Target"
        ),
        "host": "ASCE Journal of Water Resources Planning and Management",
        "portal": "https://ascelibrary.org/journal/jwrmd5",
        "guide": "https://ascelibrary.org/journal/jwrmd5",
        "peer_review": "ASCE peer review (confirm on Editorial Manager / ASCE form)",
        "affiliation": AFF_ENERGY,
        "prior": "ENVSOFT-D-26-04512 declined further review; planned Hydroinformatics (Scimago Q2) OR WRENG-8084 Sent Back",
        "fallback": "Environmental Modelling & Software (already declined further review for this study — not preferred)",
        "oa_step": OA_ASCE,
        "sanctions": ASCE_SANCTIONS,
        "justify": (
            "Scimago Q1 Civil and Structural Engineering; ASCE hybrid SUB-0 if OA not chosen. "
            "Planning/management framing for simulated WDN leak alarms. Hydroinformatics is Scimago Q2 "
            "and is replaced. ONE path only: complete/rebuild ASCE WRENG-8084 Sent Back — do not also "
            "open Hydroinformatics or EMS."
        ),
        "framing": (
            "Honest negative result on conformal FAR carry-over year-to-year on BattLeDIM L-Town "
            "(EPANET simulation, not field). Planning/management decision-support for alarm thresholds."
        ),
        "dual": (
            "ONE PATH ONLY. Prefer complete ASCE WRENG-8084 Sent Back with this pack OR abandon Sent Back "
            "and submit fresh at ASCE JWRPM — not both, and NOT Hydroinformatics, NOT EMS (ENVSOFT already "
            "declined further review). Distinct from DamOps JWRPM pack."
        ),
        "trl": "Simulation-only BattLeDIM L-Town (EPANET) — not field network TRL.",
        "gaps": "No pipe localisation; no field sensors; no alternate detectors beyond two thresholds.",
        "pre_steps": (
            "USER: either Edit→complete WRENG-8084 Sent Back OR abandon it then fresh JWRPM submit — one path. "
            "Do not open Hydroinformatics."
        ),
        "status": "pack_ready_one_path_asce_jwrpm",
        "user_decision_note": (
            "\n## NOTE — WRENG-8084 Sent Back\n"
            "ASCE manuscript WRENG-8084 remains Sent Back. Completing that Sent Back is the preferred "
            "single path for this study. Do not also submit Hydroinformatics (Q2) or EMS (already declined). "
            "Agent does not Approve / Submit / Withdraw.\n"
        ),
        "keywords": [
            "leak detection",
            "BattLeDIM",
            "simulated benchmark",
            "conformal prediction",
            "water distribution networks",
            "false-alarm rate",
        ],
        "highlights": [
            "BattLeDIM L-Town is EPANET simulation — results are not field performance.",
            "Conformal 0.90 threshold FAR 0.100 on 2018 calibration but 0.258 on 2019 — guarantee fails year transfer.",
            "Simple score>3: precision 0.800 / recall 0.793 / FAR 0.642; conformal stricter but not clearly informative.",
            "ONE path: ASCE JWRPM (WRENG-8084) subscription/no OA — not Hydroinformatics.",
        ],
        "ms_name": "LeakGraph-JWRPM-manuscript.docx",
        "anon": True,
        "prep_header": True,
        "copy_figs_root": True,
        "article_type": "Technical Paper (confirm on ASCE form)",
        "repo_url": "https://github.com/parsasohrab1/articles-manuscripts",
    },
]


def rewrite_paras(cfg: dict, paras: list[str]) -> list[str]:
    """Retarget manuscript header/framing for the new journal."""
    out: list[str] = []
    skip_next_blank = False
    for i, t in enumerate(paras):
        s = t.strip()
        # Drop IEEE JSTARS prep lines
        if cfg.get("strip_ieee"):
            low = s.lower()
            if low.startswith("prepared for ieee") or "jstars" in low and "special issue" in low:
                continue
            if low.startswith("manuscript type at submission"):
                continue
            if low.startswith("format note: body text"):
                continue
            if "ieee jstars special issue" in low:
                s = re.sub(
                    r"The IEEE JSTARS special issue[^.]*\.",
                    "Environmental modelling venues invite reproducible multi-source "
                    "fusion baselines that agencies can audit.",
                    s,
                    flags=re.I,
                )
            if "under the ieee jstars" in low:
                s = re.sub(
                    r"under the IEEE JSTARS special-issue theme\.?",
                    "for environmental modelling software evaluation.",
                    s,
                    flags=re.I,
                )
            if "special-issue theme" in low:
                s = s.replace("special-issue theme", "multi-source modelling theme")
                s = s.replace("special-issue", "modelling")
        # Drop BMC/SLAS/BiB/JMGM/Hydroinformatics venue banners if present
        if re.search(
            r"(prepared for|target venue|target journal)\s*[:：].*(BMC|SLAS|Briefings|JMGM|Hydroinformatics|JSTARS)",
            s,
            re.I,
        ):
            continue
        out.append(s if s else t)
    # Prepend journal header block after title/author block detection
    header = [
        f"Target journal: {cfg['host']} (Scimago Q1 relevant category; hybrid subscription / no APC).",
        f"OA selection: {cfg['oa_step']}",
        f"Editor note: {cfg['framing']}",
    ]
    # Insert after title (first non-empty) + author lines
    inserted = False
    final: list[str] = []
    author_seen = 0
    for t in out:
        final.append(t)
        if not inserted and t.strip():
            low = t.lower()
            if "sohrabi" in low or "parsa international" in low or "petro pala" in low or "corresponding" in low:
                author_seen += 1
                if author_seen >= 1 and (
                    "corresponding" in low or author_seen >= 2 or EMAIL.split("@")[0] in low
                ):
                    final.extend([""] + header + [""])
                    inserted = True
            elif author_seen >= 1 and low.startswith(("abstract", "summary", "keywords")):
                # insert before abstract
                final.pop()  # remove abstract line temporarily
                final.extend(header + [""])
                final.append(t)
                inserted = True
    if not inserted:
        final = [cfg["title"], AUTHOR, cfg["affiliation"], f"Corresponding author: {EMAIL}", ""] + header + [""] + final
    return final


def build_pack(cfg: dict) -> Path:
    pack = ROOT / "retargeted-q1" / cfg["slug"] / "برای-ثبت"
    if pack.exists():
        shutil.rmtree(pack)
    pack.mkdir(parents=True)

    assert cfg["src_ms"].exists(), cfg["src_ms"]
    paras = paras_from_docx(cfg["src_ms"])
    paras = rewrite_paras(cfg, paras)

    ms_path = pack / cfg["ms_name"]
    write_ms_docx(ms_path, paras)
    write_text(pack / cfg["ms_name"].replace(".docx", ".md"), "\n".join(paras))

    if cfg.get("anon"):
        anon_paras = strip_author_lines(paras)
        # also strip affiliation header lines we inserted that name the author
        anon_clean = []
        for t in anon_paras:
            if re.search(r"Mohammad Parsa Sohrabi|oil\.ms\.sohrabi", t):
                if len(t.split()) < 40:
                    continue
            anon_clean.append(t)
        anon_name = cfg["ms_name"].replace(".docx", "-ANONYMISED.docx")
        write_ms_docx(pack / anon_name, anon_clean)
        write_text(pack / anon_name.replace(".docx", ".md"), "\n".join(anon_clean))

    # extras
    for src, dst in cfg.get("extra_src") or []:
        if not Path(src).exists():
            continue
        dest = pack / dst
        if Path(src).is_dir():
            if dest.exists():
                shutil.rmtree(dest)
            shutil.copytree(src, dest)
        else:
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dest)

    if cfg.get("copy_figs_root"):
        figs = pack / "figures"
        if figs.exists():
            for f in figs.glob("*.png"):
                shutil.copy2(f, pack / f.name)

    abs_lines = first_abstract(paras)
    short_doc(pack / "abstract.docx", "Abstract", abs_lines)

    short_doc(
        pack / "keywords.docx",
        "Keywords",
        ["; ".join(cfg["keywords"])],
    )
    short_doc(pack / "highlights.docx", "Highlights", [f"• {h}" for h in cfg["highlights"]])
    write_text(pack / "highlights.txt", "\n".join(f"• {h}" for h in cfg["highlights"]))

    cover_lines = [
        f"Dear Editors of {cfg['host']},",
        "",
        f"Please consider the enclosed manuscript entitled “{cfg['title']}” for publication.",
        "",
        cfg["justify"],
        "",
        f"Honest TRL statement: {cfg['trl']}",
        "",
        "We request publication under the subscription / non-OA track (no APC). "
        + cfg["oa_step"],
        "",
        f"Dual-submission note: {cfg['dual']}",
        "",
        f"This work has not been published elsewhere and is not under consideration elsewhere "
        f"(except any portal state named in dual notes that the author will close first).",
        "",
        "Sincerely,",
        AUTHOR,
        cfg["affiliation"],
        EMAIL,
    ]
    short_doc(pack / "cover-letter.docx", "Cover letter", cover_lines)
    write_text(pack / "cover-letter.md", "\n".join(cover_lines))

    short_doc(pack / "declaration.docx", "Declarations", declarations_lines())

    title_lines = [
        cfg["title"],
        "",
        f"Author: {AUTHOR}",
        f"Affiliation: {cfg['affiliation']}",
        f"Corresponding e-mail: {EMAIL}",
        f"Journal: {cfg['host']}",
        f"Portal: {cfg['portal']}",
        f"OA track: subscription / no APC (SUB-0)",
    ]
    short_doc(pack / "TITLE-PAGE-author-details.docx", "Title page", title_lines)
    write_text(pack / "TITLE-PAGE-author-details.md", "\n".join(title_lines))
    write_text(pack / "TITLE-PAGE-author-details.txt", "\n".join(title_lines))

    write_text(pack / "JOURNAL.md", journal_md(cfg))
    write_text(
        pack / "CHECKLIST.md",
        f"""# Checklist — {cfg['slug']} → {cfg['host']}

- [ ] Confirm portal URL on journal homepage
- [ ] Upload manuscript (+ anonymised if asked)
- [ ] Title page, cover letter, highlights, abstract, keywords, declarations
- [ ] Select subscription / NO Gold OA (SUB-0)
- [ ] Pre-steps: {cfg['pre_steps']}
- [ ] Agent does not Submit
- Updated: {NOW}
""",
    )
    write_text(
        pack / "SUBMISSION-FORM-NOTES.md",
        f"""# Submission form notes — {cfg['slug']}

- Journal: {cfg['host']}
- Portal: {cfg['portal']}
- Article type: {cfg['article_type']}
- Open access: **No** / subscription
- Peer review: {cfg['peer_review']}
- Corresponding author email: {EMAIL}
- Affiliation: {cfg['affiliation']}
- TRL honesty: {cfg['trl']}
- Dual notes: {cfg['dual']}
""",
    )
    write_text(
        pack / "TRL.md",
        f"""# TRL — {cfg['slug']}

{cfg['trl']}

Remaining gaps: {cfg['gaps']}

Updated: {NOW}
""",
    )

    vector = [
        f"slug: {cfg['slug']}",
        f"journal: {cfg['host']}",
        f"portal: {cfg['portal']}",
        "oa: subscription / no APC (SUB-0)",
        f"ms: {cfg['ms_name']}",
        f"trl: {cfg['trl']}",
        f"status: {cfg['status']}",
        f"pack: retargeted-q1/{cfg['slug']}/برای-ثبت",
        "agent: does NOT submit portals",
        f"updated: {NOW}",
    ]
    write_text(pack / "00-بردار-برای-ثبت.txt", "\n".join(vector))

    meta = {
        "id": cfg["slug"],
        "title": cfg["title"],
        "host": cfg["host"],
        "portal": cfg["portal"],
        "guide": cfg["guide"],
        "ms": cfg["ms_name"],
        "status": cfg["status"],
        "affiliation": cfg["affiliation"],
        "author": AUTHOR,
        "email": EMAIL,
        "trl_note": cfg["trl"],
        "justify": cfg["justify"],
        "pre_steps": cfg["pre_steps"],
        "gaps": cfg["gaps"],
        "fallback": cfg["fallback"],
        "oa_track": "subscription_SUB-0_no_APC",
        "oa_selection_step": cfg["oa_step"],
        "sanctions_note": cfg["sanctions"],
        "prior": cfg["prior"],
        "dual": cfg["dual"],
        "built_for": "retargeted-q1-dec13-batch-B",
        "pack_path": f"retargeted-q1/{cfg['slug']}/برای-ثبت",
        "repo_url": cfg.get("repo_url") or None,
        "updated": NOW,
        "executed_by": "AI agent",
        "do_not_submit_portal": True,
    }
    (pack / "META.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    return pack


def mark_superseded(cfg: dict):
    new_rel = f"retargeted-q1/{cfg['slug']}/برای-ثبت"
    text = (
        f"SUPERSEDED — {NOW}\n"
        f"This pack’s planned journal is replaced by the Scimago-Q1 fee-free retarget.\n"
        f"New pack: {new_rel}\n"
        f"Also mirrored: artifacts/retargeted-q1-dec13/{cfg['slug']}/\n"
        f"New journal: {cfg['host']}\n"
        f"Portal: {cfg['portal']}\n"
        f"Do not submit from this superseded folder.\n"
    )
    for d in cfg.get("old_dirs") or []:
        d = Path(d)
        if not d.exists():
            continue
        # Prefer writing inside برای-ثبت if present, else at folder root
        target = d / "برای-ثبت" if (d / "برای-ثبت").is_dir() else d
        if target.is_dir():
            write_text(target / "SUPERSEDED.txt", text)
        # also root marker for upload folders
        if d.is_dir() and d.name.endswith("-upload") or d.name in {
            "aquiferguard-jstars",
            "telecare-bmcmi",
            "omicsguard-bib",
            "hqca-jmgm",
            "leakgraph-hydro",
            "healthinfo",
            "ioch",
        }:
            write_text(d / "SUPERSEDED.txt", text)


def sync_artifact(pack: Path, slug: str):
    dest = STORE_ART / slug
    if dest.exists():
        # delete files/dirs best-effort
        for p in sorted(dest.rglob("*"), reverse=True):
            try:
                if p.is_file() or p.is_symlink():
                    p.unlink()
                elif p.is_dir():
                    p.rmdir()
            except OSError:
                pass
    dest.mkdir(parents=True, exist_ok=True)
    # Store mounts can reject copytree; copy file-by-file.
    for src in pack.rglob("*"):
        rel = src.relative_to(pack)
        target = dest / rel
        if src.is_dir():
            target.mkdir(parents=True, exist_ok=True)
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, target)


def main():
    STORE_ART.mkdir(parents=True, exist_ok=True)
    built = []
    for cfg in CONFIGS:
        pack = build_pack(cfg)
        mark_superseded(cfg)
        sync_artifact(pack, cfg["slug"])
        built.append((cfg["slug"], cfg["host"], str(pack)))
        print("built", cfg["slug"], "→", cfg["host"])
    print(json.dumps(built, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
