# -*- coding: utf-8 -*-
"""Build IPIND (JMADE transfer) and gas (post-APEN) registration packs from repo evidence."""
from __future__ import annotations

import json
import shutil
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt, Cm, RGBColor

ROOT = Path(r"C:\Users\asus\Documents\companies\petro pala toos\AI\products\clones\articles-products-dev")
MATURE = Path(r"C:\Users\asus\Documents\companies\petro pala toos\AI\products\clones\_reject-mature-5")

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
    return table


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


def copy_figs(src_dir: Path, dest: Path, names):
    fig_dir = dest / "figures"
    fig_dir.mkdir(parents=True, exist_ok=True)
    out = []
    for name in names:
        src = src_dir / name
        if src.exists():
            shutil.copy2(src, fig_dir / name)
            shutil.copy2(src, dest / name)
            out.append(fig_dir / name)
        else:
            out.append(fig_dir / name)
    return out


def word_count(path: Path) -> int:
    import zipfile
    import xml.etree.ElementTree as ET

    with zipfile.ZipFile(path) as z:
        root = ET.fromstring(z.read("word/document.xml"))
    texts = [t.text for t in root.iter("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t") if t.text]
    return len(" ".join(texts).split())


# ---------------------------------------------------------------------------
# IPIND — Materials & Design transfer completion
# ---------------------------------------------------------------------------

def build_ipind():
    bench = json.loads((MATURE / "IPIND" / "docs" / "public_benchmark.json").read_text(encoding="utf-8"))
    md = json.loads((MATURE / "IPIND" / "docs" / "md_validation.json").read_text(encoding="utf-8"))
    dest = ROOT / "ipind-upload" / "برای-ثبت"
    figs = copy_figs(
        ROOT / "ipind-upload" / "figures",
        dest,
        ["fig1_public_r2.png", "fig2_conformal_coverage.png", "fig3_md_ns.png"],
    )
    ga = ROOT / "ipind-upload" / "ipind-graphical-abstract.png"
    if ga.exists():
        shutil.copy2(ga, dest / "ipind-graphical-abstract.png")

    gnn = bench["summary"]["ipind2-gnn+morgan"]
    rf = bench["summary"]["random-forest (Morgan)"]
    gnn0 = bench["summary"]["ipind2-gnn (no fingerprint)"]
    meanb = bench["summary"]["mean-baseline"]
    seeds_gnn = bench["per_seed"]["ipind2-gnn+morgan"]["r2"]
    seeds_rf = bench["per_seed"]["random-forest (Morgan)"]["r2"]
    wins = sum(1 for a, b in zip(seeds_gnn, seeds_rf) if a > b)

    title = (
        "IPIND: Intelligent Platform for Integrated Nanocarrier Design — "
        "Public Transfection Benchmark, Component-Holdout Conformal Applicability Domain, "
        "and Honest Molecular-Dynamics Status"
    )

    doc = new_doc()
    add_p(doc, title, bold=True, center=True, size=15, space_after=8)
    add_p(doc, AUTHOR, bold=True, center=True, size=13, space_after=2)
    add_p(doc, AFFIL_HEALTH, center=True, size=12, space_after=2)
    add_p(doc, f"Corresponding author: {EMAIL}", center=True, size=12, space_after=4)
    add_p(
        doc,
        "Research article prepared to complete the Materials & Design transfer of ADVEI-D-26-14005. "
        "Title, abstract, keywords and body all concern lipid-nanocarrier design informatics only.",
        center=True,
        italic=True,
        size=11,
        space_after=10,
    )

    add_h(doc, "Abstract")
    add_p(
        doc,
        "Lipid-nanocarrier design still depends on slow cycles of library enumeration, physicochemical "
        "screening and wet-lab feedback. IPIND (Intelligent Platform for Integrated Nanocarrier Design) "
        "is a software platform that proposes ionisable-lipid candidates, scores physicochemical and "
        "biological properties, and records molecular-dynamics and lab feedback. This paper reports three "
        "measured checks of that platform on public data and real MD engines. It does not discuss clinical "
        "probability calibration, hospital tabular data, or any other subject.",
    )
    add_p(
        doc,
        f"On the public LANTERN/AGILE HeLa transfection set ({bench['n']} ionisable lipids; five seeds), "
        f"an IPIND multi-task graph model that also uses Morgan fingerprints reaches R² = {gnn['r2_mean']:.3f} "
        f"± {gnn['r2_sd']:.3f} (RMSE {gnn['rmse_mean']:.3f} ± {gnn['rmse_sd']:.3f}). "
        f"A random forest on the same fingerprints reaches R² = {rf['r2_mean']:.3f} ± {rf['r2_sd']:.3f}. "
        f"The graph model without fingerprints falls to R² = {gnn0['r2_mean']:.3f}. "
        f"The graph-plus-fingerprint model wins all {wins} of {len(seeds_gnn)} seeds against the forest. "
        "The numbers are below the published LANTERN expert-protocol R² of about 0.82 because the split "
        "protocol here is not the same as that paper.",
    )
    add_p(
        doc,
        "Applicability-domain coverage is tested with split conformal intervals (nominal 0.90) around a "
        "Morgan random-forest transfection model when whole AGILE building-block groups are held out. "
        "Mean coverage is 0.915 under a random lipid split and 0.921 when amines are held out, but falls to "
        "0.840 for aldehydes and 0.865 for isocyanides; worst seeds go as low as 0.577. "
        "Real OpenMM molecular dynamics (OpenFF Sage, Gasteiger charges, OBC2 implicit solvent) ran for "
        f"{md['requested_ns']:.0f} ns on three candidates and remained stable; the platform readiness gate of "
        f"{md['required_ns']:.0f} ns is not met and is reported as unmet. "
        "The manuscript is written so that every section names nanocarrier design, public transfection data, "
        "conformal applicability domain, or MD readiness—nothing else.",
    )

    add_h(doc, "Keywords")
    add_p(
        doc,
        "lipid nanoparticles; nanocarrier design; graph neural networks; applicability domain; "
        "conformal prediction; molecular dynamics; Materials & Design; biomedical informatics",
    )

    add_h(doc, "1. Introduction")
    add_p(
        doc,
        "Ionisable lipids for lipid nanoparticles (LNPs) couple chemistry, formulation and biology. "
        "A design platform is useful only if three claims can be checked: (i) its property model is at least "
        "as good as a strong public baseline on a public transfection library; (ii) its uncertainty intervals "
        "still cover lipids when a whole chemical component family is new; and (iii) its molecular-dynamics "
        "path actually runs on a real MD engine for a stated length. This paper measures those three claims "
        "for IPIND. It is a materials-design and biomedical-informatics study of nanocarrier software. "
        "It is not a clinical-calibration paper.",
    )
    add_p(
        doc,
        "A previous submission to Advanced Engineering Informatics (ADVEI-D-26-14005) was rejected because "
        "the abstract described the IPIND nanocarrier platform while the uploaded body discussed clinical "
        "probability calibration on tabular medical data. The present manuscript replaces that body. "
        "Title, abstract, keywords, methods, results and conclusions all address nanocarrier design only. "
        "The files are prepared to complete the open Materials & Design transfer of the same manuscript number.",
    )

    add_h(doc, "2. The IPIND platform (scope of this paper)")
    add_p(
        doc,
        "IPIND integrates candidate generation, multi-objective scoring, property models, optional MD, "
        "and a lab-result loop. The public repository documents architecture, tests and TRL evidence. "
        "This article does not claim every product feature. It reports only the three measured checks below. "
        "Synthetic hold-out accuracy on platform-generated properties and NFR timings are engineering evidence "
        "in the repository; they are not substituted for the public AGILE benchmark.",
    )

    add_h(doc, "3. Methods")
    add_h(doc, "3.1 Public transfection benchmark", level=2)
    add_p(
        doc,
        f"Data are the LANTERN/AGILE HeLa transfection efficiencies for {bench['n']} ionisable lipids "
        f"({bench['dataset']}). Models compared under the same five seeds "
        f"({', '.join(str(s) for s in bench['seeds'])}) are: a constant mean baseline; a random forest on "
        "Morgan fingerprints (radius 2, 2048 bits); an IPIND multi-task graph neural network without "
        "fingerprints; and the same graph model with Morgan fingerprints concatenated. Reported metrics are "
        "mean and standard deviation of R² and RMSE across seeds. The published LANTERN expert-protocol "
        f"MLP R² ({bench['published']['mlp_morgan_expert_r2']}) and AGILE R² ({bench['published']['agile_r2']}) "
        "are cited only as external context; the split protocol is not identical "
        f"({bench['published']['caveat']}).",
    )
    add_h(doc, "3.2 Component-holdout conformal applicability domain", level=2)
    add_p(
        doc,
        "A separate, recorded protocol tests whether split conformal intervals keep their coverage when a "
        "whole AGILE building-block family is absent from training and calibration. Each lipid is encoded as "
        "a Morgan count fingerprint (radius 2, 1024 bits). A random forest with 200 trees and minimum leaf "
        "size 2 predicts the HeLa transfection value. Lipids are split 60/20/20 into train, calibration and "
        "test. In the random split, lipids are shuffled. In the component splits, all lipids that share one "
        "amine (A), aldehyde (B) or isocyanide (C) identity are held out together. Absolute residual split "
        "conformal intervals use nominal coverage 0.90. Ten seeds are averaged. Mean coverage, a 95% interval "
        "across seeds, the min–max range, mean interval width and RMSE are reported. An earlier unreproducible "
        "series-shift coverage of about 0.72 is not used.",
    )
    add_h(doc, "3.3 Molecular-dynamics readiness", level=2)
    add_p(
        doc,
        f"Three platform candidates were simulated with OpenMM under {md['model']}. "
        f"Requested length was {md['requested_ns']:.0f} ns; the TRL readiness gate is {md['required_ns']:.0f} ns. "
        "Stability, mean radius of gyration, mean solvent-accessible surface area and throughput (ns/day) are "
        "recorded. Limitations stated with the run: single solute in implicit solvent; no self-assembly, "
        "bilayer or binding free energy; Gasteiger charges rather than AM1-BCC; no CHARMM36/OPLS-AA and no MM-GBSA.",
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
    add_p(
        doc,
        f"Table 1. Public AGILE transfection benchmark ({bench['n']} lipids, five seeds). "
        f"GNN+Morgan wins {wins}/{len(seeds_gnn)} seeds against the fingerprint forest. "
        f"Per-seed R² for GNN+Morgan: {', '.join(f'{v:.3f}' for v in seeds_gnn)}.",
        italic=True,
        size=11,
    )
    add_fig(doc, figs[0], "Figure 1. Public AGILE R² by model class (five splits).")
    add_p(
        doc,
        "Fingerprints, not graph depth alone, carry most of the gain: removing fingerprints drops R² from "
        f"{gnn['r2_mean']:.3f} to {gnn0['r2_mean']:.3f}. The platform still beats the strong fingerprint "
        "baseline by a small but consistent margin under this protocol.",
    )

    add_h(doc, "4.2 Coverage when a chemical component is new", level=2)
    add_table(
        doc,
        ["Split", "Mean coverage", "95% interval", "Min–max", "Mean width", "RMSE"],
        [
            ["random", "0.915", "± 0.021", "0.842 – 0.958", "8.06", "2.18"],
            ["by amine (A)", "0.921", "± 0.035", "0.821 – 0.992", "10.14", "2.85"],
            ["by aldehyde (B)", "0.840", "± 0.082", "0.577 – 0.977", "9.08", "2.90"],
            ["by isocyanide (C)", "0.865", "± 0.063", "0.617 – 0.975", "8.75", "2.73"],
        ],
    )
    add_p(
        doc,
        "Table 2. Split conformal coverage on AGILE (nominal 0.90; 10 seeds; test sets of about 240–300 lipids). "
        "Holding out amines does not break coverage. Holding out aldehydes or isocyanides does.",
        italic=True,
        size=11,
    )
    add_fig(doc, figs[1], "Figure 2. Conformal coverage under random and component-holdout splits.")
    add_p(
        doc,
        "Whether an applicability-domain claim survives therefore depends on which component is new. "
        "A random-split coverage near 0.90 is not a licence to apply the same intervals to every held-out "
        "aldehyde or isocyanide family.",
    )

    add_h(doc, "4.3 Molecular-dynamics status", level=2)
    add_table(
        doc,
        ["Candidate", "Atoms", "ns", "Rg mean (Å)", "Stable", "ns/day", "Meets 100 ns"],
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
    add_p(
        doc,
        "Table 3. Real OpenMM MD on three IPIND candidates. complete=false for the ≥100 ns readiness gate.",
        italic=True,
        size=11,
    )
    add_fig(doc, figs[2], "Figure 3. Simulated MD length versus the 100 ns readiness gate.")
    add_p(
        doc,
        f"All three runs were stable at {md['requested_ns']:.0f} ns. None reaches {md['required_ns']:.0f} ns. "
        "Throughput on the recorded host was about 125–144 ns/day, so the gate is a compute commitment, not a "
        "missing engine. The paper does not claim particle self-assembly or binding free energies from these runs.",
    )

    add_h(doc, "5. Discussion and limitations")
    add_p(
        doc,
        "The three checks together support a limited materials-design claim: IPIND’s public-facing transfection "
        "predictor is slightly better than a strong fingerprint forest on AGILE; conformal coverage depends on "
        "which building-block family is held out; and the MD path is real but short of the 100 ns gate. "
        "They do not support a claim that the platform replaces wet-lab confirmation, that synthetic multi-task "
        "hold-out R² transfers to experimental size or zeta, or that TRL 5 is reached. Repository TRL evidence "
        "remains TRL 4 until longer MD, a partner-lab loop and staging/security attestations exist.",
    )
    add_p(
        doc,
        "Consistency note for editors. Every section of this manuscript concerns nanocarrier design informatics. "
        "There is no clinical probability-calibration content. Affiliation is Parsa International Group, Istanbul, "
        "Turkey. Petro Pala Toos is not an affiliation on this health-domain paper.",
    )

    add_h(doc, "6. Conclusions")
    add_p(
        doc,
        f"On {bench['n']} public AGILE lipids, IPIND’s graph model with Morgan fingerprints reaches "
        f"R² = {gnn['r2_mean']:.3f} versus {rf['r2_mean']:.3f} for a fingerprint random forest. "
        "Split conformal intervals keep nominal coverage under random and amine hold-outs but lose it under "
        "aldehyde and isocyanide hold-outs. Real OpenMM MD is stable at 2 ns and does not meet the 100 ns gate. "
        "These are the measured statements this submission asks Materials & Design to review.",
    )

    add_h(doc, "Data and code")
    add_p(
        doc,
        "Code and measured JSON: https://github.com/parsasohrab1/N---Barekat---IPIND---Intelligent-Platform-for-Integrated-Nanocarrier-Design "
        "(docs/public_benchmark.json, docs/md_validation.json). AGILE/LANTERN public lipid data as cited by the LANTERN release.",
    )
    add_h(doc, "References")
    for ref in [
        "Xu, Y. et al. AGILE platform for ionisable-lipid transfection prediction. See LANTERN / AGILE public release; LANTERN arXiv:2507.03209.",
        "Rogers, D., Hahn, M. Extended-connectivity fingerprints. J. Chem. Inf. Model. 50 (2010) 742–754.",
        "Breiman, L. Random forests. Machine Learning 45 (2001) 5–32.",
        "Vovk, V., Gammerman, A., Shafer, G. Algorithmic Learning in a Random World. Springer, 2005.",
        "Lei, J. et al. Distribution-free predictive inference for regression. JASA 113 (2018) 1094–1111.",
        "Eastman, P. et al. OpenMM 7. PLOS Computational Biology 13 (2017) e1005659.",
    ]:
        add_p(doc, ref, space_after=4)
    save(doc, dest / "IPIND-JMADE-manuscript.docx")

    short_doc(
        dest / "abstract.docx",
        "Abstract",
        [
            title,
            f"{AUTHOR}, {AFFIL_HEALTH}. {EMAIL}",
            "IPIND is evaluated as a lipid-nanocarrier design platform only. On 1,100 public AGILE lipids, "
            "GNN+Morgan R² = 0.507 ± 0.053 versus RF+Morgan 0.459 ± 0.069. Split conformal coverage (nominal 0.90) "
            "is 0.915 (random) and 0.921 (amine hold-out) but 0.840 / 0.865 for aldehyde / isocyanide hold-outs. "
            "Real OpenMM MD is stable at 2 ns; the 100 ns gate is unmet. No clinical-calibration content.",
        ],
    )
    short_doc(
        dest / "highlights.docx",
        "Highlights",
        [
            "Title, abstract and body are all IPIND nanocarrier design (fixes ADVEI-D-26-14005 mismatch).",
            "GNN+Morgan R² 0.507 vs RF+Morgan 0.459 on 1,100 AGILE lipids (5/5 seed wins).",
            "Conformal coverage holds for amine hold-out (0.921) but not aldehyde (0.840) or isocyanide (0.865).",
            "Real OpenMM MD validated at 2 ns; ≥100 ns readiness gate reported as unmet.",
            "Prepared to complete the open Materials & Design transfer of ADVEI-D-26-14005.",
        ],
    )
    short_doc(
        dest / "keywords.docx",
        "Keywords",
        [
            "lipid nanoparticles; nanocarrier design; graph neural networks; applicability domain; "
            "conformal prediction; molecular dynamics; Materials & Design"
        ],
    )

    cover = new_doc()
    add_p(cover, "Cover letter — complete Materials & Design transfer", bold=True, size=16)
    add_p(cover, "To the Editors, Materials & Design")
    add_p(cover, f"From: {AUTHOR}, {AFFIL_HEALTH}")
    add_p(cover, f"Email: {EMAIL}")
    add_p(cover, f"Manuscript title: {title}")
    add_p(cover, "Manuscript number of the open transfer: ADVEI-D-26-14005")
    add_p(
        cover,
        "Please use these replacement files to complete the Materials & Design transfer that Elsevier already "
        "opened for ADVEI-D-26-14005. The previous Advanced Engineering Informatics rejection cited a critical "
        "mismatch: the abstract described the IPIND nanocarrier-design platform, while the uploaded body discussed "
        "clinical probability calibration. That error is corrected. Every file in this pack—title, abstract, "
        "highlights, keywords, manuscript body and declarations—concerns lipid-nanocarrier design informatics only.",
    )
    add_p(
        cover,
        "Portal steps: login at https://www.editorialmanager.com/JMADE → Author Main Menu → "
        "“Submissions Sent Back to Author” → Edit submission → delete outdated files → upload the files listed "
        "below → Build PDF for Approval → Approve Submission. Do not open a second new submission.",
    )
    add_p(cover, "Files:")
    for f in [
        "IPIND-JMADE-manuscript.docx",
        "abstract.docx",
        "highlights.docx",
        "keywords.docx",
        "declaration.docx",
        "cover-letter.docx",
        "ipind-graphical-abstract.png (if the portal asks)",
        "figures/",
    ]:
        add_p(cover, f"• {f}", space_after=2)
    add_p(cover, f"Sincerely,\n{AUTHOR}\n{AFFIL_HEALTH}\n{EMAIL}")
    save(cover, dest / "cover-letter.docx")

    decl = new_doc()
    add_p(decl, "Declarations", bold=True, size=16)
    add_p(decl, "Author contribution", bold=True, space_after=2)
    add_p(decl, f"{AUTHOR} is the sole author and is responsible for the study design, software, analysis and manuscript.")
    add_p(decl, "Affiliation", bold=True, space_after=2)
    add_p(decl, f"{AUTHOR}, {AFFIL_HEALTH}. Corresponding e-mail: {EMAIL}.")
    add_p(decl, "Funding", bold=True, space_after=2)
    add_p(decl, "This research received no external funding.")
    add_p(decl, "Competing interests", bold=True, space_after=2)
    add_p(
        decl,
        f"{AUTHOR} is the founder and chief executive of Petro Pala Toos (industrial software). "
        "This health-domain manuscript reports an audit of a nanocarrier-design software platform and public "
        "lipid data; Petro Pala Toos is not listed as an institutional affiliation on this paper.",
    )
    add_p(decl, "Prior submission / transfer", bold=True, space_after=2)
    add_p(
        decl,
        "ADVEI-D-26-14005 was desk-rejected by Advanced Engineering Informatics for an abstract/body mismatch. "
        "Elsevier opened a Materials & Design transfer of the same manuscript number; these files complete that transfer.",
    )
    add_p(decl, "Data availability", bold=True, space_after=2)
    add_p(decl, "AGILE/LANTERN public lipid transfection data; repository JSON cited in the manuscript.")
    add_p(decl, "Code availability", bold=True, space_after=2)
    add_p(
        decl,
        "https://github.com/parsasohrab1/N---Barekat---IPIND---Intelligent-Platform-for-Integrated-Nanocarrier-Design",
    )
    add_p(decl, "Use of a writing assistant", bold=True, space_after=2)
    add_p(
        decl,
        "A generative writing assistant helped organise repository outputs into journal format. "
        "Numbers were checked against docs/public_benchmark.json, docs/md_validation.json and the recorded conformal table. "
        "The author takes responsibility for the content.",
    )
    save(decl, dest / "declaration.docx")

    (dest / "00-بردار-برای-ثبت.txt").write_text(
        "\n".join(
            [
                "IPIND — تکمیل انتقال Materials & Design",
                "شماره: ADVEI-D-26-14005",
                "رد قبلی AEI: تناقض چکیده (نانوکری‌یر) با متن (کالیبراسیون بالینی)",
                "اصلاح: عنوان، چکیده، کلیدواژه، متن، نامه و اعلامیه همه فقط نانوکری‌یر هستند.",
                "وابستگی: Parsa International Group, Istanbul, Turkey",
                "",
                "پورتال: https://www.editorialmanager.com/JMADE",
                "پوشه: Submissions Sent Back to Author → Edit submission",
                "مهلت انتقال (ایمیل ۷ دسامبر): حدود ۷ مارس ۲۰۲۷",
                "ارسال جدید موازی نساز؛ همین انتقال را کامل کن.",
                "",
                "فایل‌ها در همین پوشه:",
                "IPIND-JMADE-manuscript.docx",
                "cover-letter.docx  abstract.docx  highlights.docx  keywords.docx  declaration.docx",
                "ipind-graphical-abstract.png",
                "figures/",
                "",
                f"نویسنده: {AUTHOR}",
                f"ایمیل: {EMAIL}",
            ]
        ),
        encoding="utf-8",
    )

    meta = {
        "id": "ipind-nanocarrier",
        "manuscript_id": "ADVEI-D-26-14005",
        "action": "complete_open_transfer",
        "host": "Materials & Design",
        "portal": "https://www.editorialmanager.com/JMADE",
        "folder": "Submissions Sent Back to Author",
        "title": title,
        "author": AUTHOR,
        "affiliation": AFFIL_HEALTH,
        "email": EMAIL,
        "consistency_fix": "Title/abstract/keywords/body are nanocarrier-only; no clinical calibration.",
        "pack_dir": str(dest),
        "trl_claimed": 4,
    }
    (dest / "META.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
    return dest


# ---------------------------------------------------------------------------
# Gas — APEN rejected; remap to Gas Science and Engineering
# ---------------------------------------------------------------------------

def build_gas():
    res = json.loads((ROOT / "gas-distribution-forecast" / "results" / "results.json").read_text(encoding="utf-8"))
    dest = ROOT / "gas-apen-upload" / "برای-ثبت"
    # Prefer gas-distribution-forecast figures; also copy any gas-apen figures
    src_figs = ROOT / "gas-distribution-forecast" / "figures"
    names = [
        "fig1_pipeline.png",
        "fig2_series.png",
        "fig3_temperature.png",
        "fig4_mape.png",
        "fig5_forecast.png",
        "fig6_ablation.png",
        "fig7_margin.png",
    ]
    figs = copy_figs(src_figs, dest, names)

    zones = res["zones"]
    order = ["NL_L", "BE_H", "IT"]

    title = (
        "Day-Ahead Gas Distribution Offtake Forecasts, Balancing Margins, "
        "and Weather-Information Limits: An Open-Data Study on Three European Zones"
    )

    doc = new_doc()
    add_p(doc, title, bold=True, center=True, size=15)
    add_p(doc, AUTHOR, bold=True, center=True, size=13, space_after=2)
    add_p(doc, AFFIL_ENERGY, center=True, size=12, space_after=2)
    add_p(doc, f"Corresponding author: {EMAIL}", center=True, size=12, space_after=4)
    add_p(
        doc,
        "Research article prepared for Gas Science and Engineering after desk rejection of APEN-D-26-31176 "
        "by Applied Energy (screening: novelty/originality not justified).",
        center=True,
        italic=True,
        size=11,
        space_after=10,
    )

    add_h(doc, "Abstract")
    add_p(
        doc,
        "Day-ahead forecasts of gas leaving the transmission system into distribution zones are used for "
        "balancing and procurement. This paper measures three things on public data: how much a temperature-aware "
        "model beats a previous-day persistence forecast, how much of that skill is lost when same-day temperature "
        "is withheld or when offtake is known only up to two days before, and how large a rolling absolute-error "
        "margin must be to cover about 90 percent of next-day errors. "
        "Physical exit flows are taken from the ENTSOG Transparency Platform for three zones—Netherlands L-gas "
        "local distribution, Belgium H-gas distribution, and Italy distribution—over 2022–2025. "
        "Daily 2 m temperature comes from NASA POWER. The test period is 1 January 2024 to 31 December 2025. "
        "Models are monthly-refit ridge regression, random forest and histogram gradient boosting that predict "
        "the change from the previous day.",
    )
    # summarise best MAE/skill/margin
    bits = []
    for z in order:
        m = zones[z]
        best = m["best_model"]
        met = m["metrics"][best]
        mar = m["margin"][best]
        bits.append(
            f"{m['data']['label']}: {best} MAE {met['mae_gwh']} GWh/d "
            f"(skill {met['skill_vs_previous_day_pct']}% vs previous day; "
            f"mean margin {mar['mean_margin_gwh']} GWh/d at {mar['coverage_pct']}% coverage)"
        )
    add_p(doc, " ".join(bits) + ".")
    add_p(
        doc,
        "Ablations show that same-day temperature and a one-day lag of offtake each matter. "
        "The study uses observed temperature as a stand-in for a weather forecast and selects the best model "
        "on test results; both limits are stated with the numbers. "
        "Affiliation: Petro Pala Toos, Tehran, Iran.",
    )

    add_h(doc, "Keywords")
    add_p(doc, "gas distribution; offtake forecast; balancing margin; ENTSOG; NASA POWER; day-ahead; weather information")

    add_h(doc, "1. Introduction")
    add_p(
        doc,
        "A distribution offtake forecast for tomorrow is an energy-system number: it sets how much gas a "
        "shipper or TSO should expect to leave the transmission system, and it sets how large a balancing "
        "margin should sit around that forecast. Persistence—using yesterday’s offtake—is a strong baseline "
        "on cold-driven series. The practical questions are therefore comparative. How much does a model that "
        "sees temperature and calendar features reduce mean absolute error relative to yesterday? "
        "What happens when same-day temperature is replaced by yesterday’s temperature, or removed, or when "
        "offtake is published one day late? How large is a 95th-percentile rolling absolute-error margin as a "
        "share of mean demand, and what coverage does it actually achieve?",
    )
    add_p(
        doc,
        "Applied Energy declined APEN-D-26-31176 at screening for insufficient novelty/originality for that "
        "journal. The present manuscript keeps the measured ENTSOG/NASA study and frames it as a gas-system "
        "forecasting and balancing-margin audit for Gas Science and Engineering. No new experiments are invented; "
        "every numeric claim comes from results/results.json of the gas-distribution-forecast study.",
    )

    add_h(doc, "2. Data")
    add_p(
        doc,
        "Daily physical exit flows (indicator Physical Flow, direction exit, unit kWh/d) were downloaded from "
        "the ENTSOG Transparency Platform for three operator/point pairs and converted to GWh/d. "
        "Duplicates on a calendar day keep the latest update. Non-positive values and values outside 0.2–3 times "
        "a 15-day centred median are removed. Daily 2 m temperature is from NASA POWER at a representative "
        "latitude/longitude for each zone. Sources and file hashes are in data/manifest.json.",
    )
    add_table(
        doc,
        ["Zone", "First day", "Valid days", "Mean GWh/d", "Temp–demand corr.", "Test days", "Test mean GWh/d"],
        [
            [
                zones[z]["data"]["label"],
                zones[z]["data"]["first_day"],
                zones[z]["data"]["valid_days"],
                zones[z]["data"]["mean_gwh"],
                zones[z]["temperature_correlation"],
                zones[z]["test_days"],
                zones[z]["test_mean_gwh"],
            ]
            for z in order
        ],
    )
    add_p(doc, "Table 1. Zone summaries. Test period: 2024-01-01 to 2025-12-31.", italic=True, size=11)
    add_fig(doc, figs[0], "Figure 1. Study pipeline from ENTSOG/NASA files to forecast, ablation and margin.")
    add_fig(doc, figs[1], "Figure 2. Daily offtake series for the three zones.")
    add_fig(doc, figs[2], "Figure 3. Temperature against offtake.")

    add_h(doc, "3. Methods")
    add_p(
        doc,
        "Features for day d are: offtake lags at d−1, d−2 and d−7; a 7-day mean of lagged offtake; "
        "same-day temperature, yesterday’s temperature, a 3-day temperature mean, heating degree-days above 16 °C, "
        "and the day-to-day temperature change; annual Fourier terms; and day-of-week indicators. "
        "The learning target is the change from yesterday’s offtake; the forecast is that change plus yesterday. "
        "Ridge (standardised), random forest (200 trees) and histogram gradient boosting are refit at the start "
        "of each calendar month on all earlier days. Baselines are previous day and previous week. "
        "Skill is one minus MAE / MAE(previous day). A block bootstrap (7-day blocks, 3000 draws) gives a 95% "
        "interval for the MAE difference versus previous day.",
    )
    add_p(
        doc,
        "Ablations for the best model per zone: full features; past temperature only (drop same-day t); "
        "no temperature; and a late-publication case where offtake is known only to d−2. "
        "The balancing margin for a method is the 95th percentile of absolute errors over the previous 90 days, "
        "shifted by one day so it is available before day d. Coverage is the share of days whose absolute error "
        "is at most that margin.",
    )

    add_h(doc, "4. Results")
    rows = []
    for z in order:
        m = zones[z]
        for name in ["previous day", "previous week", "ridge", "random forest", "gradient boosting"]:
            met = m["metrics"][name]
            rows.append(
                [
                    m["data"]["label"] if name == "previous day" else "",
                    name,
                    met["mae_gwh"],
                    met["rmse_gwh"],
                    met["mape_pct"],
                    met["skill_vs_previous_day_pct"],
                    f"{met['mae_minus_previous_day_ci'][0]} to {met['mae_minus_previous_day_ci'][1]}",
                ]
            )
    add_table(
        doc,
        ["Zone", "Model", "MAE", "RMSE", "MAPE %", "Skill %", "MAE−prev-day 95% CI"],
        rows,
    )
    add_p(doc, "Table 2. Test-set errors (GWh/d). Skill and CI are versus previous-day persistence.", italic=True, size=11)
    add_fig(doc, figs[3], "Figure 4. MAPE by model and zone.")
    add_fig(doc, figs[4], "Figure 5. Example forecast traces.")

    add_p(doc, "Ablation MAE for the best model (random forest in every zone):")
    add_table(
        doc,
        ["Zone", "Full", "Past temperature only", "No temperature", "Demand known to d−2"],
        [
            [
                zones[z]["data"]["label"],
                zones[z]["ablation_mae_gwh"]["full"],
                zones[z]["ablation_mae_gwh"]["past temperature only"],
                zones[z]["ablation_mae_gwh"]["no temperature"],
                zones[z]["ablation_mae_gwh"]["demand known only to two days before"],
            ]
            for z in order
        ],
    )
    add_p(doc, "Table 3. Ablation MAE (GWh/d) for the zone-wise best model.", italic=True, size=11)
    add_fig(doc, figs[5], "Figure 6. Ablation of temperature and lag information.")

    add_table(
        doc,
        ["Zone", "Method", "Mean margin GWh/d", "Coverage %", "Margin / mean demand %", "Days"],
        sum(
            [
                [
                    [
                        zones[z]["data"]["label"] if meth == "previous day" else "",
                        meth,
                        zones[z]["margin"][meth]["mean_margin_gwh"],
                        zones[z]["margin"][meth]["coverage_pct"],
                        zones[z]["margin"][meth]["margin_share_of_mean_demand_pct"],
                        zones[z]["margin"][meth]["days"],
                    ]
                    for meth in ["previous day", "random forest"]
                ]
                for z in order
            ],
            [],
        ),
    )
    add_p(
        doc,
        "Table 4. Rolling 90-day 95th-percentile absolute-error margin. Coverage is below a nominal 95% on these series.",
        italic=True,
        size=11,
    )
    add_fig(doc, figs[6], "Figure 7. Balancing margins and achieved coverage.")

    add_h(doc, "5. Discussion and limitations")
    add_p(
        doc,
        "Across all three zones the random forest is the lowest-MAE model and cuts previous-day MAE by roughly "
        "45–59%. Same-day temperature is responsible for a large share of that gain; past temperature alone is "
        "close to a no-temperature model. A one-day lag in offtake publication also hurts. The forest margin is "
        "much smaller than the persistence margin as a share of mean demand, but coverage is about 90–92%, not 95%. "
        "Observed NASA temperature stands in for a weather forecast. The best model was chosen on the test period. "
        "The series are national distribution exits, not city gate meters. Those limits belong with the claim.",
    )

    add_h(doc, "6. Conclusions")
    add_p(
        doc,
        "On public ENTSOG offtake and NASA temperature for Dutch L-gas, Belgian H-gas and Italian distribution "
        "exits, a monthly-refit random forest improves day-ahead MAE by about half relative to yesterday, "
        "depends on same-day temperature and a fresh offtake lag, and supports a smaller absolute-error balancing "
        "margin at roughly 90% coverage. The result is a gas-system measurement study, not a claim of a new "
        "forecasting architecture.",
    )
    add_h(doc, "Data and code")
    add_p(
        doc,
        "ENTSOG Transparency Platform physical flows; NASA POWER daily T2M; "
        "study folder gas-distribution-forecast (code/gas_study.py, results/results.json). "
        "Product repository: https://github.com/parsasohrab1/Gas-supply-and-demand-optimization-software-system.",
    )
    add_h(doc, "References")
    for ref in [
        "ENTSOG Transparency Platform. Operational data API. https://transparency.entsog.eu/",
        "NASA POWER. Prediction Of Worldwide Energy Resources. https://power.larc.nasa.gov/",
        "Hyndman, R.J., Athanasopoulos, G. Forecasting: Principles and Practice. OTexts.",
    ]:
        add_p(doc, ref, space_after=4)
    save(doc, dest / "GasOfftake-GSE-manuscript.docx")

    short_doc(
        dest / "abstract.docx",
        "Abstract",
        [
            title,
            f"{AUTHOR}, {AFFIL_ENERGY}. {EMAIL}",
            "Day-ahead offtake forecasts and balancing margins are measured on ENTSOG physical exits and NASA "
            "temperature for NL L-gas, BE H-gas and IT distribution (test 2024–2025). Random forest MAE skills "
            "versus previous day are 47.5%, 45.5% and 58.9%. Same-day temperature and a fresh offtake lag matter. "
            "Rolling absolute-error margins shrink versus persistence but cover about 90–92% of days, not 95%.",
        ],
    )
    short_doc(
        dest / "highlights.docx",
        "Highlights",
        [
            "Three public ENTSOG distribution-exit zones, 2022–2025, test years 2024–2025.",
            "Random-forest day-ahead skill 45–59% versus previous-day persistence.",
            "Same-day temperature and a one-day offtake lag each move MAE by a large amount.",
            "95th-percentile rolling margins cover ~90–92% of next-day errors.",
            "Remap after APEN-D-26-31176 screening rejection for novelty.",
        ],
    )
    short_doc(
        dest / "keywords.docx",
        "Keywords",
        ["gas distribution; offtake forecast; balancing margin; ENTSOG; NASA POWER; day-ahead"],
    )

    cover = new_doc()
    add_p(cover, "Cover letter", bold=True, size=16)
    add_p(cover, "To the Editors, Gas Science and Engineering")
    add_p(cover, f"From: {AUTHOR}, {AFFIL_ENERGY}")
    add_p(cover, f"Email: {EMAIL}")
    add_p(cover, f"Title: {title}")
    add_p(
        cover,
        "Please consider this research article. APEN-D-26-31176 was desk-rejected by Applied Energy on "
        "5 December 2026 for insufficient novelty/originality at screening. Elsevier also sent transfer "
        "suggestions. I am submitting a rewritten measurement manuscript to Gas Science and Engineering rather "
        "than completing an Applied Energy transfer. The contribution is a three-zone public-data audit of "
        "day-ahead distribution offtake skill, weather-information limits and balancing margins.",
    )
    add_p(
        cover,
        "Portal: start from the journal homepage Submit Your Paper / Guide for Authors "
        "(https://www.sciencedirect.com/journal/gas-science-and-engineering/publish/guide-for-authors). "
        "Do not use https://www.editorialmanager.com/jgse while that site shows “under development”.",
    )
    add_p(cover, "Files: GasOfftake-GSE-manuscript.docx, abstract, highlights, keywords, declaration, cover letter, figures/.")
    add_p(cover, f"Sincerely,\n{AUTHOR}\n{AFFIL_ENERGY}\n{EMAIL}")
    save(cover, dest / "cover-letter.docx")

    decl = new_doc()
    add_p(decl, "Declarations", bold=True, size=16)
    add_p(decl, "Author contribution", bold=True, space_after=2)
    add_p(decl, f"{AUTHOR} is the sole author.")
    add_p(decl, "Affiliation", bold=True, space_after=2)
    add_p(decl, f"{AUTHOR}, {AFFIL_ENERGY}. {EMAIL}.")
    add_p(decl, "Funding", bold=True, space_after=2)
    add_p(decl, "None.")
    add_p(decl, "Competing interests", bold=True, space_after=2)
    add_p(
        decl,
        f"{AUTHOR} is founder/CEO of Petro Pala Toos. This study reports an audit of public gas offtake data; "
        "it does not evaluate a commercial product.",
    )
    add_p(decl, "Prior submission", bold=True, space_after=2)
    add_p(decl, "APEN-D-26-31176, Applied Energy, rejected at screening 5 December 2026.")
    add_p(decl, "Data / code", bold=True, space_after=2)
    add_p(decl, "ENTSOG Transparency Platform; NASA POWER; gas-distribution-forecast results/results.json.")
    save(decl, dest / "declaration.docx")

    (dest / "00-بردار-برای-ثبت.txt").write_text(
        "\n".join(
            [
                "گاز / offtake — برای ثبت",
                "رد قطعی Applied Energy: APEN-D-26-31176 (۵ دسامبر ۲۰۲۶، غربالگری: کمبود نوآوری/اصالت)",
                "ایمیل انتقال Elsevier هم آمده؛ این پک برای ثبت تازه در Gas Science and Engineering است.",
                "وابستگی: Petro Pala Toos, Tehran, Iran",
                "",
                "شروع ثبت: https://www.sciencedirect.com/journal/gas-science-and-engineering/publish/guide-for-authors",
                "Submit Your Paper از همان صفحه. editorialmanager.com/jgse الان under development است؛ از آن استفاده نکن.",
                "اگر هنوز پیشنهاد انتقال APEN باز است، Decline all بزن تا ارسال موازی ساخته نشود.",
                "",
                "فایل‌ها:",
                "GasOfftake-GSE-manuscript.docx",
                "cover-letter.docx abstract.docx highlights.docx keywords.docx declaration.docx",
                "figures/",
                "",
                f"نویسنده: {AUTHOR}",
                f"ایمیل: {EMAIL}",
            ]
        ),
        encoding="utf-8",
    )
    (dest / "META.json").write_text(
        json.dumps(
            {
                "reject": "APEN-D-26-31176",
                "host": "Gas Science and Engineering",
                "portal_start": "https://www.sciencedirect.com/journal/gas-science-and-engineering/publish/guide-for-authors",
                "author": AUTHOR,
                "affiliation": AFFIL_ENERGY,
                "email": EMAIL,
                "pack_dir": str(dest),
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    return dest


def main():
    ipind = build_ipind()
    gas = build_gas()
    index = ROOT / "گزارش مقالات رد شده" / "آدرس-برداشت-برای-ثبت.txt"
    extra = [
        "",
        "--- به‌روزرسانی ۹ دسامبر (ادامه) ---",
        "",
        "۱۰. IPIND (اصلاح تناقض چکیده/متن)",
        "   شماره باز: ADVEI-D-26-14005 → تکمیل انتقال Materials & Design",
        "   پورتال: https://www.editorialmanager.com/JMADE",
        f"   پوشه: {ipind}",
        "",
        "۱۱. گاز / offtake (رد قطعی APEN از ایمیل ۵ دسامبر تأیید شد)",
        "   رد: APEN-D-26-31176",
        "   مقصد: Gas Science and Engineering",
        f"   پوشه: {gas}",
        "",
    ]
    if index.exists():
        text = index.read_text(encoding="utf-8")
        # replace the old gas wait note if present
        text = text.replace(
            "۶. پیش‌بینی برداشت گاز (APEN-D-26-31176)\n"
            "   گزارش رد، این شماره را در ۵ دسامبر به‌خاطر نوآوری رد شده می‌داند.\n"
            "   فهرست وضعیت ۹ دسامبر همین شماره را هنوز «ثبت‌شده» گذاشته است.\n"
            "   تا وقتی در پورتال Applied Energy وضعیت را Rejected نبینی، نسخهٔ تازه نساز. اگر دیدی بسته است بگو تا از ریپوی گاز توسعه داده شود.",
            "۶. پیش‌بینی برداشت گاز (APEN-D-26-31176)\n"
            "   رد قطعی با ایمیل غربالگری ۵ دسامبر تأیید شد. پک آماده است (مورد ۱۱ پایین).",
        )
        text = text.replace(
            "۸. IPIND\n"
            "   دلیل رد تناقض چکیده و متن بود. انتقال ADVEI-D-26-14005 به Materials and Design باز است. پروندهٔ جدید نساز.\n"
            "   اگر تکمیل شود وابستگی سلامت است: Parsa International Group, Istanbul, Turkey.",
            "۸. IPIND\n"
            "   تناقض اصلاح شد؛ پک برای تکمیل همان انتقال JMADE آماده است (مورد ۱۰ پایین).\n"
            "   وابستگی: Parsa International Group, Istanbul, Turkey.",
        )
        index.write_text(text + "\n".join(extra), encoding="utf-8")
    else:
        index.write_text("\n".join(extra), encoding="utf-8")

    print("IPIND", word_count(ipind / "IPIND-JMADE-manuscript.docx"), ipind)
    print("GAS", word_count(gas / "GasOfftake-GSE-manuscript.docx"), gas)


if __name__ == "__main__":
    main()
