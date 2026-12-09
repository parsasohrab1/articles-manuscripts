# -*- coding: utf-8 -*-
"""Build NPP-HMI pack to complete the open NET transfer of ADVEI-D-26-14006."""
from __future__ import annotations

import json
import shutil
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt, Cm, RGBColor

ROOT = Path(r"C:\Users\asus\Documents\companies\petro pala toos\AI\products\clones\articles-products-dev")
MATURE = Path(r"C:\Users\asus\Documents\companies\petro pala toos\AI\products\clones\_reject-mature-5\articles-npp-hmi-timing")

AUTHOR = "Mohammad Parsa Sohrabi"
AFFIL = "Petro Pala Toos, Tehran, Iran"
EMAIL = "oil.ms.sohrabi@gmail.com"


def new_doc():
    doc = Document()
    sec = doc.sections[0]
    for m in (sec.top_margin, sec.bottom_margin):
        pass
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
    add_p(doc, caption, italic=True, size=11)


def save(doc, path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(path)


def short_doc(path, title, lines):
    doc = new_doc()
    add_p(doc, title, bold=True, size=16)
    for line in lines:
        add_p(doc, line)
    save(doc, path)


def msd(pair):
    return f"{pair[0]:.3f} ± {pair[1]:.3f}"


def main():
    d = json.loads((MATURE / "outputs" / "results.json").read_text(encoding="utf-8"))
    dest = ROOT / "npp-hmi-upload" / "برای-ثبت"
    fig_src = ROOT / "npp-hmi-upload" / "figures"
    fig_dir = dest / "figures"
    fig_dir.mkdir(parents=True, exist_ok=True)
    figs = []
    for name in ["fig1_timing.png", "fig2_first_singleton.png", "fig3_openset.png"]:
        src = fig_src / name
        if src.exists():
            shutil.copy2(src, fig_dir / name)
            shutil.copy2(src, dest / name)
        figs.append(fig_dir / name)

    cs = d["closed_set"]["alpha_0.05"]
    first = cs["first_correct_singleton_s"]
    opens = d["open_set"]
    scores = d["open_set_scores"]["by_window"]

    title = (
        "How Soon Can an Operator Display Show a Certified Accident Diagnosis, "
        "and Do Open-Set Scores Flag an Unseen Accident Type? Simulated PWR Data"
    )

    doc = new_doc()
    add_p(doc, title, bold=True, center=True, size=14, space_after=8)
    add_p(doc, AUTHOR, bold=True, center=True, size=13, space_after=2)
    add_p(doc, AFFIL, center=True, size=12, space_after=2)
    add_p(doc, f"Corresponding author: {EMAIL}", center=True, size=12, space_after=4)
    add_p(
        doc,
        "Research article prepared to complete the Nuclear Engineering and Technology transfer of ADVEI-D-26-14006. "
        "Evidence is public NPPAD simulator runs only. No plant measurements and no operator study.",
        center=True,
        italic=True,
        size=11,
        space_after=10,
    )

    add_h(doc, "Abstract")
    add_p(
        doc,
        f"After an initiating event, a display aid should name an accident type only when a statistically "
        f"valid prediction set has collapsed to one label. This paper times that rule on the public NPPAD "
        f"PCTRAN-style PWR simulator. {d['n_runs']} runs of {len(d['types'])} accident types are split by run. "
        f"At each time window a random forest yields a split-conformal set at miscoverage α = 0.05. "
        f"The display shows one type only when the set is a singleton. "
        f"A correct singleton is reached by 120 s on {first['share_resolved_by_120s']:.3f} of test runs; "
        f"{first['share_never_resolved_by_600s']:.3f} still have none by 600 s. "
        f"At 90 s, point accuracy is {cs['by_window']['90']['accuracy'][0]:.3f} and the share with a correct "
        f"singleton is {cs['by_window']['90']['singleton_correct'][0]:.3f}.",
    )
    add_p(
        doc,
        f"When one accident type is held out of training and calibration, at 300 s the conformal set is empty "
        f"on only {opens['mean_unknown_empty']:.3f} of those unknown runs and is a wrong singleton on "
        f"{opens['mean_unknown_singleton_wrong']:.3f}. "
        f"A class-conditional Mahalanobis distance and a logistic energy score in a 10-component PCA subspace "
        f"calibrated on known runs flag "
        f"{scores['300']['mahalanobis']['mean_unknown_detect']:.3f} and "
        f"{scores['300']['energy']['mean_unknown_detect']:.3f} of held-out runs at 300 s "
        f"(AUROC {scores['300']['mahalanobis']['mean_auroc']:.3f} and "
        f"{scores['300']['energy']['mean_auroc']:.3f}). "
        "Neither score reliably marks an unseen accident type. "
        "The evidence is one simulated PWR model with 316 usable runs, no operator evaluation, and no "
        "safety-class display claim.",
    )

    add_h(doc, "Keywords")
    add_p(
        doc,
        "nuclear power plant; accident diagnosis; conformal prediction; human–machine interface; "
        "open-set recognition; NPPAD; Nuclear Engineering and Technology",
    )

    add_h(doc, "1. Introduction")
    add_p(
        doc,
        "Operators facing a transient need a diagnosis that is not only accurate but withheld until it is "
        "certified in a precise sense: shown only when a prediction set with a stated coverage target "
        "contains exactly one accident type. Timing that rule on public simulator data answers a nuclear "
        "engineering question about when a display aid may speak, without claiming a safety-classified HMI.",
    )
    add_p(
        doc,
        "Advanced Engineering Informatics rejected ADVEI-D-26-14006 because the study used existing methods "
        "(random forest, conformal sets, Mahalanobis/energy scores) on a few hundred simulator runs, without "
        "plant data or an operator evaluation, and without a safety-class display. Those limits remain. "
        "This manuscript completes the open Nuclear Engineering and Technology transfer of the same number. "
        "It states the timing result, the open-set negative result, and the limits in full.",
    )

    add_h(doc, "2. Data")
    add_p(
        doc,
        "NPPAD Operation_csv_data (Tsinghua / thu-inet) provides PCTRAN-style PWR runs with 97 variables "
        "sampled every 10 s. The accident is inserted at t = 20 s. After schema filters, "
        f"{d['n_runs']} runs remain across {len(d['types'])} types. Counts per type: "
        + ", ".join(f"{k}={v}" for k, v in d["runs_per_type"].items())
        + ". SLBIC has only nine runs. These are simulated measurements, not plant recordings.",
    )

    add_h(doc, "3. Methods")
    add_h(doc, "3.1 Closed-set conformal display rule", level=2)
    add_p(
        doc,
        "Runs are split into train, calibration and test by run identity so that windows of one run never "
        "leak across folds. At each window length in "
        + ", ".join(f"{w} s" for w in d["windows_s"])
        + ", features from the window feed a random forest. Split conformal prediction at α = 0.05 "
        "(and α = 0.10 as a sensitivity check) builds a set of accident labels. The display policy shows a "
        "named type only when the set has exactly one member. Reported quantities are point accuracy, "
        "coverage, mean set size, singleton rate, correct-singleton rate, and empty-set rate (mean ± sd "
        "across folds). First-correct-singleton time is summarised by the median among resolved runs and "
        "by the share resolved by 60 s and by 120 s.",
    )
    add_h(doc, "3.2 Open-set stress test", level=2)
    add_p(
        doc,
        "Each accident type in turn is held out of training and calibration. At 300 s we record how often "
        "the conformal set on those unknown runs is empty, and how often it is a singleton of a wrong known "
        "type. Separately, a 10-component PCA subspace is fit on known training runs only. In that subspace "
        "a minimum class-conditional Mahalanobis distance and a multinomial-logistic energy score are "
        "calibrated on known calibration runs. A run is flagged when its score exceeds the known threshold. "
        "Mean unknown detection, known reject rate and AUROC are averaged over held-out types (five seeds).",
    )

    add_h(doc, "4. Results")
    add_h(doc, "4.1 Closed-set timing", level=2)
    rows = []
    for w in d["windows_s"]:
        b = cs["by_window"][str(w)]
        rows.append(
            [
                w,
                msd(b["accuracy"]),
                msd(b["coverage"]),
                msd(b["mean_size"]),
                msd(b["singleton"]),
                msd(b["singleton_correct"]),
                msd(b["empty"]),
            ]
        )
    add_table(
        doc,
        ["Window (s)", "Accuracy", "Coverage", "Mean size", "Singleton", "Singleton correct", "Empty"],
        rows,
    )
    add_p(
        doc,
        "Table 1. Closed-set split conformal display metrics at α = 0.05 (mean ± sd). "
        "Singleton correct is the share of test runs whose set is a single correct label.",
        italic=True,
        size=11,
    )
    add_p(
        doc,
        f"Until 60 s the forest is weak (accuracy {cs['by_window']['60']['accuracy'][0]:.3f}) and almost "
        f"never produces a singleton ({cs['by_window']['60']['singleton'][0]:.3f}). "
        f"At 90 s accuracy jumps to {cs['by_window']['90']['accuracy'][0]:.3f}, coverage stays near "
        f"{cs['by_window']['90']['coverage'][0]:.3f}, and correct singletons reach "
        f"{cs['by_window']['90']['singleton_correct'][0]:.3f}. "
        f"Later windows keep coverage near the nominal level while the singleton rate falls somewhat as "
        f"sets widen again. The median first correct singleton among resolved runs is "
        f"{first['median_of_resolved']:.0f} s. "
        f"Share resolved by 60 s: {first['share_resolved_by_60s']:.3f}; by 120 s: "
        f"{first['share_resolved_by_120s']:.3f}; never by 600 s: {first['share_never_resolved_by_600s']:.3f}.",
    )
    add_fig(doc, figs[0], "Figure 1. Accuracy, coverage and correct-singleton rate versus time window.")
    add_fig(doc, figs[1], "Figure 2. Share of runs that have produced a correct singleton by each time.")

    add_h(doc, "4.2 Open-set behaviour", level=2)
    add_p(
        doc,
        f"Averaged over held-out types at 300 s and α = 0.05, unknown runs have an empty conformal set on "
        f"{opens['mean_unknown_empty']:.3f} of cases and a wrong singleton on "
        f"{opens['mean_unknown_singleton_wrong']:.3f}. Known runs are empty on only "
        f"{opens['mean_known_empty']:.3f}. The display rule therefore often names a known type when the "
        "true type was never seen. That is a failure mode, not a success.",
    )
    add_table(
        doc,
        ["Held-out type", "Unknown empty", "Unknown wrong singleton", "Known empty"],
        [
            [
                r["held_out"],
                f"{r['unknown_empty']:.3f}",
                f"{r['unknown_singleton_wrong']:.3f}",
                f"{r['known_empty']:.3f}",
            ]
            for r in opens["per_type"]
        ],
    )
    add_p(doc, "Table 2. Leave-one-type-out conformal behaviour at 300 s.", italic=True, size=11)

    add_table(
        doc,
        ["Window (s)", "Score", "Unknown detect", "Known reject", "AUROC"],
        [
            [
                90,
                "Mahalanobis",
                f"{scores['90']['mahalanobis']['mean_unknown_detect']:.3f}",
                f"{scores['90']['mahalanobis']['mean_known_reject']:.3f}",
                f"{scores['90']['mahalanobis']['mean_auroc']:.3f}",
            ],
            [
                90,
                "Energy",
                f"{scores['90']['energy']['mean_unknown_detect']:.3f}",
                f"{scores['90']['energy']['mean_known_reject']:.3f}",
                f"{scores['90']['energy']['mean_auroc']:.3f}",
            ],
            [
                300,
                "Mahalanobis",
                f"{scores['300']['mahalanobis']['mean_unknown_detect']:.3f}",
                f"{scores['300']['mahalanobis']['mean_known_reject']:.3f}",
                f"{scores['300']['mahalanobis']['mean_auroc']:.3f}",
            ],
            [
                300,
                "Energy",
                f"{scores['300']['energy']['mean_unknown_detect']:.3f}",
                f"{scores['300']['energy']['mean_known_reject']:.3f}",
                f"{scores['300']['energy']['mean_auroc']:.3f}",
            ],
        ],
    )
    add_p(
        doc,
        "Table 3. Open-set score means over held-out types. AUROC near 0.5–0.67 is not a reliable detector.",
        italic=True,
        size=11,
    )
    add_fig(doc, figs[2], "Figure 3. Open-set detection and wrong-singleton rates.")

    add_h(doc, "5. Discussion and limitations")
    add_p(
        doc,
        "On this simulator, the conformal display rule waits through the first minute and then, for most "
        "runs, collapses to a correct singleton by two minutes. That timing is the closed-set result. "
        "The open-set result is negative: empty sets are rare on unseen types, wrong singletons are common, "
        "and neither Mahalanobis nor energy scores separate unseen types well. "
        "An HMI that used this rule without an open-set gate would often name a familiar accident when a "
        "new initiating event occurred.",
    )
    add_p(
        doc,
        "Limits that do not change with rewriting. (1) Data are 316 PCTRAN-style NPPAD runs, not plant "
        "recordings. (2) There is no operator-in-the-loop study, no workload measure, and no comparison "
        "against a licensed procedure. (3) The display aid is not safety-classified. (4) SLBIC has only "
        "nine runs. (5) Methods are standard: random forest, split conformal prediction, Mahalanobis and "
        "energy scores. The contribution is the timed display policy and the measured open-set failure on "
        "this public set, not a new learning algorithm. TRL remains 4 for closed-set timing on the "
        "simulator; TRL 5 would need plant or full-scope replay with known initiating events and an "
        "operator study.",
    )

    add_h(doc, "6. Conclusions")
    add_p(
        doc,
        f"On {d['n_runs']} public NPPAD runs, a split-conformal singleton display at α = 0.05 yields a "
        f"correct named diagnosis by 120 s on {first['share_resolved_by_120s']:.1%} of test runs and leaves "
        f"{first['share_never_resolved_by_600s']:.1%} unresolved at 600 s. "
        f"When an accident type is held out, wrong singletons dominate ({opens['mean_unknown_singleton_wrong']:.1%}) "
        "and open-set scores do not rescue the rule. The study should be read as a simulator timing and "
        "negative open-set audit, not as a deployable operator aid.",
    )

    add_h(doc, "Data and code")
    add_p(
        doc,
        "NPPAD public simulator data (Tsinghua / thu-inet). "
        "Code and outputs/results.json: https://github.com/parsasohrab1/articles-npp-hmi-timing.",
    )
    add_h(doc, "References")
    for ref in [
        "NPPAD dataset documentation, Tsinghua University / thu-inet (public Operation_csv_data).",
        "Vovk, V., Gammerman, A., Shafer, G. Algorithmic Learning in a Random World. Springer, 2005.",
        "Angelopoulos, A.N., Bates, S. A gentle introduction to conformal prediction. arXiv:2107.07511.",
        "Lee, K., Lee, K., Lee, H., Shin, J. A simple unified framework for detecting out-of-distribution samples. NeurIPS, 2018.",
    ]:
        add_p(doc, ref, space_after=4)
    save(doc, dest / "NPP-HMI-NET-manuscript.docx")

    short_doc(
        dest / "abstract.docx",
        "Abstract",
        [
            title,
            f"{AUTHOR}, {AFFIL}. {EMAIL}",
            f"On {d['n_runs']} NPPAD simulator runs (12 types), a split-conformal singleton display (α=0.05) "
            f"reaches a correct named diagnosis by 120 s on {first['share_resolved_by_120s']:.3f} of test runs; "
            f"{first['share_never_resolved_by_600s']:.3f} remain unresolved at 600 s. "
            f"At 90 s accuracy is {cs['by_window']['90']['accuracy'][0]:.3f} and correct-singleton share "
            f"{cs['by_window']['90']['singleton_correct'][0]:.3f}. "
            f"Held-out types at 300 s yield empty sets on {opens['mean_unknown_empty']:.3f} and wrong singletons "
            f"on {opens['mean_unknown_singleton_wrong']:.3f}; Mahalanobis/energy AUROC ≈ 0.61 / 0.51. "
            "No plant data and no operator study.",
        ],
    )
    short_doc(
        dest / "highlights.docx",
        "Highlights",
        [
            "Timed conformal singleton display on 316 public NPPAD PWR simulator runs.",
            "Correct singleton by 120 s on 95.8% of test runs; 3.5% never by 600 s.",
            "Open-set: wrong singletons ≈ 68% when a type is held out.",
            "Mahalanobis/energy scores do not reliably flag unseen accident types.",
            "Limits explicit: simulator only, no operator study, not safety-class.",
        ],
    )
    short_doc(
        dest / "keywords.docx",
        "Keywords",
        [
            "nuclear power plant; accident diagnosis; conformal prediction; human–machine interface; "
            "open-set recognition; NPPAD"
        ],
    )

    # NET title-page counts: text excluding abstract/keywords/tables/captions/references.
    ms_path = dest / "NPP-HMI-NET-manuscript.docx"
    ms_doc = Document(ms_path)
    counting = False
    counted_bits: list[str] = []
    for para in ms_doc.paragraphs:
        text = (para.text or "").strip()
        if not text:
            continue
        if text == "1. Introduction":
            counting = True
        if text in ("References", "Data and code"):
            counting = False
            if text == "References":
                break
            continue
        if not counting:
            continue
        if text.startswith("Table ") or text.startswith("Figure "):
            continue
        counted_bits.append(text)
    word_count = len(" ".join(counted_bits).split())
    n_tables = len(ms_doc.tables)
    n_figures = sum(
        1
        for para in ms_doc.paragraphs
        if (para.text or "").strip().startswith("Figure ")
    )
    keywords_line = (
        "nuclear power plant; accident diagnosis; conformal prediction; human–machine interface; "
        "open-set recognition; NPPAD"
    )
    title_page = new_doc()
    add_p(title_page, "Title page", bold=True, center=True, size=14)
    add_p(title_page, "Nuclear Engineering and Technology", center=True, size=11)
    add_p(title_page, title, bold=True, center=True, size=13)
    add_p(title_page, AUTHOR, bold=True, center=True, size=12)
    add_p(title_page, AFFIL, center=True, size=11)
    add_p(title_page, f"Corresponding author: {AUTHOR}", center=True, size=11)
    add_p(title_page, f"E-mail: {EMAIL}", center=True, size=11)
    add_p(title_page, "Manuscript identifiers", bold=True, size=12)
    add_p(title_page, "Manuscript number: NETJOURNAL-D-26-02604")
    add_p(title_page, "Prior / transfer ID: ADVEI-D-26-14006")
    add_p(title_page, "Keywords", bold=True, size=12)
    add_p(title_page, keywords_line)
    add_p(title_page, "Manuscript counts", bold=True, size=12)
    add_p(
        title_page,
        f"Word count (text only, excluding abstract, keywords, tables, figure/table legends, "
        f"and references): {word_count}.",
    )
    add_p(title_page, f"Number of tables: {n_tables}.")
    add_p(title_page, f"Number of figures: {n_figures}.")
    add_p(title_page, "Declarations (title-page summary)", bold=True, size=12)
    add_p(title_page, "Funding: None.")
    add_p(
        title_page,
        f"Competing interests: {AUTHOR} is founder/CEO of Petro Pala Toos. This study audits public "
        "simulator data and does not evaluate a commercial product or a safety-class display.",
    )
    add_p(title_page, f"Author contributions: {AUTHOR} is the sole author.")
    add_p(
        title_page,
        "Data availability: NPPAD public simulator data; analysis outputs in the companion repository "
        "(outputs/results.json).",
    )
    save(title_page, dest / "title-page.docx")

    cover = new_doc()
    add_p(cover, "Cover letter", bold=True, size=15)
    add_p(cover, "To the Editors, Nuclear Engineering and Technology")
    add_p(cover, f"From: {AUTHOR}, {AFFIL}")
    add_p(cover, f"Email: {EMAIL}")
    add_p(cover, f"Title: {title}")
    add_p(cover, "Prior / transfer ID: ADVEI-D-26-14006")
    add_p(cover, "Manuscript number: NETJOURNAL-D-26-02604")
    add_p(
        cover,
        "Please find the manuscript and supporting files for the Nuclear Engineering and Technology "
        "transfer of ADVEI-D-26-14006 (NETJOURNAL-D-26-02604). Advanced Engineering Informatics rejected "
        "the earlier submission for limited simulator scope, lack of plant and operator evaluation, and a "
        "non-safety-class display. This manuscript keeps those limits explicit, reports the closed-set "
        "timing and the open-set negative result from the repository evidence, and does not claim a "
        "deployable HMI.",
    )
    add_p(
        cover,
        "Enclosed: title page, NPP-HMI-NET-manuscript.docx, abstract, highlights, keywords, "
        "declaration, and figures.",
    )
    add_p(cover, f"Sincerely,\n{AUTHOR}\n{AFFIL}\n{EMAIL}")
    save(cover, dest / "cover-letter.docx")

    decl = new_doc()
    add_p(decl, "Declarations", bold=True, size=16)
    add_p(decl, "Author contribution", bold=True, space_after=2)
    add_p(decl, f"{AUTHOR} is the sole author.")
    add_p(decl, "Affiliation", bold=True, space_after=2)
    add_p(decl, f"{AUTHOR}, {AFFIL}. {EMAIL}.")
    add_p(decl, "Funding", bold=True, space_after=2)
    add_p(decl, "None.")
    add_p(decl, "Competing interests", bold=True, space_after=2)
    add_p(
        decl,
        f"{AUTHOR} is founder/CEO of Petro Pala Toos. This study audits public simulator data; "
        "it does not evaluate a commercial product or a safety-class display.",
    )
    add_p(decl, "Prior submission / transfer", bold=True, space_after=2)
    add_p(
        decl,
        "ADVEI-D-26-14006 was rejected by Advanced Engineering Informatics. "
        "Elsevier opened a Nuclear Engineering and Technology transfer; these files complete that transfer.",
    )
    add_p(decl, "Data / code", bold=True, space_after=2)
    add_p(decl, "NPPAD public data; https://github.com/parsasohrab1/articles-npp-hmi-timing (outputs/results.json).")
    add_p(decl, "Use of a writing assistant", bold=True, space_after=2)
    add_p(
        decl,
        "A generative assistant organised repository outputs into journal format. "
        "Numbers were checked against outputs/results.json. The author takes responsibility for the content.",
    )
    save(decl, dest / "declaration.docx")

    (dest / "00-بردار-برای-ثبت.txt").write_text(
        "\n".join(
            [
                "وضعیت: در دست ثبت توسط کاربر — خارج از صف آماده‌برداشت خودکار",
                "",
                "NPP-HMI — Nuclear Engineering and Technology",
                "شماره مبدأ: ADVEI-D-26-14006",
                "شناسه پورتال: NETJOURNAL-D-26-02604",
                "پورتال: https://www.editorialmanager.com/netjournal/",
                "اگر پوشه Waiting for Approval / Sent Back هنوز باز است: Replace → Build PDF → Approve.",
                "اگر Submissions Being Processed است: فقط آرشیو مرجع؛ Approve روی PDF کهنه نکن.",
                "ارسال موازی به RESS نساز؛ پک ثبت دوباره در صف خودکار نگذار.",
                "",
                "محدودیت‌های صریح در متن:",
                "- ۳۱۶ اجرای شبیه‌سازی NPPAD (نه دادهٔ واقعی نیروگاه)",
                "- بدون آزمون اپراتور",
                "- نمایشگر safety-class نیست",
                "- نتیجهٔ open-set منفی است (singleton غلط ≈ ۰٫۶۸)",
                "",
                "فایل‌ها:",
                "title-page.docx",
                "NPP-HMI-NET-manuscript.docx",
                "cover-letter.docx abstract.docx highlights.docx keywords.docx declaration.docx",
                "figures/",
                "",
                f"نویسنده: {AUTHOR}",
                f"وابستگی: {AFFIL}",
                f"ایمیل: {EMAIL}",
            ]
        ),
        encoding="utf-8",
    )
    meta_path = dest / "META.json"
    meta = {
        "id": "npp-hmi",
        "manuscript_id": "ADVEI-D-26-14006",
        "portal_id": "NETJOURNAL-D-26-02604",
        "action": "in_submission_by_user",
        "host": "Nuclear Engineering and Technology",
        "portal": "https://www.editorialmanager.com/netjournal/",
        "author": AUTHOR,
        "affiliation": AFFIL,
        "email": EMAIL,
        "ms": "NPP-HMI-NET-manuscript.docx",
        "title_page": "title-page.docx",
        "n_runs": d["n_runs"],
        "operator_study": False,
        "plant_data": False,
        "trl_claimed": 4,
        "status": "in_submission_by_user",
        "pickup_queue": False,
        "note_fa": "در دست ثبت توسط کاربر — خارج از صف آماده‌برداشت",
        "pack_dir": str(dest),
    }
    if meta_path.exists():
        try:
            prev = json.loads(meta_path.read_text(encoding="utf-8"))
            for key in (
                "status",
                "pickup_queue",
                "note_fa",
                "portal_id",
                "portal_id_wrong_journal",
                "intended_host",
            ):
                if key in prev and key not in meta:
                    meta[key] = prev[key]
        except json.JSONDecodeError:
            pass
    meta_path.write_text(json.dumps(meta, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # Do not append stale ready/Approve pickup blocks to the shared address index.
    # Canonical in-submission index is owned by _fix_packs_final.write_clean_index().
    print(word_count, dest)


if __name__ == "__main__":
    main()
