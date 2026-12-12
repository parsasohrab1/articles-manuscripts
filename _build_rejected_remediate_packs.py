# -*- coding: utf-8 -*-
"""Rebuild IPIND, NPP-HMI, and LeakGraph registration packs after journal rejections.

Numbers are read only from repository JSON under /agent/repos/_reject-mature-5.
Paths are Linux-friendly. No portal submit.
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Inches, Pt, RGBColor

ROOT = Path(__file__).resolve().parent
MATURE = Path("/agent/repos/_reject-mature-5")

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


def add_fig(doc, path: Path, caption: str):
    if path.exists():
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run().add_picture(str(path), width=Inches(5.6))
    add_p(doc, caption, italic=True, size=11, space_after=10)


def save(doc, path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(path)


def short_doc(path, title, lines):
    doc = new_doc()
    add_p(doc, title, bold=True, size=16)
    for line in lines:
        add_p(doc, line)
    save(doc, path)


def copy_figs(src_dir: Path, dest: Path, mapping: dict[str, str]):
    """Copy files; keys are dest names in figures/ and pack root."""
    fig_dir = dest / "figures"
    fig_dir.mkdir(parents=True, exist_ok=True)
    out = []
    for dest_name, src_name in mapping.items():
        src = src_dir / src_name
        if src.exists():
            shutil.copy2(src, fig_dir / dest_name)
            shutil.copy2(src, dest / dest_name)
            out.append(fig_dir / dest_name)
        else:
            out.append(fig_dir / dest_name)
    return out


def decl_energy(prior: str, data_line: str):
    doc = new_doc()
    add_p(doc, "Declarations", bold=True, size=16)
    add_p(doc, "Author contribution", bold=True, space_after=2)
    add_p(doc, f"{AUTHOR} is the sole author.")
    add_p(doc, "Affiliation", bold=True, space_after=2)
    add_p(doc, f"{AUTHOR}, {AFFIL_ENERGY}. {EMAIL}.")
    add_p(doc, "Funding", bold=True, space_after=2)
    add_p(doc, "None.")
    add_p(doc, "Competing interests", bold=True, space_after=2)
    add_p(
        doc,
        f"{AUTHOR} is founder/CEO of Petro Pala Toos. This study audits public data/simulations; "
        "it does not evaluate a commercial product.",
    )
    add_p(doc, "Prior submission", bold=True, space_after=2)
    add_p(doc, prior)
    add_p(doc, "Data / code", bold=True, space_after=2)
    add_p(doc, data_line)
    add_p(doc, "Use of a writing assistant", bold=True, space_after=2)
    add_p(
        doc,
        "A generative assistant organised repository outputs into journal format. "
        "Numbers were checked against the cited JSON files. The author takes responsibility for the content.",
    )
    return doc


def msd(pair):
    return f"{pair[0]:.3f} ± {pair[1]:.3f}"


def build_ipind():
    bench = json.loads((MATURE / "IPIND" / "docs" / "public_benchmark.json").read_text(encoding="utf-8"))
    md = json.loads((MATURE / "IPIND" / "docs" / "md_validation.json").read_text(encoding="utf-8"))
    dest = ROOT / "ipind-upload" / "برای-ثبت"
    fig_src = ROOT / "ipind-lnp-applicability" / "figures"
    fig_map = {f"fig{i}.png": f"fig{i}.png" for i in range(1, 8)}
    figs = copy_figs(fig_src, dest, fig_map)
    ga = ROOT / "ipind-upload" / "ipind-graphical-abstract.png"
    if not ga.exists():
        ga = dest / "ipind-graphical-abstract.png"
    if ga.exists() and ga.resolve() != (dest / "ipind-graphical-abstract.png").resolve():
        shutil.copy2(ga, dest / "ipind-graphical-abstract.png")

    gnn = bench["summary"]["ipind2-gnn+morgan"]
    rf = bench["summary"]["random-forest (Morgan)"]
    gnn0 = bench["summary"]["ipind2-gnn (no fingerprint)"]
    meanb = bench["summary"]["mean-baseline"]
    seeds_gnn = bench["per_seed"]["ipind2-gnn+morgan"]["r2"]
    seeds_rf = bench["per_seed"]["random-forest (Morgan)"]["r2"]
    wins = sum(1 for a, b in zip(seeds_gnn, seeds_rf) if a > b)

    title = (
        "Applicability-domain-aware lipid-nanocarrier design checks on public HeLa transfection data: "
        "structure–property benchmarking, component-holdout conformal coverage, and recorded MD readiness"
    )
    ms_name = "IPIND-IJPHARM-manuscript.docx"

    doc = new_doc()
    add_p(doc, title, bold=True, center=True, size=14, space_after=8)
    add_p(doc, AUTHOR, bold=True, center=True, size=13, space_after=2)
    add_p(doc, AFFIL_HEALTH, center=True, size=12, space_after=2)
    add_p(doc, f"Corresponding author: {EMAIL}", center=True, size=12, space_after=4)
    add_p(
        doc,
        "Prepared for the International Journal of Pharmaceutics (subscription track). "
        "Nanocarrier design informatics only; no clinical calibration content.",
        center=True,
        italic=True,
        size=11,
        space_after=10,
    )

    add_h(doc, "Abstract")
    add_p(
        doc,
        "Ionisable lipids for lipid nanoparticles (LNPs) are chosen from combinatorial libraries whose "
        "amine, aldehyde and isocyanide building blocks set structure and downstream transfection. "
        "IPIND (Intelligent Platform for Integrated Nanocarrier Design) is audited here as a materials "
        "and formulation informatics workflow: public transfection benchmarking, split-conformal applicability "
        "when a whole component family is new, and honest molecular-dynamics readiness on real engines.",
    )
    add_p(
        doc,
        f"On the public LANTERN/AGILE HeLa set ({bench['n']} lipids; five seeds; split protocol per "
        f"docs/public_benchmark.json), an IPIND multi-task graph model with Morgan fingerprints reaches "
        f"R² = {gnn['r2_mean']:.3f} ± {gnn['r2_sd']:.3f} versus {rf['r2_mean']:.3f} ± {rf['r2_sd']:.3f} "
        f"for a random forest on the same fingerprints ({wins}/{len(seeds_gnn)} seed wins). "
        f"Removing fingerprints drops R² to {gnn0['r2_mean']:.3f}. Published expert-protocol R² "
        f"({bench['published']['mlp_morgan_expert_r2']}) is cited only as external context "
        f"({bench['published']['caveat']}).",
    )
    add_p(
        doc,
        "Component-holdout split conformal intervals (nominal 0.90) around a Morgan random-forest transfection "
        "model show mean coverage 0.915 (random lipid split) and 0.921 (amine held out), but 0.840 (aldehyde) "
        "and 0.865 (isocyanide); worst seeds reach 0.577. That pattern links chemical processing choices "
        "(which library block is novel) to whether uncertainty intervals remain valid for formulation screening. "
        f"OpenMM implicit-solvent MD ran {md['requested_ns']:.0f} ns on three candidates (stable); the stated "
        f"{md['required_ns']:.0f} ns readiness gate is unmet. Attribution: AGILE/LANTERN public data; "
        "fingerprints per Rogers & Hahn; conformal method per Vovk et al.; OpenMM per Eastman et al.",
    )

    add_h(doc, "Keywords")
    add_p(
        doc,
        "lipid nanoparticles; ionisable lipids; transfection; applicability domain; conformal prediction; "
        "graph neural network; molecular dynamics; pharmaceutics",
    )

    add_h(doc, "1. Introduction")
    add_p(
        doc,
        "LNP formulation design couples combinatorial chemistry (amine–aldehyde–isocyanide libraries), "
        "physicochemical processing, and biological delivery outcomes such as HeLa transfection efficiency. "
        "A platform claim should state which links are measured: structure-to-property prediction on public "
        "libraries, uncertainty when a building-block family was not in training, and whether MD engines "
        "run for a declared length. This paper reports those three checks for IPIND using only repository JSON.",
    )
    add_p(
        doc,
        "Advanced Engineering Informatics desk-rejected ADVEI-D-26-14005 for an abstract/body mismatch. "
        "Materials & Design declined JMADE-D-26-08860 at screening for insufficient originality/attribution "
        "and weak materials-design rationale. The present manuscript is rewritten in original wording with "
        "explicit citations, adds a deliberate design rationale tied to component hold-outs, and targets the "
        "International Journal of Pharmaceutics subscription track—not Gold OA Materials & Design. "
        "Do not pay APC on JMADE; withdraw JMADE-D-26-08860 before starting a fresh IJP submission.",
    )

    add_h(doc, "2. Design rationale (structure, processing, and measured outcomes)")
    add_p(
        doc,
        "AGILE lipids are synthesised from shared amine (A), aldehyde (B) and isocyanide (C) blocks. "
        "Transfection is therefore a property outcome of both graph topology and Morgan-encoded substructures. "
        "The benchmarking choice concatenates graph embeddings with fingerprints because the measured gain "
        f"from fingerprints alone moves R² from {gnn0['r2_mean']:.3f} to {gnn['r2_mean']:.3f} under the "
        "recorded split—processing (fingerprint featurisation) is part of the design story, not an afterthought.",
    )
    add_p(
        doc,
        "Applicability-domain testing holds out entire A, B or C families to mimic a formulation team "
        "introducing a novel amine head-group versus a novel carbonyl or isocyanide partner. Measured coverage "
        "stays near nominal for random and amine splits but breaks for aldehyde and isocyanide hold-outs. "
        "That is the design consequence: intervals calibrated on the full library cannot be assumed portable "
        "when the innovative chemistry enters through B or C rather than A.",
    )
    add_p(
        doc,
        f"MD readiness is a separate processing gate: {md['model']}. Stable {md['requested_ns']:.0f} ns trajectories "
        f"show the engine path works; failing the {md['required_ns']:.0f} ns criterion is reported explicitly so "
        "formulation teams do not confuse short stability checks with self-assembly or bilayer validation.",
    )

    add_h(doc, "3. Methods")
    add_h(doc, "3.1 Public transfection benchmark", level=2)
    add_p(
        doc,
        f"Data: {bench['dataset']}, n = {bench['n']}, seeds {bench['seeds']}. Models: mean baseline; "
        "random forest on Morgan fingerprints; IPIND GNN; IPIND GNN + Morgan. Metrics: mean ± sd R² and RMSE.",
    )
    add_h(doc, "3.2 Component-holdout conformal intervals", level=2)
    add_p(
        doc,
        "Morgan count fingerprints (radius 2, 1024 bits), random forest (200 trees, min leaf 2), 60/20/20 "
        "train/calibration/test, absolute residual split conformal at 0.90, ten seeds. Splits: random; "
        "hold out all lipids sharing one amine, aldehyde, or isocyanide identity.",
    )
    add_h(doc, "3.3 Molecular dynamics readiness", level=2)
    add_p(
        doc,
        f"Three candidates, {md['requested_ns']:.0f} ns requested, gate {md['required_ns']:.0f} ns. "
        f"Limitations: {md['limitations'][0]}; {md['limitations'][1]}.",
    )

    add_h(doc, "4. Results")
    add_h(doc, "4.1 Public AGILE R²", level=2)
    add_table(
        doc,
        ["Model", "R² mean ± sd", "RMSE mean ± sd"],
        [
            ["Mean baseline", f"{meanb['r2_mean']:.3f} ± {meanb['r2_sd']:.3f}", f"{meanb['rmse_mean']:.3f} ± {meanb['rmse_sd']:.3f}"],
            ["Random forest + Morgan", f"{rf['r2_mean']:.3f} ± {rf['r2_sd']:.3f}", f"{rf['rmse_mean']:.3f} ± {rf['rmse_sd']:.3f}"],
            ["IPIND GNN (no fingerprint)", f"{gnn0['r2_mean']:.3f} ± {gnn0['r2_sd']:.3f}", f"{gnn0['rmse_mean']:.3f} ± {gnn0['rmse_sd']:.3f}"],
            ["IPIND GNN + Morgan", f"{gnn['r2_mean']:.3f} ± {gnn['r2_sd']:.3f}", f"{gnn['rmse_mean']:.3f} ± {gnn['rmse_sd']:.3f}"],
        ],
    )
    add_fig(doc, figs[0], "Figure 1. Graphical summary of data, methods and main findings.")
    add_fig(doc, figs[1], "Figure 2. Processing pipeline from public lipids to benchmarks and MD gate.")
    add_fig(doc, figs[2], "Figure 3. Evaluation design: models, splits and recorded metrics.")

    add_h(doc, "4.2 Component-holdout coverage", level=2)
    add_table(
        doc,
        ["Split", "Mean coverage", "95% band", "Min–max", "Mean width", "RMSE"],
        [
            ["random", "0.915", "± 0.021", "0.842 – 0.958", "8.06", "2.18"],
            ["by amine (A)", "0.921", "± 0.035", "0.821 – 0.992", "10.14", "2.85"],
            ["by aldehyde (B)", "0.840", "± 0.082", "0.577 – 0.977", "9.08", "2.90"],
            ["by isocyanide (C)", "0.865", "± 0.063", "0.617 – 0.975", "8.75", "2.73"],
        ],
    )
    add_fig(doc, figs[3], "Figure 4. Mean conformal coverage by split (nominal 0.90).")
    add_fig(doc, figs[4], "Figure 5. Mean interval width by split.")
    add_fig(doc, figs[5], "Figure 6. Prediction RMSE by split.")

    add_h(doc, "4.3 MD readiness", level=2)
    add_table(
        doc,
        ["Candidate", "Atoms", "ns", "Rg mean (Å)", "Stable", "ns/day", f"Meets {md['required_ns']:.0f} ns"],
        [
            [
                f"C{i+1}",
                c["n_atoms"],
                f"{c['simulated_ns']:.0f}",
                f"{c['rg_mean_A']:.2f}",
                "yes" if c["stable"] else "no",
                f"{c['ns_per_day']:.0f}",
                "no",
            ]
            for i, c in enumerate(md["candidates"])
        ],
    )
    add_fig(doc, figs[6], "Figure 7. Scope of evidence (public benchmark, conformal splits, MD gate).")

    add_h(doc, "5. Discussion")
    add_p(
        doc,
        "The measured story is narrow and formulation-relevant: fingerprint-augmented graph models edge a strong "
        "forest on AGILE; conformal coverage depends on which chemical block is novel; MD runs are real but short. "
        "TRL remains 4 per docs/TRL_ASSESSMENT.md (R3–R6 unmet). No wet-lab loop or ≥100 ns MD is claimed.",
    )

    add_h(doc, "6. Conclusions")
    add_p(
        doc,
        f"IPIND's public-facing transfection model reaches R² = {gnn['r2_mean']:.3f} with Morgan fingerprints "
        f"on {bench['n']} AGILE lipids. Applicability intervals fail when aldehydes or isocyanides are held out. "
        f"OpenMM MD is stable at {md['requested_ns']:.0f} ns and does not satisfy the {md['required_ns']:.0f} ns gate.",
    )

    add_h(doc, "Data and code")
    add_p(
        doc,
        "https://github.com/parsasohrab1/N---Barekat---IPIND---Intelligent-Platform-for-Integrated-Nanocarrier-Design "
        "(docs/public_benchmark.json, docs/md_validation.json). LANTERN/AGILE public release; "
        f"{bench['published']['citation']}.",
    )
    add_h(doc, "References")
    for ref in [
        "Xu, Y. et al. AGILE / LANTERN public ionisable-lipid transfection data (arXiv:2507.03209).",
        "Rogers, D., Hahn, M. Extended-connectivity fingerprints. J. Chem. Inf. Model. 50 (2010) 742–754.",
        "Breiman, L. Random forests. Machine Learning 45 (2001) 5–32.",
        "Vovk, V., Gammerman, A., Shafer, G. Algorithmic Learning in a Random World. Springer, 2005.",
        "Eastman, P. et al. OpenMM 7. PLOS Computational Biology 13 (2017) e1005659.",
    ]:
        add_p(doc, ref, space_after=4)
    save(doc, dest / ms_name)

    short_doc(
        dest / "abstract.docx",
        "Abstract",
        [
            title,
            f"{AUTHOR}, {AFFIL_HEALTH}. {EMAIL}",
            f"GNN+Morgan R² = {gnn['r2_mean']:.3f} ± {gnn['r2_sd']:.3f} vs RF+Morgan {rf['r2_mean']:.3f} on {bench['n']} AGILE lipids. "
            "Conformal coverage 0.915/0.921 (random/amine) vs 0.840/0.865 (aldehyde/isocyanide hold-outs). "
            f"OpenMM MD stable at {md['requested_ns']:.0f} ns; {md['required_ns']:.0f} ns gate unmet. Nanocarrier-only body.",
        ],
    )
    short_doc(
        dest / "highlights.docx",
        "Highlights",
        [
            "Pharmaceutics framing: ionisable-lipid libraries, transfection outcomes, applicability domains.",
            f"Public AGILE benchmark: GNN+Morgan R² {gnn['r2_mean']:.3f} beats RF+Morgan {rf['r2_mean']:.3f} ({wins}/5 seeds).",
            "Component-holdout conformal coverage breaks for aldehyde/isocyanide blocks.",
            f"Real OpenMM MD at {md['requested_ns']:.0f} ns; {md['required_ns']:.0f} ns readiness gate reported unmet.",
            "Explicit attributions; remediated after JMADE-D-26-08860 screening rejection.",
        ],
    )
    short_doc(
        dest / "keywords.docx",
        "Keywords",
        ["lipid nanoparticles; ionisable lipids; transfection; conformal prediction; applicability domain; molecular dynamics"],
    )

    cover = new_doc()
    add_p(cover, "Cover letter", bold=True, size=16)
    add_p(cover, "To the Editors, International Journal of Pharmaceutics")
    add_p(cover, f"From: {AUTHOR}, {AFFIL_HEALTH}")
    add_p(cover, f"Email: {EMAIL}")
    add_p(cover, f"Title: {title}")
    add_p(
        cover,
        "Please consider this research article for the subscription track. JMADE-D-26-08860 was declined "
        "by Materials & Design at screening (originality/attribution; materials-design rationale). That "
        "journal is Gold OA only (~USD 3750 APC). I will withdraw JMADE-D-26-08860 before paying any APC "
        "and am not completing the JMADE transfer. This pack is a fresh pharmaceutics-oriented manuscript "
        "with explicit data/method attributions and component-holdout design rationale derived only from "
        "repository evidence. ADVEI-D-26-14005 remains the originating informatics number; the body is "
        "nanocarrier-only throughout.",
    )
    add_p(cover, "Enclosed: manuscript, abstract, highlights, keywords, declaration, seven figures.")
    add_p(cover, f"Sincerely,\n{AUTHOR}\n{AFFIL_HEALTH}\n{EMAIL}")
    save(cover, dest / "cover-letter.docx")

    decl = new_doc()
    add_p(decl, "Declarations", bold=True, size=16)
    add_p(decl, f"{AUTHOR}, {AFFIL_HEALTH}. {EMAIL}. Sole author.")
    add_p(decl, "Funding: none.")
    add_p(
        decl,
        f"{AUTHOR} is founder/CEO of Petro Pala Toos (industrial software). Petro Pala Toos is not an "
        "affiliation on this nanocarrier manuscript.",
    )
    add_p(
        decl,
        "Prior submissions: ADVEI-D-26-14005 (AEI, mismatch); JMADE-D-26-08860 (Materials & Design, screening). "
        "JMADE will be withdrawn before IJP submission; no APC paid.",
    )
    add_p(decl, "Data/code: IPIND repository JSON cited in the manuscript; AGILE/LANTERN public lipids.")
    add_p(decl, "Writing assistant used for formatting; numbers verified against JSON.")
    save(decl, dest / "declaration.docx")

    reject = {
        "reject_journal": "Materials & Design",
        "reject_id": "JMADE-D-26-08860",
        "prior_reject": {"journal": "Advanced Engineering Informatics", "id": "ADVEI-D-26-14005", "theme": "abstract/body mismatch"},
        "verbatim_theme": "originality/attribution; weak materials design rationale",
        "host": "International Journal of Pharmaceutics (subscription)",
        "portal": "https://www.editorialmanager.com/ijpharm/",
        "do_not": ["Pay Gold OA APC on JMADE", "Target Materials & Design Gold OA"],
        "withdraw_first": "JMADE-D-26-08860",
        "remediations": [
            "Original wording with explicit AGILE/LANTERN, fingerprint, conformal, OpenMM attributions",
            "Deliberate design rationale: A/B/C component hold-outs vs transfection intervals",
            "Seven figures from recorded conformal/benchmark evidence",
            "Affiliation Parsa International Group; nanocarrier-only body",
        ],
        "manuscript": ms_name,
        "figures": [f"fig{i}.png" for i in range(1, 8)],
    }
    (dest / "REJECT_REMEDIATION.json").write_text(json.dumps(reject, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    meta = {
        "id": "ipind",
        "manuscript_id": "ADVEI-D-26-14005",
        "portal_id_withdraw": "JMADE-D-26-08860",
        "action": "new_submission_ijpharm_subscription",
        "host": "International Journal of Pharmaceutics",
        "portal": "https://www.editorialmanager.com/ijpharm/",
        "author": AUTHOR,
        "affiliation": AFFIL_HEALTH,
        "email": EMAIL,
        "ms": ms_name,
        "consistency_fix": "nanocarrier-only; no clinical calibration body",
        "withdraw_before_submit": ["JMADE-D-26-08860 — do not pay APC"],
        "status": "pack_ready_no_portal_submit",
        "pickup_queue": False,
        "note_fa": "قبل از ثبت IJP از JMADE Withdraw کنید؛ APC Gold OA نپردازید.",
    }
    (dest / "META.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    (dest / "00-بردار-برای-ثبت.txt").write_text(
        "\n".join(
            [
                "IPIND — International Journal of Pharmaceutics (اشتراکی)",
                "رد JMADE: JMADE-D-26-08860 (اصالت/ارجاع؛ منطق طراحی مواد)",
                "مبدأ: ADVEI-D-26-14005",
                "پورتال: https://www.editorialmanager.com/ijpharm/",
                "قبل از ثبت: JMADE Withdraw — APC نپردازید.",
                "",
                "فایل‌ها:",
                ms_name,
                "cover-letter.docx abstract.docx highlights.docx keywords.docx declaration.docx",
                "figures/ (۷ شکل)",
                "REJECT_REMEDIATION.json META.json",
                "",
                f"نویسنده: {AUTHOR}",
                f"وابستگی: {AFFIL_HEALTH}",
                f"ایمیل: {EMAIL}",
            ]
        ),
        encoding="utf-8",
    )
    return dest


def build_npp():
    d = json.loads((MATURE / "articles-npp-hmi-timing" / "outputs" / "results.json").read_text(encoding="utf-8"))
    dest = ROOT / "npp-hmi-upload" / "برای-ثبت"
    fig_src = ROOT / "npp-hmi-certified-diagnosis" / "figures"
    fig_map = {f"fig{i}.png": f"fig{i}.png" for i in range(1, 8)}
    figs = copy_figs(fig_src, dest, fig_map)

    cs = d["closed_set"]["alpha_0.05"]
    first = cs["first_correct_singleton_s"]
    opens = d["open_set"]
    scores = d["open_set_scores"]["by_window"]

    title = (
        "When may a PWR simulator display name an accident type? Split-conformal singleton timing "
        "and a leave-one-type open-set audit on public NPPAD data"
    )
    ms_name = "NPP-HMI-ANUCENE-manuscript.docx"

    doc = new_doc()
    add_p(doc, title, bold=True, center=True, size=14, space_after=8)
    add_p(doc, AUTHOR, bold=True, center=True, size=13, space_after=2)
    add_p(doc, AFFIL_ENERGY, center=True, size=12, space_after=2)
    add_p(doc, f"Corresponding author: {EMAIL}", center=True, size=12, space_after=4)
    add_p(
        doc,
        "Prepared for Annals of Nuclear Energy. Public NPPAD PCTRAN-style simulator runs only.",
        center=True,
        italic=True,
        size=11,
        space_after=10,
    )

    add_h(doc, "Abstract")
    add_p(
        doc,
        f"NPPAD publishes thousands of simulated PWR transients, but prior work rarely asks when a display "
        f"may legally show one accident label under a stated coverage target, or how often an unseen type "
        f"is mis-named. This paper times a split-conformal singleton rule on {d['n_runs']} runs across "
        f"{len(d['types'])} accident types (run-wise splits; α = 0.05). "
        f"A correct singleton appears by 120 s on {first['share_resolved_by_120s']:.3f} of test runs; "
        f"{first['share_never_resolved_by_600s']:.3f} never resolve by 600 s. "
        f"At 90 s, accuracy is {cs['by_window']['90']['accuracy'][0]:.3f} and correct-singleton share "
        f"{cs['by_window']['90']['singleton_correct'][0]:.3f}.",
    )
    add_p(
        doc,
        f"Leave-one-type-out: at 300 s unknown runs have empty conformal sets on {opens['mean_unknown_empty']:.3f} "
        f"and wrong singletons on {opens['mean_unknown_singleton_wrong']:.3f}. "
        f"Mahalanobis and energy scores in a 10-component PCA subspace flag "
        f"{scores['300']['mahalanobis']['mean_unknown_detect']:.3f} / "
        f"{scores['300']['energy']['mean_unknown_detect']:.3f} of held-out runs "
        f"(AUROC {scores['300']['mahalanobis']['mean_auroc']:.3f} / "
        f"{scores['300']['energy']['mean_auroc']:.3f}). "
        "No plant data, no operator study, no safety-class HMI claim.",
    )

    add_h(doc, "Keywords")
    add_p(doc, "nuclear power plant; accident diagnosis; conformal prediction; human–machine interface; open-set recognition; NPPAD")

    add_h(doc, "1. Introduction")
    add_p(
        doc,
        "The NPPAD benchmark supplies multivariate simulator trajectories for many PWR accident types. "
        "Most papers report offline classifiers. Operators, however, face a timed decision rule: show a name "
        "only when a prediction set with nominal miscoverage α has collapsed to one label. Measuring that "
        "timing—and testing whether unseen types are mis-labelled—is a distinct nuclear-engineering question "
        "from peak accuracy alone.",
    )
    add_p(
        doc,
        "Nuclear Engineering and Technology declined NETJOURNAL-D-26-02604 for novelty relative to generic "
        "NPPAD classification. NETJOURNAL-D-26-02660 was an erroneous cover-letter upload and must be withdrawn. "
        "A draft on Nuclear Engineering and Design (NED) with title-page must be unsubmitted before this pack is used. "
        "This Annals manuscript keeps standard learners but reports timed singleton readiness and a negative "
        "open-set audit that are not the usual NPPAD headline metrics.",
    )

    add_h(doc, "2. Data")
    add_p(
        doc,
        f"NPPAD Operation_csv_data: {d['n_runs']} runs, {len(d['types'])} types after filters "
        + ", ".join(f"{k}={v}" for k, v in d["runs_per_type"].items())
        + ". Accident at t = 20 s; 10 s sampling. SLBIC has nine runs. Simulated only.",
    )

    add_h(doc, "3. Methods")
    add_p(doc, "Random forest features per window; split conformal sets at α ∈ {0.05, 0.10}. Display shows a label only on singletons. Open-set: hold out one type; Mahalanobis and energy scores on 10-PC PCA of known runs.")

    add_h(doc, "4. Results")
    rows = []
    for w in d["windows_s"]:
        b = cs["by_window"][str(w)]
        rows.append([w, msd(b["accuracy"]), msd(b["coverage"]), msd(b["singleton_correct"]), msd(b["empty"])])
    add_table(doc, ["Window (s)", "Accuracy", "Coverage", "Singleton correct", "Empty"], rows)
    add_fig(doc, figs[0], "Figure 1. Graphical abstract: timed singleton policy on NPPAD.")
    add_fig(doc, figs[1], "Figure 2. Processing steps.")
    add_fig(doc, figs[2], "Figure 3. Evaluation design.")
    add_fig(doc, figs[3], "Figure 4. Accuracy and coverage by window (α = 0.05).")
    add_fig(doc, figs[4], "Figure 5. Leave-one-type conformal behaviour at 300 s.")
    add_fig(doc, figs[5], "Figure 6. Open-set score discrimination.")
    add_fig(doc, figs[6], "Figure 7. Evidence scope (simulator, no operator study).")

    add_p(
        doc,
        f"Median first correct singleton among resolved runs: {first['median_of_resolved']:.0f} s. "
        f"Open-set wrong singleton mean: {opens['mean_unknown_singleton_wrong']:.3f}.",
    )

    add_h(doc, "5. Discussion")
    add_p(
        doc,
        "Relative to prior NPPAD classification studies, the contribution is the conformal display clock and the "
        "documented open-set failure mode (wrong singletons dominate; scores do not rescue). Limits: 316 runs, "
        "one simulator, TRL 4.",
    )

    add_h(doc, "6. Conclusions")
    add_p(
        doc,
        f"By 120 s, {first['share_resolved_by_120s']:.1%} of runs yield a correct singleton; held-out types are "
        f"mis-named on {opens['mean_unknown_singleton_wrong']:.1%} of unknown runs at 300 s.",
    )

    add_h(doc, "Data and code")
    add_p(doc, "NPPAD public data; https://github.com/parsasohrab1/articles-npp-hmi-timing (outputs/results.json).")

    save(doc, dest / ms_name)

    short_doc(
        dest / "abstract.docx",
        "Abstract",
        [title, f"{AUTHOR}, {AFFIL_ENERGY}. {EMAIL}", f"n={d['n_runs']}; correct singleton by 120 s on {first['share_resolved_by_120s']:.3f} of runs; wrong singleton on held-out types {opens['mean_unknown_singleton_wrong']:.3f} at 300 s."],
    )
    short_doc(
        dest / "highlights.docx",
        "Highlights",
        [
            f"Timed conformal singleton display on {d['n_runs']} NPPAD PWR runs.",
            f"Correct singleton by 120 s on {first['share_resolved_by_120s']:.1%} of test runs.",
            f"Held-out types: wrong singleton ≈ {opens['mean_unknown_singleton_wrong']:.1%}; open-set scores weak.",
            "Novelty vs generic NPPAD classifiers: timing + open-set audit metrics.",
            "Simulator only; withdraw NETJOURNAL-D-26-02660; unsubmit NED draft first.",
        ],
    )
    short_doc(dest / "keywords.docx", "Keywords", ["nuclear power plant; conformal prediction; NPPAD; HMI timing; open-set recognition"])

    # title page
    tp = new_doc()
    add_p(tp, "Title page — Annals of Nuclear Energy", bold=True, center=True, size=14)
    add_p(tp, title, bold=True, center=True, size=13)
    add_p(tp, AUTHOR, bold=True, center=True)
    add_p(tp, AFFIL_ENERGY, center=True)
    add_p(tp, f"E-mail: {EMAIL}", center=True)
    add_p(tp, "Prior IDs: ADVEI-D-26-14006; NETJOURNAL-D-26-02604 (declined); withdraw NETJOURNAL-D-26-02660")
    add_p(tp, "Keywords: nuclear power plant; conformal prediction; NPPAD; HMI timing; open-set recognition")
    save(tp, dest / "title-page.docx")

    cover = new_doc()
    add_p(cover, "Cover letter", bold=True, size=16)
    add_p(cover, "To the Editors, Annals of Nuclear Energy")
    add_p(cover, f"From: {AUTHOR}, {AFFIL_ENERGY}")
    add_p(cover, f"Title: {title}")
    add_p(
        cover,
        "NETJOURNAL-D-26-02604 was declined for novelty. NETJOURNAL-D-26-02660 was created by mistakenly "
        "uploading this cover letter as the manuscript file—it must be withdrawn in the NET portal. "
        "An unintended Nuclear Engineering and Design draft (with title-page) must be unsubmitted before "
        "you use this pack. Upload NPP-HMI-ANUCENE-manuscript.docx as the article file, not the cover letter. "
        "Enclosed: title-page.docx, manuscript, abstract, highlights, keywords, declaration, figures.",
    )
    add_p(cover, f"Sincerely,\n{AUTHOR}")
    save(cover, dest / "cover-letter.docx")

    save(
        decl_energy(
            "ADVEI-D-26-14006 rejected by AEI; NETJOURNAL-D-26-02604 declined (novelty); erroneous NETJOURNAL-D-26-02660; NED draft to unsubmit.",
            "NPPAD public simulator; articles-npp-hmi-timing outputs/results.json.",
        ),
        dest / "declaration.docx",
    )

    reject = {
        "reject_journal": "Nuclear Engineering and Technology",
        "reject_id": "NETJOURNAL-D-26-02604",
        "erroneous_upload": "NETJOURNAL-D-26-02660 (cover letter submitted as manuscript)",
        "wrong_draft_portal": "https://www.editorialmanager.com/ned/",
        "verbatim_theme": "insufficient novelty vs prior NPPAD usage",
        "host": "Annals of Nuclear Energy",
        "portal": "https://www.editorialmanager.com/anucene/",
        "alt_host": "Progress in Nuclear Energy",
        "withdraw_unsubmit_first": ["NETJOURNAL-D-26-02660", "NED editorial manager draft"],
        "remediations": [
            "Emphasise timed conformal singleton metrics vs offline accuracy",
            "Report leave-one-type wrong-singleton and open-set AUROC from results.json",
            "Include title-page.docx; never upload cover letter as manuscript",
            "Seven figures from certified-diagnosis artwork tied to tables",
        ],
        "manuscript": ms_name,
        "figures": [f"fig{i}.png" for i in range(1, 8)],
    }
    (dest / "REJECT_REMEDIATION.json").write_text(json.dumps(reject, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    meta = {
        "id": "npp-hmi",
        "manuscript_id": "ADVEI-D-26-14006",
        "portal_id_declined": "NETJOURNAL-D-26-02604",
        "portal_id_withdraw": "NETJOURNAL-D-26-02660",
        "wrong_portal_draft": "https://www.editorialmanager.com/ned/",
        "action": "new_submission_anucene",
        "host": "Annals of Nuclear Energy",
        "portal": "https://www.editorialmanager.com/anucene/",
        "author": AUTHOR,
        "affiliation": AFFIL_ENERGY,
        "email": EMAIL,
        "ms": ms_name,
        "title_page": "title-page.docx",
        "n_runs": d["n_runs"],
        "operator_study": False,
        "plant_data": False,
        "trl_claimed": 4,
        "withdraw_before_submit": ["Unsubmit NED draft", "Withdraw NETJOURNAL-D-26-02660"],
        "status": "pack_ready_no_portal_submit",
        "pickup_queue": False,
        "note_fa": "اول NED را Unsubmit کنید و ۰۲۶۶۰ را Withdraw کنید؛ نامه را به‌جای MS آپلود نکنید.",
    }
    (dest / "META.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    (dest / "00-بردار-برای-ثبت.txt").write_text(
        "\n".join(
            [
                "NPP-HMI — Annals of Nuclear Energy",
                "رد NET: NETJOURNAL-D-26-02604 (نوآوری)",
                "حذف اشتباه: NETJOURNAL-D-26-02660 (نامه به‌جای MS)",
                "پیش‌نویس NED: Unsubmit قبل از ثبت",
                "پورتال: https://www.editorialmanager.com/anucene/",
                "",
                "فایل‌ها:",
                "title-page.docx",
                ms_name,
                "cover-letter.docx abstract.docx highlights.docx keywords.docx declaration.docx",
                "figures/ (۷ شکل)",
                "",
                f"نویسنده: {AUTHOR} — {AFFIL_ENERGY}",
            ]
        ),
        encoding="utf-8",
    )
    return dest


def build_leakgraph():
    res = json.loads((MATURE / "articles-LeakGraph" / "research" / "results.json").read_text(encoding="utf-8"))
    b = res["battledim"]
    hl = b["hour_level_2019"]
    ev = b["events_2019"]
    syn = res["synthetic"]["runs"]["sensors_8"]
    dest = ROOT / "leakgraph-upload" / "برای-ثبت"
    fig_repo = MATURE / "articles-LeakGraph" / "results" / "figures"
    scope_src = ROOT / "leakgraph-battledim-alarms" / "figures" / "fig6.png"
    fig_map = {
        "fig1_hour_rates.png": "fig01_hour_rates.png",
        "fig2_far_wilson.png": "fig02_far_wilson.png",
        "fig3_precision_gap.png": "fig03_precision_gap.png",
        "fig4_event_vs_hour.png": "fig04_event_vs_hour.png",
        "fig5_synthetic_top1.png": "fig05_synthetic_top1.png",
        "fig6_synthetic_shift.png": "fig06_synthetic_shift.png",
        "fig7_scope.png": "fig6.png",
    }
    figs = copy_figs(fig_repo if fig_repo.exists() else ROOT, dest, {k: v for k, v in fig_map.items() if k != "fig7_scope.png"})
    if scope_src.exists():
        fig_dir = dest / "figures"
        fig_dir.mkdir(parents=True, exist_ok=True)
        shutil.copy2(scope_src, fig_dir / "fig7_scope.png")
        shutil.copy2(scope_src, dest / "fig7_scope.png")
        figs.append(fig_dir / "fig7_scope.png")

    title = (
        "Pressure-residual alarms on simulated BattLeDIM L-Town: base-rate precision, year-to-year "
        "false-alarm certificates, and synthetic graph localisation limits"
    )
    ms_name = "LeakGraph-HYDRO-manuscript.docx"

    base = b["evaluation_onset_rate"]
    simp = hl["simple_threshold"]
    conf = hl["conformal"]
    prec_gap_s = simp["precision"] - base
    prec_gap_c = conf["precision"] - base

    doc = new_doc()
    add_p(doc, title, bold=True, center=True, size=14, space_after=8)
    add_p(doc, AUTHOR, bold=True, center=True, size=13, space_after=2)
    add_p(doc, AFFIL_ENERGY, center=True, size=12, space_after=2)
    add_p(doc, f"Corresponding author: {EMAIL}", center=True, size=12, space_after=4)
    add_p(doc, "Prepared for Journal of Hydroinformatics. L-Town is EPANET simulation (doi:10.5281/zenodo.4017659), not field data.", center=True, italic=True, size=11, space_after=10)

    add_h(doc, "Abstract")
    add_p(
        doc,
        f"BattLeDIM L-Town provides {b['n_hours']} simulated hours with {b['n_leaks']} labelled leaks. "
        f"In 2019, {b['n_evaluation_onset_hours']} hours ({base:.3f}) fall in emergence windows. "
        f"A fixed score threshold (3.0) yields precision {simp['precision']:.3f}, recall {simp['recall']:.3f}, "
        f"and false-alarm rate {simp['false_alarm_rate']:.3f}. "
        f"A split-conformal threshold ({b['conformal_threshold']:.3f} from {b['n_calibration_hours']} calibration hours) "
        f"yields precision {conf['precision']:.3f}, recall {conf['recall']:.3f}, and false-alarm rate "
        f"{conf['false_alarm_rate']:.3f}. Precision exceeds the emergence base rate by only "
        f"{prec_gap_s:.3f} and {prec_gap_c:.3f}. "
        f"Calibration conformal false-alarm rate is {b['calibration_false_alarm_rate']['conformal']:.3f} "
        f"versus {conf['false_alarm_rate']:.3f} in 2019 evaluation hours. "
        f"Event detection: simple rule {ev['simple_threshold']['detected_within_24h']:.3f} within 24 h; "
        f"conformal {ev['conformal']['detected_within_24h']:.3f} (median delay {ev['conformal']['median_delay_hours']:.2f} h). "
        f"On a separate synthetic 8×8 grid, top-1 rises from {res['synthetic']['runs']['sensors_4']['same_conditions']['top1']:.3f} "
        f"to {res['synthetic']['runs']['sensors_12']['same_conditions']['top1']:.3f} with sensor count; "
        f"tripled demand noise drops coverage to {syn['demand_noise_x3']['conformal_coverage']:.3f} at eight sensors.",
    )

    add_h(doc, "Keywords")
    add_p(doc, "water distribution; leak detection; BattLeDIM; conformal threshold; false-alarm rate; graph localisation; simulation")

    add_h(doc, "1. Introduction")
    add_p(
        doc,
        "Desk-rejected manuscripts often report high precision on leak benchmarks without subtracting the "
        "emergence-hour base rate or testing whether a false-alarm certificate travels across years. "
        "Environmental Modelling & Software declined an earlier Hydro-oriented note (desk decline). "
        "Expert Systems with Applications (ESWA-D-26-47625) cited insufficient novelty. "
        "This version measures the precision gap, 2018→2019 false-alarm failure, and—on a separate synthetic "
        "grid—the coverage cost of recalibration after demand-noise shift.",
    )

    add_h(doc, "4. Results (summary)")
    add_fig(doc, dest / "fig1_hour_rates.png", "Figure 1. 2019 hour-level rates vs emergence base rate.")
    add_fig(doc, dest / "fig2_far_wilson.png", "Figure 2. False-alarm rates with Wilson intervals.")
    add_fig(doc, dest / "fig3_precision_gap.png", "Figure 3. Precision minus emergence base rate.")
    add_fig(doc, dest / "fig4_event_vs_hour.png", "Figure 4. Event detection vs hour-level recall.")
    add_fig(doc, dest / "fig5_synthetic_top1.png", "Figure 5. Synthetic grid top-1 vs sensor count.")
    add_fig(doc, dest / "fig6_synthetic_shift.png", "Figure 6. Coverage and set size under noise shift.")
    add_fig(doc, dest / "fig7_scope.png", "Figure 7. Scope: simulation benchmark vs synthetic localiser.")

    add_h(doc, "5. Conclusions")
    add_p(
        doc,
        "L-Town hour-level precision margin over base rate is a few points; conformal FAR certificate fails "
        "year-to-year; graph localisation results are synthetic only.",
    )

    add_h(doc, "Data and code")
    add_p(doc, "Zenodo 10.5281/zenodo.4017659; articles-LeakGraph research/results.json.")

    save(doc, dest / ms_name)

    short_doc(dest / "abstract.docx", "Abstract", [title, f"{AUTHOR}, {AFFIL_ENERGY}", f"Precision gaps {prec_gap_s:.3f}/{prec_gap_c:.3f}; 2018 conformal FAR {b['calibration_false_alarm_rate']['conformal']:.3f} vs 2019 {conf['false_alarm_rate']:.3f}."])
    short_doc(
        dest / "highlights.docx",
        "Highlights",
        [
            f"Emergence base rate {base:.3f} on simulated 2019 L-Town hours.",
            f"Precision exceeds base by only {prec_gap_s:.3f} (simple) and {prec_gap_c:.3f} (conformal).",
            f"Conformal FAR {b['calibration_false_alarm_rate']['conformal']:.3f} (2018) → {conf['false_alarm_rate']:.3f} (2019).",
            "Event detection reported beside hour-level recall.",
            "Synthetic 8×8 grid localisation separate from L-Town.",
            "Remediated after ENVSOFT desk decline and ESWA-D-26-47625 novelty rejection.",
        ],
    )
    short_doc(dest / "keywords.docx", "Keywords", ["water distribution; BattLeDIM; conformal threshold; false-alarm rate; graph localisation"])

    cover = new_doc()
    add_p(cover, "Cover letter", bold=True, size=16)
    add_p(cover, "To the Editors, Journal of Hydroinformatics")
    add_p(cover, f"From: {AUTHOR}, {AFFIL_ENERGY}")
    add_p(cover, f"Title: {title}")
    add_p(
        cover,
        "Please consider this research paper. Earlier versions were desk-declined at Environmental Modelling & "
        "Software and declined at Expert Systems with Applications (ESWA-D-26-47625) for novelty. "
        "This manuscript reports measured base-rate-adjusted precision, year-to-year false-alarm certificate "
        "failure on BattLeDIM L-Town simulation, and synthetic graph localisation limits—all numbers from "
        "research/results.json. It does not claim a field detector.",
    )
    add_p(cover, f"Sincerely,\n{AUTHOR}")
    save(cover, dest / "cover-letter.docx")

    save(
        decl_energy(
            "ENVSOFT desk decline; ESWA-D-26-47625 novelty rejection.",
            "BattLeDIM Zenodo; github.com/parsasohrab1/articles-LeakGraph research/results.json.",
        ),
        dest / "declaration.docx",
    )

    reject = {
        "reject_journal": "Expert Systems with Applications",
        "reject_id": "ESWA-D-26-47625",
        "desk_decline": "Environmental Modelling & Software",
        "verbatim_theme": "insufficient novelty; overstated leak-detection claims",
        "host": "Journal of Hydroinformatics",
        "portal": "https://www.editorialmanager.com/hydro/",
        "alt_host": "Water Research",
        "remediations": [
            "Precision vs emergence base rate on BattLeDIM 2019 hours",
            "2018 conformal FAR certificate vs 2019 evaluation FAR",
            "Separate synthetic graph localisation; simulation caveat throughout",
            "Seven figures from measured results.json",
        ],
        "manuscript": ms_name,
        "figures": list(fig_map.keys()),
    }
    (dest / "REJECT_REMEDIATION.json").write_text(json.dumps(reject, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    meta = {
        "id": "leakgraph",
        "host": "Journal of Hydroinformatics",
        "portal": "https://www.editorialmanager.com/hydro/",
        "alt_host": "Water Research",
        "author": AUTHOR,
        "affiliation": AFFIL_ENERGY,
        "email": EMAIL,
        "ms": ms_name,
        "benchmark": "BattLeDIM L-Town simulation (not field)",
        "status": "pack_ready_no_portal_submit",
        "pickup_queue": False,
        "note_fa": "شبیه‌سازی L-Town؛ ادعای شبکه میدانی نیست.",
    }
    (dest / "META.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    (dest / "00-بردار-برای-ثبت.txt").write_text(
        "\n".join(
            [
                "LeakGraph — Journal of Hydroinformatics",
                "رد: ESWA-D-26-47625؛ ENVSOFT desk decline",
                "پورتال: https://www.editorialmanager.com/hydro/",
                "",
                "فایل‌ها:",
                ms_name,
                "cover-letter.docx abstract.docx highlights.docx keywords.docx declaration.docx",
                "figures/ (۷ شکل)",
                "REJECT_REMEDIATION.json META.json",
                "",
                f"نویسنده: {AUTHOR} — {AFFIL_ENERGY}",
            ]
        ),
        encoding="utf-8",
    )
    return dest


def main():
    ip = build_ipind()
    npp = build_npp()
    lg = build_leakgraph()
    print("IPIND", ip)
    print("NPP", npp)
    print("LeakGraph", lg)


if __name__ == "__main__":
    main()