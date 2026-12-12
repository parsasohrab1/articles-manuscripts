# -*- coding: utf-8 -*-
"""Build untouched shard-C packs — PCI/PCJ first, then Heliyon/eLife. TRL5 only."""
from __future__ import annotations

import json
import shutil
import subprocess
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from docx import Document
from docx.shared import Cm, Pt, Inches

ROOT = Path(__file__).resolve().parent
PRODUCTS = ROOT / "untouched-products"
PACKS = ROOT / "untouched-packs"
STORE_ART = Path("/cursor/stores/self/artifacts/untouched-packs-dec13")
TEHRAN = ZoneInfo("Asia/Tehran")
NOW = datetime.now(TEHRAN).strftime("%Y-%m-%d %H:%M Asia/Tehran")
AUTHOR = "Mohammad Parsa Sohrabi"
EMAIL = "oil.ms.sohrabi@gmail.com"
AFF_HEALTH = "Parsa International Group, Istanbul, Turkey"
AFF_ENERGY = "Petro Pala Toos, Tehran, Iran"
ORCID = "ORCID: not available in author records (do not invent)"

APC_PCI = {
    "apc_amount": "USD 0 — PCI recommendation review is free; PCJ publishes PCI-recommended articles free of charge (PCJ About page).",
    "waiver_policy_published": "Not applicable (no APC). PCJ publishes unconditionally free of charge articles recommended by a PCI.",
    "waiver_request_step": "None for PCI/PCJ fees. Author posts a preprint then submits a PCI recommendation request on the thematic PCI site.",
    "iran_sanctions_or_eligibility_note": "No APC/country-eligibility gate found for PCI/PCJ fees. Preprint servers may have their own account rules — verify separately. Do not claim a fee waiver: there is no fee.",
}
APC_HELIYON = {
    "apc_amount": "Heliyon (Cell Press / Elsevier) charges an APC for gold OA. Exact USD amount is calculated in Editorial Manager at submission — verify live price in EM (historical order ~USD 2,100; not an invoice).",
    "waiver_policy_published": "Elsevier Research4Life / geographic OA pricing: Iran is listed among upper-middle-income countries asked to pay 45% of the APC (published partial discount, not a documented 100% waiver). Elsevier also notes it may be unable to receive payments due to trade sanctions in some cases.",
    "waiver_request_step": "1) In Heliyon EM Open Access / APC step, confirm automatic geographic/Research4Life offer for Iran (published share: 45% of APC). 2) If no automatic offer, use Elsevier OA waiver/discount request from EM / Elsevier pricing pages and keep written confirmation. 3) Do NOT assume a full Iranian waiver unless EM shows it.",
    "iran_sanctions_or_eligibility_note": "Potential payment/sanctions friction per Elsevier pricing notes. Dual affiliation Istanbul + Tehran — use the affiliation EM asks for billing/eligibility. User believes Iranian authors receive fee relief; this pack records published Elsevier policy (partial discount for Iran) unless live EM shows a stronger waiver.",
}
APC_ELIFE = {
    "apc_amount": "eLife uses a publish-then-review model with a publication fee (verify live amount on eLife publication-fees page; this environment could not fetch that page).",
    "waiver_policy_published": "eLife publishes fee-waiver / ability-to-pay options on its fees/author-guide pages. Exact Iranian eligibility was not independently verified here (fees page HTTP 406 in this run).",
    "waiver_request_step": "1) Read https://elifesciences.org/about/publicationfees and linked waiver form before submit. 2) Request waiver/discount via eLife published process if needed. 3) Do not assert approval until eLife confirms in writing.",
    "iran_sanctions_or_eligibility_note": "Check eLife current geographic/sanctions/payment policy on the fees page before paying or requesting waiver. Not verified in this agent environment.",
}


def new_doc() -> Document:
    doc = Document()
    sec = doc.sections[0]
    sec.top_margin = Cm(2.2)
    sec.bottom_margin = Cm(2.2)
    sec.left_margin = Cm(2.4)
    sec.right_margin = Cm(2.4)
    style = doc.styles["Normal"]
    style.font.name = "Times New Roman"
    style.font.size = Pt(11)
    return doc


def add_p(doc, text, *, bold=False, size=11):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = bold
    run.font.name = "Times New Roman"
    run.font.size = Pt(size)
    return p


def add_h(doc, text, level=1):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = True
    run.font.name = "Times New Roman"
    run.font.size = Pt(14 if level == 1 else 12)
    return p


def short_doc(path: Path, title: str, lines: list[str]):
    doc = new_doc()
    add_p(doc, title, bold=True, size=14)
    for line in lines:
        add_p(doc, line)
    path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(path)


def write(path: Path, text: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip() + "\n", encoding="utf-8")


def load_results(slug: str) -> dict:
    return json.loads((PRODUCTS / slug / "results" / "results.json").read_text(encoding="utf-8"))


PACKS_META = [
    {
        "slug": "npa-volumetrics",
        "title": "MRI-Derived Brain Volumetrics for Dementia Screening Alerts: Baselines, Calibration, Conformal Sets, and OASIS-2 Operational Replay",
        "host": "PCI Mathematical and Computational Biology (recommendation) → Peer Community Journal",
        "portal": "https://mathcompbiol.peercommunityin.org/",
        "pcj_portal": "https://peercommunityjournal.org/",
        "fallback_host": "eLife",
        "fallback_portal": "https://elifesciences.org/submit-your-research",
        "fallback2_host": "Heliyon",
        "fallback2_portal": "https://www.editorialmanager.com/heliyon/",
        "choice_oneline": "PCI Math Comp Biol fits computational screening methods on public neuroimaging tables; PCJ is the fee-free path after recommendation.",
        "fallback_oneline": "If PCI scope/capacity fails: eLife (biomedical computational study) then Heliyon (broad OA methods; APC).",
        "venue_type": "pci",
        "preprint_servers": ["bioRxiv", "medRxiv", "arXiv (q-bio/cs.LG)", "Zenodo"],
        "preferred_preprint": "bioRxiv or medRxiv",
        "field": "health",
        "ms_stem": "NPA-Volumetrics-PCI-MCB",
        "keywords": ["OASIS", "brain volumetrics", "dementia screening", "conformal prediction", "calibration", "operational replay"],
        "apc": APC_PCI,
        "fallback_apc": APC_ELIFE,
        "fallback2_apc": APC_HELIYON,
        "justify": "Priority-1 PCI/PCJ for computational biology methods on real OASIS cohorts with external validation and ops replay. PCJ is free after recommendation.",
        "pre_steps": [
            "Deposit preprint on bioRxiv/medRxiv (or arXiv/Zenodo) BEFORE the PCI recommendation request.",
            "Submit recommendation request at https://mathcompbiol.peercommunityin.org/.",
            "After recommendation: publish in PCJ (free) OR a PCI-friendly journal.",
            "Do not dual-submit with neuropredict (JMS).",
            "Accept OASIS data-use terms.",
        ],
        "novelty": "Real OASIS-1 volumetrics + OASIS-2 external validation + conformal screening ops replay — distinct from neuropredict.",
    },
    {
        "slug": "clincal",
        "title": "Post-Hoc Calibration and Conformal Reliability Alerts on Real Clinical Tables: Heart Disease and an Independent WDBC Operational Replay",
        "host": "PCI Mathematical and Computational Biology (recommendation) → Peer Community Journal",
        "portal": "https://mathcompbiol.peercommunityin.org/",
        "pcj_portal": "https://peercommunityjournal.org/",
        "fallback_host": "Heliyon",
        "fallback_portal": "https://www.editorialmanager.com/heliyon/",
        "fallback2_host": "eLife",
        "fallback2_portal": "https://elifesciences.org/submit-your-research",
        "choice_oneline": "PCI Math Comp Biol matches calibration/conformal reliability methodology on full UCI clinical tables.",
        "fallback_oneline": "If PCI unfit: Heliyon (APC — see waiver steps); eLife only if framed as biomedical methods.",
        "venue_type": "pci",
        "preprint_servers": ["arXiv (stat.ML / cs.LG)", "Zenodo", "medRxiv"],
        "preferred_preprint": "arXiv (stat.ML) or medRxiv",
        "field": "health",
        "ms_stem": "ClinCal-PCI-MCB",
        "keywords": ["calibration", "ECE", "conformal prediction", "UCI Heart Disease", "WDBC", "reliability"],
        "apc": APC_PCI,
        "fallback_apc": APC_HELIYON,
        "fallback2_apc": APC_ELIFE,
        "justify": "Calibration/conformal methods with two real clinical tables fit PCI Math Comp Biol; PCJ free after recommendation.",
        "pre_steps": [
            "Post preprint (arXiv stat.ML or medRxiv) before PCI request.",
            "Submit PCI Math Comp Biol recommendation request.",
            "Do not dual-submit with readmitcal.",
            "If Heliyon fallback: complete APC geographic/discount step in EM.",
        ],
        "novelty": "Calibration-first conformal alerts on UCI Heart + WDBC replay — not readmission or imaging.",
    },
    {
        "slug": "diagtriage",
        "title": "Diagnostic Triage Ranking with Conformal Abstention: Real UCI Acute Inflammations and External Heart Disease Replay",
        "host": "PCI Health (recommendation) → Peer Community Journal",
        "portal": "https://health.peercommunityin.org/",
        "pcj_portal": "https://peercommunityjournal.org/",
        "fallback_host": "eLife",
        "fallback_portal": "https://elifesciences.org/submit-your-research",
        "fallback2_host": "Heliyon",
        "fallback2_portal": "https://www.editorialmanager.com/heliyon/",
        "choice_oneline": "PCI Health fits diagnostic triage/decision-support methods on real clinical tables.",
        "fallback_oneline": "If PCI Health declines scope: eLife then Heliyon.",
        "venue_type": "pci",
        "preprint_servers": ["medRxiv", "bioRxiv", "Zenodo"],
        "preferred_preprint": "medRxiv",
        "field": "health",
        "ms_stem": "DiagTriage-PCI-Health",
        "keywords": ["diagnostic triage", "conformal abstention", "UCI Acute Inflammations", "clinical decision support"],
        "apc": APC_PCI,
        "fallback_apc": APC_ELIFE,
        "fallback2_apc": APC_HELIYON,
        "justify": "Triage ranking with abstention on real diagnosis-style public data is in-scope for PCI Health; PCJ free after recommendation.",
        "pre_steps": [
            "Deposit medRxiv preprint first.",
            "Submit recommendation request at https://health.peercommunityin.org/.",
            "Do not claim ED deployment.",
            "If eLife/Heliyon fallback: follow APC/waiver steps in JOURNAL.md.",
        ],
        "novelty": "Triage ranking + abstention — not calibration-only (clincal) or diabetes acuity strata (riskstrat).",
    },
    {
        "slug": "riskstrat",
        "title": "Conformal Risk Stratification with Abstention on UCI Diabetes 130: Temporal and Unit Hold-Out Plus Heart External Replay",
        "host": "PCI Health (recommendation) → Peer Community Journal",
        "portal": "https://health.peercommunityin.org/",
        "pcj_portal": "https://peercommunityjournal.org/",
        "fallback_host": "eLife",
        "fallback_portal": "https://elifesciences.org/submit-your-research",
        "fallback2_host": "Heliyon",
        "fallback2_portal": "https://www.editorialmanager.com/heliyon/",
        "choice_oneline": "PCI Health fits clinical risk-stratification methods on real hospital-extract tables with temporal/unit validation.",
        "fallback_oneline": "If PCI Health unfit: eLife then Heliyon. Disclose difference from readmitcal.",
        "venue_type": "pci",
        "preprint_servers": ["medRxiv", "arXiv (cs.LG)", "Zenodo"],
        "preferred_preprint": "medRxiv",
        "field": "health",
        "ms_stem": "RiskStrat-PCI-Health",
        "keywords": ["risk stratification", "conformal abstention", "Diabetes 130", "temporal validation"],
        "apc": APC_PCI,
        "fallback_apc": APC_ELIFE,
        "fallback2_apc": APC_HELIYON,
        "justify": "Acuity/extended-stay conformal strata on full Diabetes 130 with external Heart replay suits PCI Health.",
        "pre_steps": [
            "Post medRxiv preprint before PCI request.",
            "Submit to https://health.peercommunityin.org/.",
            "Emphasise outcome is NOT 30-day readmission (distinct from readmitcal).",
            "If Heliyon fallback: complete Research4Life/geographic APC step in EM.",
        ],
        "novelty": "Acuity/extended-stay conformal strata with temporal+unit hold-out — not readmitcal readmission.",
    },
    {
        "slug": "qkernelaudit",
        "title": "Auditing Quantum-Inspired Fidelity Kernels Against Classical RBF on Real UCI Tables with Operational Alignment Replay",
        "host": "Heliyon (primary) — optional PCI AI scope probe; not eLife",
        "portal": "https://www.editorialmanager.com/heliyon/",
        "pcj_portal": "https://peercommunityjournal.org/",
        "fallback_host": "Heliyon",
        "fallback_portal": "https://www.editorialmanager.com/heliyon/",
        "fallback2_host": None,
        "fallback2_portal": None,
        "choice_oneline": "No life-science PCI cleanly fits quantum-inspired kernel audits on UCI Wine/Banknote; Heliyon is the honest OA venue (optional PCI AI probe).",
        "fallback_oneline": "eLife excluded (not biomedical). PCI/PCJ only if PCI AI confirmers accept classical-sim quantum-inspired audits.",
        "venue_type": "heliyon_primary_pci_optional",
        "preprint_servers": ["arXiv (quant-ph / cs.LG / stat.ML)", "Zenodo"],
        "preferred_preprint": "arXiv",
        "field": "quantum",
        "ms_stem": "QKernelAudit-Heliyon",
        "keywords": ["quantum-inspired kernel", "fidelity kernel", "kernel alignment", "UCI Wine", "classical simulation"],
        "apc": APC_HELIYON,
        "fallback_apc": APC_HELIYON,
        "fallback2_apc": None,
        "justify": "Biology/health PCIs and eLife are a poor fit for this non-bio quantum-inspired kernel audit. Heliyon accepts computational methods (APC applies).",
        "pre_steps": [
            "Post arXiv preprint.",
            "Optional: ask PCI AI (https://ai.peercommunityin.org/) whether a recommendation request is welcome.",
            "If PCI AI declines/silent: submit Heliyon EM with APC geographic/discount step.",
            "Never claim QPU hardware results.",
            "Differentiate from qsysprofile and cisesi-caldrift.",
        ],
        "novelty": "Kernel-audit with alignment drift replay on two full UCI sets — not device calibration profiling.",
    },
    {
        "slug": "qsysprofile",
        "title": "Multi-Site IBM Calibration Snapshot Profiling with Conformal Qubit-Health Alerts and Operational Replay",
        "host": "Heliyon (primary) — optional PCI AI probe; not eLife",
        "portal": "https://www.editorialmanager.com/heliyon/",
        "pcj_portal": "https://peercommunityjournal.org/",
        "fallback_host": "Heliyon",
        "fallback_portal": "https://www.editorialmanager.com/heliyon/",
        "fallback2_host": None,
        "fallback2_portal": None,
        "choice_oneline": "IBM calibration profiling is quantum/engineering software — outside eLife and biology PCIs; Heliyon is the honest OA home.",
        "fallback_oneline": "eLife excluded. PCI/PCJ only if PCI AI accepts device-calibration software audits.",
        "venue_type": "heliyon_primary_pci_optional",
        "preprint_servers": ["arXiv (quant-ph)", "Zenodo"],
        "preferred_preprint": "arXiv (quant-ph)",
        "field": "quantum",
        "ms_stem": "QSysProfile-Heliyon",
        "keywords": ["IBM Quantum", "calibration", "T1 T2 readout", "qubit health", "conformal alerts"],
        "apc": APC_HELIYON,
        "fallback_apc": APC_HELIYON,
        "fallback2_apc": None,
        "justify": "Real IBM property-snapshot profiling with multi-site conformal alerts. PCI/PCJ only if PCI AI covers it; else Heliyon. eLife out of scope.",
        "pre_steps": [
            "Post arXiv quant-ph preprint.",
            "Optional: probe PCI AI scope.",
            "Submit Heliyon EM; complete APC geographic/discount step (Iran: published Elsevier share 45% of APC unless EM shows otherwise).",
            "Differentiate from cisesi-caldrift.",
        ],
        "novelty": "Multi-site real IBM snapshots with conformal qubit-health ops replay — not CalDrift framing.",
    },
]


def trl_from_results(slug: str, res: dict) -> str:
    return res.get("trl_claim") or res.get("trl") or "TRL5 (see results.json)"


def manuscript_body(meta: dict, res: dict):
    slug = meta["slug"]
    trl = trl_from_results(slug, res)
    if slug == "npa-volumetrics":
        g = res.get("gain_volumes_over_age_sex_logit", {})
        ext = res.get("external_oasis2", {})
        ops = res.get("ops_replay", {})
        m = res.get("models", {})
        abstract = (
            f"Background: Transparent evaluation of MRI-derived volumes for dementia screening requires real cohorts, "
            f"external validation, and deployment-style testing. Methods: Integrated prototype on full OASIS-1 "
            f"(n={res.get('n')}), OASIS-2 first-visit external test, and rolling operational replay. Results: "
            f"Age+sex+volumes AUC={m.get('age+sex+volumes|logit',{}).get('auc', float('nan')):.3f}; "
            f"ΔAUC volumes={g.get('delta_auc', float('nan')):.3f}; OASIS-2 external age+sex+volumes AUC="
            f"{ext.get('models',{}).get('age+sex+volumes',{}).get('auc', float('nan')):.3f}; ops-replay coverage≈"
            f"{ops.get('empirical_coverage')}. Conclusions: {trl}"
        )
        methods = "Public OASIS-1/OASIS-2 tables; repeated stratified CV; external validation; conformal alerts; ops replay."
        results = json.dumps({"n": res.get("n"), "gain": g, "external_status": ext.get("status"), "ops": {k: ops.get(k) for k in ("n_stream","empirical_coverage","decision_counts","failure_cases_n")}}, indent=2)
    else:
        abstract = f"Integrated TRL5 prototype: {meta['title'].split(':')[0]}. Full public datasets, held-out/temporal/unit protocols, second independent real dataset, operational replay. Claim: {trl}"
        methods = "See product README + results.json for downloads, splits, conformal rules, ops-replay."
        results = json.dumps(res, indent=2)[:8000]
    return [
        ("Abstract", abstract),
        ("Keywords", ", ".join(meta["keywords"])),
        ("1. Introduction", meta["novelty"] + " Differentiated from neuropredict / readmitcal / cisesi-caldrift."),
        ("2. Methods", methods),
        ("3. Results", "Evidence from results/results.json:\n" + results),
        ("4. Discussion and limits", trl + " Public-data operational replay — not live hospital/QPU deployment."),
        ("5. Declarations", f"Author: {AUTHOR}. Affiliations: {AFF_HEALTH}; {AFF_ENERGY}. Funding: none. COI: none beyond affiliation. Ethics: public de-identified data. AI: editorial packaging only; numbers from executed pipelines."),
        ("Data and code availability", f"Code: articles-manuscripts/untouched-products/{slug}/. Datasets via download scripts; not redistributed."),
    ]


def write_manuscript(path: Path, meta: dict, res: dict):
    doc = new_doc()
    add_h(doc, meta["title"])
    add_p(doc, AUTHOR)
    add_p(doc, AFF_HEALTH)
    add_p(doc, AFF_ENERGY)
    add_p(doc, f"Corresponding author: {EMAIL}")
    add_p(doc, ORCID)
    add_p(doc, f"Target venue: {meta['host']}", bold=True)
    for h, body in manuscript_body(meta, res):
        add_h(doc, h, level=2)
        for para in body.split("\n"):
            add_p(doc, para)
    figs = PRODUCTS / meta["slug"] / "results" / "figs"
    if figs.exists():
        add_h(doc, "Figures", level=2)
        for fp in sorted(figs.glob("f*.png"))[:8]:
            add_p(doc, fp.name, bold=True)
            try:
                doc.add_picture(str(fp), width=Inches(5.5))
            except Exception:
                add_p(doc, f"(figure {fp.name})")
    path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(path)
    md = [f"# {meta['title']}", "", f"Target venue: {meta['host']}", "", AUTHOR, AFF_HEALTH, AFF_ENERGY, EMAIL, ORCID, ""]
    for h, body in manuscript_body(meta, res):
        md += [f"## {h}", "", body, ""]
    write(path.with_suffix(".md"), "\n".join(md))


def apc_block(apc, label: str) -> str:
    if not apc:
        return f"### {label}\n\nNot applicable.\n"
    return (
        f"### {label}\n\n"
        f"- **APC amount:** {apc['apc_amount']}\n"
        f"- **Published waiver/discount policy:** {apc['waiver_policy_published']}\n"
        f"- **Waiver-request step:** {apc['waiver_request_step']}\n"
        f"- **Iran / sanctions / eligibility note:** {apc['iran_sanctions_or_eligibility_note']}\n"
        f"- **Honesty:** Do not assert a waiver that EM/PCI has not confirmed for this submission.\n"
    )


def preprint_pci_lines(meta: dict):
    return [
        f"Preprint + PCI recommendation instructions — {meta['slug']}",
        "",
        f"Preferred preprint server: {meta.get('preferred_preprint')}",
        f"Allowed servers: {', '.join(meta.get('preprint_servers', []))}",
        "",
        "Exact steps:",
        "1) Finalise manuscript/figures to match results.json (TRL5 claim unchanged).",
        "2) Create preprint-server account; upload PDF + metadata; obtain DOI or arXiv id.",
        "3) Wait until the preprint is public/citeable.",
        f"4) Open venue portal: {meta['portal']}",
        "5) For PCI venues: start NEW recommendation request; paste preprint URL/DOI; complete COI/data/code fields.",
        "6) Do NOT dual-submit the same preprint to another journal while under PCI evaluation (PCI exclusivity).",
        f"7) After positive PCI recommendation: publish in PCJ ({meta.get('pcj_portal')}) free, OR a PCI-friendly journal.",
        "8) For Heliyon primary: after preprint (optional but recommended), submit via EM and complete APC step.",
        "9) Agent does not deposit the preprint or click Submit — the user registers.",
    ]


def build_pack(meta: dict) -> Path:
    slug = meta["slug"]
    res = load_results(slug)
    trl = trl_from_results(slug, res)
    pack = PACKS / slug
    if pack.exists():
        shutil.rmtree(pack)
    pack.mkdir(parents=True)
    ms_name = f"{meta['ms_stem']}-manuscript.docx"
    write_manuscript(pack / ms_name, meta, res)

    title_lines = [
        meta["title"], "", f"Authors: {AUTHOR}", f"Affiliation 1: {AFF_HEALTH}", f"Affiliation 2: {AFF_ENERGY}", ORCID,
        f"Corresponding author: {AUTHOR} <{EMAIL}>", f"Primary venue: {meta['host']}", f"Portal: {meta['portal']}",
        f"Choice (1 line): {meta['choice_oneline']}", f"Fallback (1 line): {meta['fallback_oneline']}", trl, f"Updated: {NOW}",
    ]
    short_doc(pack / "TITLE-PAGE-author-details.docx", "Title page with author details", title_lines)
    write(pack / "TITLE-PAGE-author-details.md", "\n".join(["# Title page with author details", ""] + title_lines))
    abs_body = manuscript_body(meta, res)[0][1]
    short_doc(pack / "abstract.docx", "Abstract", [meta["title"], AUTHOR, AFF_HEALTH, EMAIL, "", abs_body])
    short_doc(pack / "keywords.docx", "Keywords", meta["keywords"])
    short_doc(pack / "highlights.docx", "Highlights", [
        f"• {trl}", f"• Primary venue: {meta['host']}", f"• Choice: {meta['choice_oneline']}",
        f"• Fallback: {meta['fallback_oneline']}", f"• Novelty: {meta['novelty']}", "• Agent does not Submit — user registers.",
    ])
    short_doc(pack / "cover-letter.docx", f"Cover letter — {meta['host']}", [
        f"Dear Editors / PCI Recommenders ({meta['host']}),", "", f"Please consider our preprint/manuscript: {meta['title']}.",
        "", meta["justify"], "", f"One-line venue choice: {meta['choice_oneline']}", f"Fallback: {meta['fallback_oneline']}",
        "", meta["novelty"], "", trl, "",
        "All quantitative claims match executed results.json; nothing was fabricated.", "",
        f"Corresponding author: {AUTHOR} <{EMAIL}>.", f"Affiliations: {AFF_HEALTH}; {AFF_ENERGY}.", "", "Sincerely,", AUTHOR,
    ])
    short_doc(pack / "declaration.docx", "Declarations", [
        f"Authorship: {AUTHOR} sole author.", f"Corresponding author: {AUTHOR} <{EMAIL}>.",
        f"Affiliations: {AFF_HEALTH}; {AFF_ENERGY}.", "Conflicts of interest: None beyond organisational affiliation.",
        "Funding: None.", "Data availability: Public datasets via product scripts; not redistributed.",
        "AI use: Generative AI assisted editorial packaging; numbers from executed pipelines only.",
        "Ethics: Public de-identified datasets only.", trl,
    ])
    short_doc(pack / "novelty-statement.docx", "Novelty statement", [meta["novelty"], "", trl])
    short_doc(pack / "PREPRINT-PCI-INSTRUCTIONS.docx", "Preprint + PCI instructions", preprint_pci_lines(meta))
    write(pack / "PREPRINT-PCI-INSTRUCTIONS.md", "\n".join(preprint_pci_lines(meta)))

    src_figs = PRODUCTS / slug / "results" / "figs"
    if src_figs.exists():
        shutil.copytree(src_figs, pack / "figures")
    shutil.copy2(PRODUCTS / slug / "results" / "results.json", pack / "results.json")
    lock = PRODUCTS / slug / "requirements.lock.txt"
    if lock.exists():
        shutil.copy2(lock, pack / "requirements.lock.txt")

    journal_md = f"""# Journal choice — {slug}

## Primary choice
**Venue:** {meta['host']}  
**Portal:** {meta['portal']}  
**PCJ (after PCI recommendation):** {meta.get('pcj_portal')}  
**One-line justification:** {meta['choice_oneline']}

## Fallback
**Fallback 1:** {meta.get('fallback_host')} — {meta.get('fallback_portal')}  
**Fallback 2:** {meta.get('fallback2_host')} — {meta.get('fallback2_portal')}  
**One-line fallback justification:** {meta['fallback_oneline']}

## Why this venue (detail)
{meta['justify']}

## TRL claim (must match manuscript / README / results.json)
{trl}

## Preprint + PCI exact steps
See `PREPRINT-PCI-INSTRUCTIONS.md`. Preferred preprint: **{meta.get('preferred_preprint')}**.

## Fees / APC / waiver (record only; do not invent approvals)
{apc_block(meta.get('apc'), 'Primary venue')}
{apc_block(meta.get('fallback_apc'), 'Fallback 1')}
{apc_block(meta.get('fallback2_apc'), 'Fallback 2')}

## Pre-steps for user
""" + "\n".join(f"- {p}" for p in meta["pre_steps"]) + f"""

## Format notes
- PCI evaluates preprints (PDF). After recommendation, PCJ accepts the PCI-recommended version for fee-free OA publication.
- Heliyon: EM manuscript + cover letter + declarations; APC step mandatory.
- eLife: life-science fallback only; follow eLife author guide.

Updated: {NOW}
"""
    write(pack / "JOURNAL.md", journal_md)
    write(pack / "CHECKLIST.md", f"""# Author checklist — {meta['host']}

- [ ] Preprint deposited and public (DOI/arXiv id recorded) when using PCI path
- [ ] PCI recommendation request OR Heliyon/eLife EM forms ready (per JOURNAL.md)
- [ ] Title / abstract / keywords match venue norms
- [ ] Cover letter addressed to this venue
- [ ] Title page with both affiliations + ORCID placeholder
- [ ] Declarations uploaded
- [ ] Figures + results.json numbers match manuscript
- [ ] APC/waiver step reviewed (JOURNAL.md) — no unverified waiver asserted
- [ ] No dual submission with sibling packs
- [ ] Agent does **not** Submit — user registers at {meta['portal']}
""")
    write(pack / "SUBMISSION-FORM-NOTES.md", f"""# Submission form notes — {slug}

- Manuscript/preprint file: `{ms_name}` (+ PDF export for preprint servers)
- Title / authors / affiliations / email / ORCID: from TITLE-PAGE
- Venue portal: {meta['portal']}
- PCI: paste preprint URL; complete recommendation-request form; follow exclusivity rules
- Heliyon EM: complete APC geographic offer step (Iran: published Elsevier share 45% of APC unless EM shows otherwise)
- eLife: only if biomedical scope fallback selected
- **Do not click final Submit until author validates uploads**
""")
    write(pack / "TRL.md", f"# TRL — {slug}\n\n{trl}\n\nUpdated: {NOW}\n")
    meta_json = {
        "id": slug, "title": meta["title"], "host": meta["host"], "portal": meta["portal"],
        "pcj_portal": meta.get("pcj_portal"), "fallback_host": meta.get("fallback_host"),
        "fallback_portal": meta.get("fallback_portal"), "fallback2_host": meta.get("fallback2_host"),
        "fallback2_portal": meta.get("fallback2_portal"), "choice_oneline": meta["choice_oneline"],
        "fallback_oneline": meta["fallback_oneline"], "ms": ms_name, "status": "pack_ready",
        "author": AUTHOR, "email": EMAIL, "affiliations": [AFF_HEALTH, AFF_ENERGY], "orcid": ORCID,
        "trl_note": trl, "field": meta["field"], "venue_type": meta["venue_type"],
        "apc_primary": meta.get("apc"), "pre_steps": meta["pre_steps"], "novelty": meta["novelty"],
        "product_path": f"untouched-products/{slug}/",
        "product_repo_push": "denied_to_cursor_bot — code under untouched-products",
        "built_for": "untouched-shard-C-dec13-pci", "updated": NOW,
        "executed_by": "AI agent (shard C bc-ae603fb3)",
    }
    write(pack / "META.json", json.dumps(meta_json, ensure_ascii=False, indent=2))
    write(pack / "00-بردار-برای-ثبت.txt", "\n".join([
        f"برداشت برای ثبت — {slug} → {meta['host']}", f"عنوان: {meta['title']}", f"فایل اصلی: {ms_name}",
        f"پورتال: {meta['portal']}", f"انتخاب یک‌خطی: {meta['choice_oneline']}", f"فالبک یک‌خطی: {meta['fallback_oneline']}",
        f"نویسنده: {AUTHOR} · {EMAIL}", f"وابستگی: {AFF_HEALTH} ؛ {AFF_ENERGY}", trl,
        "پیش‌نیاز: " + " | ".join(meta["pre_steps"]),
        "APC/waiver: جزئیات در JOURNAL.md — ادعای معافیت کامل بدون تأیید پورتال نکنید",
        "کد: untouched-products/" + slug + "/", "ایجنت پورتال ثبت / Submit نمی‌کند.", f"به‌روز: {NOW}",
    ]))

    # Content-only copy into store (FS rejects chmod/permissions on dirs)
    STORE_ART.mkdir(parents=True, exist_ok=True)
    dst = STORE_ART / slug
    if dst.exists():
        subprocess.call(["rm", "-rf", str(dst)])
    for src in pack.rglob("*"):
        rel = src.relative_to(pack)
        target = dst / rel
        if src.is_dir():
            target.mkdir(parents=True, exist_ok=True)
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(src.read_bytes())
    return pack


def main():
    PACKS.mkdir(parents=True, exist_ok=True)
    built = []
    for meta in PACKS_META:
        p = build_pack(meta)
        n = sum(1 for _ in p.rglob("*") if _.is_file())
        built.append({"slug": meta["slug"], "files": n, "host": meta["host"], "portal": meta["portal"]})
        print("built", meta["slug"], n)
    print(json.dumps(built, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
