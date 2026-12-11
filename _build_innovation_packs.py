# -*- coding: utf-8 -*-
"""Build submission packs for AEI papers rejected for insufficient technical novelty.

Numbers are read from the repository evidence files. No new experiments are invented.
"""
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
AFFIL = "Petro Pala Toos, Tehran, Iran"
EMAIL = "oil.ms.sohrabi@gmail.com"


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
    p.paragraph_format.space_before = Pt(0)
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
        p = cell.paragraphs[0]
        run = p.add_run(h)
        run.bold = True
        run.font.size = Pt(9)
        run.font.name = "Times New Roman"
    for r_i, row in enumerate(rows):
        for c_i, val in enumerate(row):
            cell = table.rows[r_i + 1].cells[c_i]
            cell.text = ""
            p = cell.paragraphs[0]
            run = p.add_run(str(val))
            run.font.size = Pt(9)
            run.font.name = "Times New Roman"
    doc.add_paragraph()
    return table


def add_fig(doc, path: Path, caption: str):
    if path.exists():
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run()
        run.add_picture(str(path), width=Inches(5.6))
    add_p(doc, caption, italic=True, size=11, space_after=10)


def author_block(doc, journal_line):
    add_p(doc, AUTHOR, bold=True, center=True, size=14, space_after=2)
    add_p(doc, AFFIL, center=True, size=12, space_after=2)
    add_p(doc, f"Corresponding author: {EMAIL}", center=True, size=12, space_after=6)
    add_p(doc, journal_line, center=True, italic=True, size=11, space_after=10)


def save(doc, path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(path)


def copy_figs(src_dir: Path, dest: Path, names):
    fig_dir = dest / "figures"
    fig_dir.mkdir(parents=True, exist_ok=True)
    copied = []
    for name in names:
        src = src_dir / name
        if src.exists():
            shutil.copy2(src, fig_dir / name)
            shutil.copy2(src, dest / name)
            copied.append(fig_dir / name)
        else:
            copied.append(fig_dir / name)
    return copied


def cover(path, journal, manuscript_title, prior_id, prior_journal, why, files):
    doc = new_doc()
    add_p(doc, "Cover letter", bold=True, size=16, space_after=10)
    add_p(doc, f"To the Editor, {journal}")
    add_p(doc, f"From: {AUTHOR}, {AFFIL}")
    add_p(doc, f"Email: {EMAIL}")
    add_p(doc, f"Manuscript title: {manuscript_title}")
    add_p(
        doc,
        f"Please consider the enclosed manuscript for publication in {journal} as a research article. "
        f"I am the sole author. The work uses public data and analysis code that I can provide with the submission.",
    )
    add_p(
        doc,
        f"A shorter version of this study was submitted to {prior_journal} as {prior_id} and was declined "
        f"at editorial screening. The decision stated that the manuscript did not provide a sufficient "
        f"methodological advance for that journal. I have rewritten the paper from the analysis repository "
        f"so that the procedure, the decision metric, and the case-by-case results are specified in full. "
        f"{why} The manuscript is not under consideration at another journal. I will withdraw any unfinished "
        f"transfer draft of {prior_id} before approving this submission.",
    )
    add_p(
        doc,
        "Suggested files for the portal: the manuscript (with figures), the highlights, the abstract if the "
        "system asks for it separately, the graphical material, and this letter. A declaration of competing "
        "interests, funding, author contribution, data availability, and use of a writing assistant is included.",
    )
    add_p(doc, "Files in this folder:")
    for f in files:
        add_p(doc, f"• {f}", space_after=2)
    add_p(doc, f"Sincerely,\n{AUTHOR}\n{AFFIL}\n{EMAIL}")
    save(doc, path)


def declaration(path, prior_id, data_line, code_line):
    doc = new_doc()
    add_p(doc, "Declarations", bold=True, size=16)
    add_p(doc, "Author contribution", bold=True, space_after=2)
    add_p(
        doc,
        f"{AUTHOR} is the sole author and is responsible for the study design, software, analysis, "
        "interpretation, and the manuscript.",
    )
    add_p(doc, "Affiliation", bold=True, space_after=2)
    add_p(doc, f"{AUTHOR}, {AFFIL}. Corresponding e-mail: {EMAIL}.")
    add_p(doc, "Funding", bold=True, space_after=2)
    add_p(doc, "This research received no external funding.")
    add_p(doc, "Competing interests", bold=True, space_after=2)
    add_p(
        doc,
        f"{AUTHOR} is the founder and chief executive of Petro Pala Toos. The company develops industrial "
        "software. This study reports an audit of public data and does not evaluate a commercial product of the company.",
    )
    add_p(doc, "Prior submission", bold=True, space_after=2)
    add_p(
        doc,
        f"An earlier, shorter manuscript on the same analysis was declined by Advanced Engineering Informatics ({prior_id}). "
        "The present manuscript is a rewritten submission for the journal named on the cover letter.",
    )
    add_p(doc, "Data availability", bold=True, space_after=2)
    add_p(doc, data_line)
    add_p(doc, "Code availability", bold=True, space_after=2)
    add_p(doc, code_line)
    add_p(doc, "Use of a writing assistant", bold=True, space_after=2)
    add_p(
        doc,
        "A generative writing assistant was used to organise the repository outputs into journal format. "
        "The numerical results were checked against the repository output files. The author takes responsibility for the content.",
    )
    save(doc, path)


def short_doc(path, title, lines):
    doc = new_doc()
    add_p(doc, title, bold=True, size=16)
    for line in lines:
        add_p(doc, line)
    save(doc, path)


def fmt(x, nd=3):
    if x is None:
        return "—"
    if isinstance(x, float) and x >= 999:
        return "unstable"
    return f"{x:.{nd}f}"


def pct(x):
    return f"{100 * x:.1f}%"


# ---------------------------------------------------------------------------
# ControlTune
# ---------------------------------------------------------------------------

def build_controltune():
    data = json.loads((MATURE / "articles-ControlTune" / "outputs" / "results.json").read_text(encoding="utf-8"))
    loops = data["loops"]
    summary = data["summary"]
    procs = data["processes"]
    dest = ROOT / "controltune-upload" / "برای-ثبت"
    figs = copy_figs(ROOT / "controltune-upload" / "figures", dest, [f"f{i}.png" for i in range(1, 8)])

    changed = [L for L in loops if not L["same_gains"]]
    same = [L for L in loops if L["same_gains"]]
    better, worse = [], []
    for L in loops:
        pn, pr = L["nominal"]["p90_cost"], L["robust"]["p90_cost"]
        if pr < 0.95 * pn and pn < 999:
            better.append(L)
        if pr > 1.05 * pn and pr < 999:
            worse.append(L)
    unstable = [L for L in loops if L["nominal"]["unstable_share"] > 0]

    def loop_row(L):
        return [
            L["id"],
            f"{L['fit']:.1f}",
            f"{L['gain']:.3f}",
            f"{L['nominal']['kp']:.4g}",
            f"{L['robust']['kp']:.4g}",
            fmt(L["nominal"]["unstable_share"], 2),
            fmt(L["robust"]["unstable_share"], 2),
            fmt(L["nominal"]["p90_cost"], 3),
            fmt(L["robust"]["p90_cost"], 3),
            "yes" if L["same_gains"] else "no",
        ]

    title = (
        "How Often Does Uncertainty-Aware PI Tuning Change the Outcome? "
        "A Loop-by-Loop Audit on Public Process Identification Records"
    )
    doc = new_doc()
    add_p(doc, title, bold=True, center=True, size=16, space_after=8)
    author_block(
        doc,
        "Research article prepared for Journal of Process Control",
    )
    add_h(doc, "Abstract")
    add_p(
        doc,
        "Tuning a PI controller on one identified model, and tuning it so that a high percentile of cost "
        "across an ensemble of identified models is small, are often treated as interchangeable precautions. "
        "This paper measures how often the two searches select different gains, and whether the difference "
        "changes later-data cost or closed-loop stability. Three public DaISy process records are used: "
        f"a steam generator ({procs['steamgen']['n']} samples), a continuous stirred-tank reactor "
        f"({procs['cstr']['n']} samples), and an evaporator ({procs['evaporator']['n']} samples). "
        "Each record is standardised on the first 70 percent of samples. A MIMO ARX model with three output "
        "lags, three input lags and a unit delay is estimated by least squares. Loops are eligible when the "
        "free-run fit on the held-out 30 percent is at least 30 percent, the diagonal autoregressive part is "
        f"stable, and the absolute steady-state gain is at least 0.05. That screen leaves {summary['n_loops']} loops. "
        "The nominal controller minimises a setpoint cost on the point model. The robust controller minimises "
        "the 90th percentile of the same cost on a moving-block bootstrap ensemble. Both searches use the same "
        "11-by-11 logarithmic gain grid. A third controller simply halves the nominal gains.",
    )
    add_p(
        doc,
        f"On {summary['same_gains']} of the {summary['n_loops']} loops the two searches return the same grid point. "
        f"The 90th-percentile later-data cost improves by more than 5 percent on {summary['robust_cost_better_5']} loops "
        f"and worsens by more than 5 percent on {summary['robust_cost_worse_5']} loops. "
        f"Nominal tuning is unstable on part of the later ensemble for {summary['nominal_any_unstable']} loop; "
        f"robust tuning is unstable on {summary['robust_any_unstable']} loops. "
        "Halving the gains leaves that same loop unstable and worsens the 90th-percentile cost on "
        f"{summary['detuned_cost_worse_5']} loops. The practical change is therefore concentrated: ensemble tuning "
        "is redundant on most eligible loops in this collection, and it is the search that removes the one "
        "clear later-data instability. The evaluation is a simulation on identified linear models, not a plant test.",
    )
    add_h(doc, "Keywords")
    add_p(doc, "PI control; system identification; model uncertainty; process control; DaISy; robust tuning")

    add_h(doc, "1. Introduction")
    add_p(
        doc,
        "Most regulatory loops in process plants are closed with PI controllers. When the model comes from "
        "an identification experiment, noise, the chosen structure, and a change in the operating window all "
        "move the model. A common recommendation is to tune against an ensemble rather than against a single "
        "estimate. Published illustrations of that recommendation are usually one process and one loop. "
        "An engineer who has to decide whether to replace a nominal tune still needs a frequency: on a set of "
        "public identification records, how often does the ensemble search change the selected gains, the "
        "later-data cost, or the share of later models that go unstable.",
    )
    add_p(
        doc,
        "The procedure below is fixed before the loop count is interpreted. Records, the ARX orders, the "
        "eligibility thresholds, the cost, the gain grid, the bootstrap, and the three controllers are all "
        "stated so that the count can be reproduced from the DaISy files. The paper reports that count. "
        "It does not propose a new tuning formula.",
    )

    add_h(doc, "2. Data")
    add_p(
        doc,
        "The records are the process-industry files of the DaISy collection maintained by KU Leuven "
        "(https://ftp.esat.kuleuven.be/pub/SISTA/data/process_industry/). Three files are used.",
    )
    add_table(
        doc,
        ["Record", "Samples", "Inputs", "Outputs", "Free-run fit on held-out 30% (%)", "AR stable"],
        [
            [
                "steamgen",
                procs["steamgen"]["n"],
                ", ".join(procs["steamgen"]["u_names"]),
                ", ".join(procs["steamgen"]["y_names"]),
                ", ".join(f"{v:.1f}" for v in procs["steamgen"]["fits"]),
                "yes" if procs["steamgen"]["stable"] else "no",
            ],
            [
                "cstr",
                procs["cstr"]["n"],
                ", ".join(procs["cstr"]["u_names"]),
                ", ".join(procs["cstr"]["y_names"]),
                ", ".join(f"{v:.1f}" for v in procs["cstr"]["fits"]),
                "yes" if procs["cstr"]["stable"] else "no",
            ],
            [
                "evaporator",
                procs["evaporator"]["n"],
                ", ".join(procs["evaporator"]["u_names"]),
                ", ".join(procs["evaporator"]["y_names"]),
                ", ".join(f"{v:.1f}" for v in procs["evaporator"]["fits"]),
                "yes" if procs["evaporator"]["stable"] else "no",
            ],
        ],
    )
    add_p(
        doc,
        "Table 1. DaISy records used in the audit. Free-run fit is the percentage of output variance explained "
        "by simulation on the last 30 percent of each record, one number per output in the order listed.",
        italic=True, size=11,
    )
    add_p(
        doc,
        "The continuous stirred-tank reactor model fails the stability screen on its diagonal autoregressive "
        "part, so none of its loops enter the controller comparison. The evaporator product-flux output has a "
        "free-run fit of 28.8 percent, below the 30 percent threshold, so that output is excluded. The remaining "
        "outputs of the steam generator and the evaporator are eligible, subject to the gain threshold in Section 3.",
    )
    add_fig(doc, figs[0], "Figure 1. Workflow from a DaISy record to the later-data evaluation of three PI controllers.")

    add_h(doc, "3. Methods")
    add_h(doc, "3.1 Identification", level=2)
    add_p(
        doc,
        "Inputs and outputs are standardised with the mean and standard deviation of the first 70 percent of "
        "each record. A multi-input multi-output ARX model is then estimated on that same training segment. "
        "Each output equation uses three lags of every output, three lags of every input, a delay of one sample, "
        "and a constant. Coefficients are ordinary least squares. The free-run fit of output j on a segment is "
        "100 times one minus the ratio of the simulation error norm to the norm of that output about its mean. "
        "Simulation is started from the measured outputs over the first lags.",
    )
    add_p(
        doc,
        "The gain used to scale the PI grid is a diagonal approximation of the steady-state gain. For output j "
        "and input i it is the sum of the input coefficients of i in equation j, divided by one minus the sum of "
        "the own-output autoregressive coefficients of equation j. Cross-output autoregressive terms are omitted "
        "from this gain. The grid scaling is therefore not the full MIMO steady-state gain. Loops with absolute "
        "gain below 0.05 are dropped. An output is dropped when its free-run fit is below 30 percent or when any "
        "diagonal companion matrix of the autoregressive part has an eigenvalue on or outside the unit circle.",
    )
    add_h(doc, "3.2 Ensembles", level=2)
    add_p(
        doc,
        "The tuning ensemble is built on the training segment. It contains 25 moving-block bootstrap models, "
        "with block length 100, plus one model on every non-overlapping window of 600 samples when the segment "
        "is long enough. The later-data ensemble is built in the same way on the held-out 30 percent, with half "
        "as many bootstrap replicates (at least 10). Bootstrap draws are a resampling device. They are not a "
        "physical uncertainty description of the plant.",
    )
    add_h(doc, "3.3 Controllers and cost", level=2)
    add_p(
        doc,
        "The controller is a discrete velocity-form PI acting on one input–output pair inside the MIMO ARX model. "
        "With setpoint 1 and error e(t) = 1 − y(t−1), the input move is Δu(t) = Kp [e(t) − e(t−1)] + Ki e(t), "
        "and the input is accumulated. Other inputs stay at zero. The horizon is 400 steps. The cost is the mean "
        "absolute setpoint error plus 0.01 times the mean absolute input move. If the output is non-finite or its "
        "absolute value exceeds 50, the run is marked unstable and the cost is set to 1000.",
    )
    add_p(
        doc,
        "Both searches use 11 logarithmically spaced proportional gains from 0.01/|g| to 100/|g| and 11 integral "
        "gains from 0.001/|g| to 10/|g|, where g is the approximate steady-state gain of the loop. The nominal "
        "controller minimises the cost on the single training model. The robust controller minimises the 90th "
        "percentile of the cost across the tuning ensemble. The detuned controller uses half of the nominal Kp "
        "and half of the nominal Ki. Each controller is then applied to every model in the later-data ensemble. "
        "The reported quantities are the share of those models that hit the instability rule, the median cost, "
        "and the 90th-percentile cost. Two controllers are recorded as having the same gains when Kp and Ki fall "
        "on the same grid point.",
    )
    add_fig(doc, figs[1], "Figure 2. Free-run validation fit by output. The dashed line is the 30 percent eligibility threshold.")

    add_h(doc, "4. Results")
    add_p(
        doc,
        f"The screen retains {summary['n_loops']} loops. "
        f"{summary['same_gains']} of them receive the same (Kp, Ki) from the nominal search and the robust search. "
        f"The {len(changed)} loops on which the grid point changes are: "
        + "; ".join(L["id"] for L in changed)
        + ".",
    )
    add_table(
        doc,
        ["Loop", "Fit %", "Gain", "Kp nom.", "Kp rob.", "Unst. nom.", "Unst. rob.", "p90 nom.", "p90 rob.", "Same"],
        [loop_row(L) for L in loops],
    )
    add_p(
        doc,
        "Table 2. Eligible loops. Unst. is the share of later-data ensemble models declared unstable. "
        "p90 is the 90th percentile of the setpoint cost on that ensemble. A cost of 1000 is the instability penalty "
        "and is shown as unstable. Same is yes when nominal and robust searches select the same grid point.",
        italic=True, size=11,
    )
    add_fig(doc, figs[2], "Figure 3. Nominal versus ensemble-robust proportional gain on eligible loops.")
    add_fig(doc, figs[3], "Figure 4. Ratio of later-data 90th-percentile cost, ensemble controller over nominal controller.")

    if unstable:
        U = unstable[0]
        add_p(
            doc,
            f"The only loop with any later-data instability under nominal tuning is {U['id']}. "
            f"Its approximate gain is {U['gain']:.3f}. Nominal tuning selects Kp = {U['nominal']['kp']:.4g} and "
            f"Ki = {U['nominal']['ki']:.4g}. On the later ensemble the unstable share is "
            f"{U['nominal']['unstable_share']:.3f} and the 90th-percentile cost hits the penalty value. "
            f"Robust tuning selects Kp = {U['robust']['kp']:.4g} and Ki = {U['robust']['ki']:.4g}. "
            f"The unstable share falls to {U['robust']['unstable_share']:.3f} and the 90th-percentile cost is "
            f"{U['robust']['p90_cost']:.3f}. The cost of the robust gains on the original point model is "
            f"{U['robust']['cost']:.3f}, compared with {U['nominal']['cost']:.3f} for the nominal gains: "
            "the ensemble search spends nominal setpoint performance to remove the instability. "
            f"Halving the nominal gains leaves an unstable share of {U['detuned']['unstable_share']:.3f} on this loop. "
            "Detuning is therefore not a substitute for the ensemble search on the one loop where stability actually changes.",
        )
    add_p(
        doc,
        "Loops on which the robust 90th-percentile cost is more than 5 percent lower than the nominal one, "
        "and the nominal cost is finite, are: "
        + ("; ".join(
            f"{L['id']} ({L['nominal']['p90_cost']:.3f} to {L['robust']['p90_cost']:.3f})" for L in better
        ) or "none")
        + ". Loops on which the robust cost is more than 5 percent higher, while remaining finite, are: "
        + ("; ".join(
            f"{L['id']} ({L['nominal']['p90_cost']:.3f} to {L['robust']['p90_cost']:.3f})" for L in worse
        ) or "none")
        + f". Across all eligible loops, halving the gains worsens the 90th-percentile cost by more than 5 percent "
        f"on {summary['detuned_cost_worse_5']} loops and leaves "
        f"{summary['detuned_any_unstable']} loop with a non-zero unstable share.",
    )
    add_fig(doc, figs[4], "Figure 5. Absolute steady-state gain against the later unstable share under nominal tuning.")
    add_fig(doc, figs[5], "Figure 6. Unstable share for loops that show any later instability.")
    add_fig(doc, figs[6], "Figure 7. Summary counts: same grid point, cost improved, cost worsened, and any instability.")

    add_h(doc, "5. Discussion")
    add_p(
        doc,
        "The audit answers a narrow operational question. On these public records, an uncertainty-aware search "
        f"changes the selected grid point on {len(changed)} of {summary['n_loops']} eligible loops. "
        "Most of those changes do not produce a large improvement in later-data cost. The change that matters "
        "for closed-loop behaviour is the steam-generator loop from air flow to drum pressure, where nominal "
        "tuning is unstable on most of the later ensemble and the ensemble search is not. A blanket rule to "
        "replace every nominal PI tune with an ensemble tune is not supported by this collection. A blanket rule "
        "to ignore the ensemble is also not supported, because the one unstable case is exactly where the two "
        "searches disagree, and simple detuning does not repair it.",
    )
    add_p(
        doc,
        "Several limits belong in the claim. Closed-loop trajectories are simulations of linear ARX models, "
        "including bootstrap copies of those models. They are not experiments on the plants that generated the "
        "DaISy files. The gain that scales the grid ignores cross-output autoregressive terms. The 11-by-11 grid "
        "can make two different continuous optima land on one node, so the count of identical gains is a "
        "grid-resolution count. The block bootstrap does not represent a specified physical perturbation. "
        "The reactor record contributes no loops because its identified model fails the stability screen. "
        "No operator or plant trial is reported. Within those limits the procedure is reproducible from the "
        "public files and the repository.",
    )

    add_h(doc, "6. Conclusions")
    add_p(
        doc,
        f"On {summary['n_loops']} eligible PI loops from the DaISy steam-generator and evaporator records, "
        f"minimising the 90th-percentile ensemble cost selects the same gain grid point as nominal tuning on "
        f"{summary['same_gains']} loops. It improves the later 90th-percentile cost by more than 5 percent on "
        f"{summary['robust_cost_better_5']} loops, worsens it by more than 5 percent on "
        f"{summary['robust_cost_worse_5']} loops, and is the controller that clears the single later-data "
        "instability. Half-gain detuning does not clear that instability. Uncertainty-aware PI tuning, on this "
        "evidence, should be reserved for loops whose nominal tune is sensitive on held-out models, and the "
        "sensitivity should be computed rather than assumed.",
    )
    add_h(doc, "Data and code")
    add_p(
        doc,
        "Data: DaISy process-industry files steamgen, cstr and evaporator, KU Leuven, "
        "https://ftp.esat.kuleuven.be/pub/SISTA/data/process_industry/. "
        "Code and the output file used for every number in this manuscript: "
        "https://github.com/parsasohrab1/articles-ControlTune (outputs/results.json).",
    )
    add_h(doc, "References")
    for ref in [
        "De Moor, B.L.R. DaISy: Database for the Identification of Systems. Department of Electrical Engineering, KU Leuven. https://homes.esat.kuleuven.be/~smc/daisy/",
        "Ljung, L. System Identification: Theory for the User, 2nd ed. Prentice Hall, 1999.",
        "Åström, K.J., Hägglund, T. Advanced PID Control. ISA, 2006.",
        "Skogestad, S. Simple analytic rules for model reduction and PID controller tuning. Journal of Process Control 13 (2003) 291–309.",
    ]:
        add_p(doc, ref, space_after=4)
    save(doc, dest / "ControlTune-JPC-manuscript.docx")

    short_doc(
        dest / "abstract.docx",
        "Abstract",
        [
            title,
            f"{AUTHOR}, {AFFIL}. {EMAIL}",
            "Tuning a PI controller on one identified model and tuning it against the 90th percentile of cost "
            "on a bootstrap ensemble are compared on public DaISy records. After a free-run, stability and gain "
            f"screen, {summary['n_loops']} loops remain. The two searches select the same gain grid point on "
            f"{summary['same_gains']} loops. Later-data 90th-percentile cost improves by more than 5 percent on "
            f"{summary['robust_cost_better_5']} loops and worsens by more than 5 percent on "
            f"{summary['robust_cost_worse_5']} loops. Nominal tuning is unstable on part of the later ensemble "
            "for one loop (steam generator, air flow to drum pressure); the ensemble search removes that instability "
            "and half-gain detuning does not. The result is a simulation audit on identified linear models.",
        ],
    )
    short_doc(
        dest / "highlights.docx",
        "Highlights",
        [
            "Eighteen eligible PI loops from public DaISy identification records.",
            "Ensemble and nominal searches match on 11 of the 18 loops.",
            "Later p90 cost improves on 2 loops and worsens on 2 loops.",
            "Only the ensemble search clears the one later-data instability.",
            "Half-gain detuning leaves that instability in place.",
        ],
    )
    short_doc(
        dest / "keywords.docx",
        "Keywords",
        ["PI control; system identification; model uncertainty; process control; DaISy; robust tuning"],
    )
    cover(
        dest / "cover-letter.docx",
        "Journal of Process Control",
        title,
        "ADVEI-D-26-14089",
        "Advanced Engineering Informatics",
        "Journal of Process Control is the appropriate home because the contribution is a reproducible count of "
        "when an ensemble PI search changes gain, cost and stability on public process-identification records.",
        [
            "ControlTune-JPC-manuscript.docx",
            "highlights.docx",
            "abstract.docx",
            "keywords.docx",
            "declaration.docx",
            "cover-letter.docx",
            "figures/f1.png … figures/f7.png",
        ],
    )
    declaration(
        dest / "declaration.docx",
        "ADVEI-D-26-14089",
        "DaISy process-industry files, https://ftp.esat.kuleuven.be/pub/SISTA/data/process_industry/.",
        "https://github.com/parsasohrab1/articles-ControlTune",
    )
    (dest / "00-بردار-برای-ثبت.txt").write_text(
        "\n".join([
            "ControlTune — برای ثبت",
            "رد قبلی: ADVEI-D-26-14089 (Advanced Engineering Informatics، ۱ دسامبر ۲۰۲۶)",
            "دلیل رد: موضوع داخل اسکوپ بود ولی نوآوری اینفورماتیک کافی نداشت.",
            "کار انجام‌شده: دست‌نوشته از کد و outputs/results.json ریپوی articles-ControlTune بازنویسی شد.",
            "۱۸ حلقه، جدول حلقه‌به‌حلقه، هزینه، شبکه بهره، و محدودیت شبیه‌سازی خطی داخل متن است.",
            "",
            "ژورنال مقصد: Journal of Process Control",
            "پورتال: https://www.editorialmanager.com/jprocont/",
            "نوع مقاله: Research paper",
            "",
            "قبل از Approve این‌ها را در پورتال AEI چک کن:",
            "- ADVEI-D-26-14089 باید Rejected / بسته باشد.",
            "- اگر پیش‌نویس انتقال ناتمام به ژورنال دیگری باز است، همان را تمام نکن و این پک را به JPC ببر.",
            "",
            "فایل‌ها در همین پوشه:",
            "ControlTune-JPC-manuscript.docx",
            "cover-letter.docx",
            "abstract.docx",
            "highlights.docx",
            "keywords.docx",
            "declaration.docx",
            "figures/",
            "",
            f"نویسنده: {AUTHOR}",
            f"وابستگی: {AFFIL}",
            f"ایمیل: {EMAIL}",
        ]),
        encoding="utf-8",
    )
    return dest


# ---------------------------------------------------------------------------
# UAVGuard
# ---------------------------------------------------------------------------

def build_uav():
    data = json.loads((MATURE / "articles-UAVGuard" / "outputs" / "results.json").read_text(encoding="utf-8"))
    dest = ROOT / "uavguard-upload" / "برای-ثبت"
    figs = copy_figs(ROOT / "uavguard-upload" / "figures", dest, [f"f{i}.png" for i in range(1, 7)])
    det, ft, sev = data["detection"], data["fault_type"], data["severity"]
    h = data["healthy_only"]
    title = (
        "How Much Propeller-Fault Accuracy Survives an Unseen Recording or Rotor Condition? "
        "A Split-Protocol Audit on Public Laser-Doppler Vibration Data"
    )
    doc = new_doc()
    add_p(doc, title, bold=True, center=True, size=16)
    author_block(doc, "Research article prepared for Measurement")
    add_h(doc, "Abstract")
    add_p(
        doc,
        "Window-level classifiers of multirotor propeller damage often quote a high accuracy when the windows "
        "used for training and testing come from the same recording. Windows cut from one recording share the "
        "sensor, the mount and the rotor speed, so that number answers a different question from the one an "
        "inspector asks: will the classifier still work on a recording it has not seen, or at a damage severity "
        "it has not seen. This paper runs both questions on one public data set and reports both numbers.",
    )
    add_p(
        doc,
        f"The data are the offboard laser-Doppler vibrometry recordings of UAV propeller faults deposited at "
        f"Zenodo (DOI {data['dataset']['doi']}). The audit uses {data['dataset']['n_recordings']} recordings and "
        f"{data['dataset']['n_windows']} non-overlapping windows of 400 samples. Features of each window are the "
        "logarithm of the root-mean-square, kurtosis, skewness, crest factor and shape factor of the primary "
        "channel, the dominant frequency bin, the spectral centroid, 20 logarithmic spectral-band energies, and "
        "the root-mean-square of every channel. The classifier is a class-balanced random forest of 200 trees. "
        "A class-balanced logistic regression is the reference for detection under a random split.",
    )
    per = det["leave_severity"]["per"]
    add_p(
        doc,
        f"For healthy-versus-faulty detection the pooled balanced accuracy is {det['random']['pooled']:.3f} "
        f"under stratified random windows (lowest fold {det['random']['min_fold']:.3f}), "
        f"{det['recording']['pooled']:.3f} when an entire recording is held out "
        f"(lowest fold {det['recording']['min_fold']:.3f}), and "
        f"{det['leave_severity']['mean']:.3f} as the mean of leave-one-severity-out. "
        f"The three severity hold-outs are {per[0]:.3f}, {per[1]:.3f} and {per[2]:.3f}: the mean hides a complete "
        "failure on one held-out severity. Fault-type balanced accuracy falls from "
        f"{ft['random']['pooled']:.3f} on random windows to {ft['recording']['pooled']:.3f} on unseen recordings. "
        f"Severity balanced accuracy falls from {sev['random']['pooled']:.3f} to {sev['recording']['pooled']:.3f}. "
        f"A healthy-only nearest-neighbour threshold aimed at a false-alarm rate of {h['target_far']:.1f} "
        f"produces a mean false-alarm rate of {h['mean_far']:.1f} and a mean detection rate of {h['mean_tpr']:.1f} "
        "on this collection. With only two healthy recordings the threshold does not control the false-alarm rate, "
        "and it is not reported as a certified monitor. The technical result is the gap between the split protocols.",
    )
    add_h(doc, "Keywords")
    add_p(doc, "propeller fault; laser Doppler vibrometry; UAV; domain shift; balanced accuracy; measurement audit")

    add_h(doc, "1. Introduction")
    add_p(
        doc,
        "A damaged propeller changes the vibration of a multirotor. A classifier trained on short windows can "
        "look almost solved when every test window has neighbours from the same recording in the training set. "
        "The recording is then a confounder: amplitude, a resonance of the rig, and the rotor speed can separate "
        "the classes without the damage mechanism itself travelling to the next recording. Measurement claims "
        "for this kind of sensor need the unit of the split written next to the accuracy.",
    )
    add_p(
        doc,
        "The study uses one public laser-Doppler set and three split protocols that are defined before the "
        "accuracies are read: random windows, held-out recordings, and held-out severity labels. A fourth "
        "calculation asks whether a threshold fit on healthy windows alone holds a stated false-alarm rate. "
        "The paper’s contribution is the comparison of those protocols on a fixed feature table.",
    )

    add_h(doc, "2. Data")
    add_p(
        doc,
        f"Recordings are taken from “Offboard laser Doppler vibrometry dataset for UAV propeller fault diagnosis” "
        f"(DOI {data['dataset']['doi']}, {data['dataset']['url']}). "
        f"The run used here retains {data['dataset']['n_recordings']} recordings and cuts each of them into "
        f"non-overlapping windows of 400 samples with a hop of 400 samples, giving {data['dataset']['n_windows']} windows. "
        "Each recording carries a health label, a fault-type label (three fault classes on damaged propellers) "
        "and a severity label. Healthy recordings are severity 0 for the severity-hold-out protocol. "
        "The set is a ground-test vibrometry collection. It is not an in-flight fleet record.",
    )
    add_fig(doc, figs[0], "Figure 1. Split-protocol audit: windows, features, and the three evaluation units.")

    add_h(doc, "3. Methods")
    add_h(doc, "3.1 Features", level=2)
    add_p(
        doc,
        "The primary channel of each window is mean-centred. From that channel the feature vector stores "
        "log root-mean-square, kurtosis and skewness of the standardised signal, crest factor (peak absolute "
        "value over root-mean-square), and shape factor (root-mean-square over mean absolute value). "
        "A power spectrum is formed from the real FFT, normalised to sum to one. Twenty logarithmic band "
        "energies are taken on equal index bins of that spectrum, together with the index of the dominant bin "
        "and the spectral centroid. The root-mean-square of every raw channel is appended. No rotor-speed "
        "sensor and no tachometer are used. Severity and recording identity enter only as split labels, not as features.",
    )
    add_h(doc, "3.2 Classifiers and protocols", level=2)
    add_p(
        doc,
        "The main classifier is a random forest of 200 trees with balanced class weights and a fixed random seed. "
        "Detection under a random split is repeated with a standardised logistic regression, also with balanced "
        "class weights, as a linear reference. Balanced accuracy is the mean of the per-class recall, so a "
        "majority class cannot by itself produce a high score.",
    )
    add_p(
        doc,
        "Random-window evaluation is stratified five-fold cross-validation. Recording evaluation is group "
        "five-fold cross-validation on the recording identifier, so every window of a test recording is absent "
        "from training. Leave-one-severity-out trains on all severities except one and tests on the held-out "
        "severity, including the healthy label as severity 0, and reports both the mean and the three separate "
        "scores. Fault-type and severity classifiers are trained only on faulty windows.",
    )
    add_p(
        doc,
        "The healthy-only detector fits a five-neighbour distance on healthy training windows after standardisation. "
        "The threshold is the empirical quantile of those distances on a healthy calibration slice, set for a "
        f"target false-alarm rate of {h['target_far']:.1f}. When at least two healthy recordings exist, one healthy "
        "recording is held out for the false-alarm estimate. The reported means use "
        f"{h['n_rep']} repetitions. A false-alarm rate near one means the threshold does not transfer.",
    )
    add_fig(doc, figs[1], "Figure 2. Smoothed spectra by health and fault class.")
    add_fig(doc, figs[2], "Figure 3. Signal amplitude by fault and severity recording.")

    add_h(doc, "4. Results")
    add_table(
        doc,
        ["Task", "Protocol", "Balanced accuracy", "Lowest fold or hold-out"],
        [
            ["Detection", "Random windows", f"{det['random']['pooled']:.3f}", f"{det['random']['min_fold']:.3f}"],
            ["Detection", "Unseen recording", f"{det['recording']['pooled']:.3f}", f"{det['recording']['min_fold']:.3f}"],
            ["Detection", "Leave-one-severity mean", f"{det['leave_severity']['mean']:.3f}", ", ".join(f"{v:.3f}" for v in per)],
            ["Detection", "Logistic, random windows", f"{det['logistic_random']['pooled']:.3f}", f"{det['logistic_random']['min_fold']:.3f}"],
            ["Fault type", "Random windows", f"{ft['random']['pooled']:.3f}", f"{ft['random']['min_fold']:.3f}"],
            ["Fault type", "Unseen recording", f"{ft['recording']['pooled']:.3f}", f"{ft['recording']['min_fold']:.3f}"],
            ["Severity", "Random windows", f"{sev['random']['pooled']:.3f}", f"{sev['random']['min_fold']:.3f}"],
            ["Severity", "Unseen recording", f"{sev['recording']['pooled']:.3f}", f"{sev['recording']['min_fold']:.3f}"],
        ],
    )
    add_p(
        doc,
        "Table 1. Balanced accuracy by task and split. The leave-one-severity cell lists the three hold-out scores, not a minimum fold.",
        italic=True, size=11,
    )
    add_p(
        doc,
        f"Random-window detection at {det['random']['pooled']:.3f} and the logistic reference at "
        f"{det['logistic_random']['pooled']:.3f} agree with each other. Both are random-window numbers. "
        f"Holding out the recording lowers detection to {det['recording']['pooled']:.3f}, with a lowest fold of "
        f"{det['recording']['min_fold']:.3f}. The severity protocol is sharper: one of the three hold-outs has "
        f"balanced accuracy {per[0]:.3f} and the other two have {per[1]:.3f} and {per[2]:.3f}. "
        f"Quoting only the mean {det['leave_severity']['mean']:.3f} would hide the hold-out that fails.",
    )
    add_p(
        doc,
        f"Fault type is the task that moves the most. Random windows give {ft['random']['pooled']:.3f} "
        f"(lowest fold {ft['random']['min_fold']:.3f}). Unseen recordings give {ft['recording']['pooled']:.3f}, "
        f"and the lowest recording fold is {ft['recording']['min_fold']:.3f}. Severity classification moves from "
        f"{sev['random']['pooled']:.3f} to {sev['recording']['pooled']:.3f}, with a recording fold at "
        f"{sev['recording']['min_fold']:.3f}. A fault-type or severity claim made from a random split of these "
        "windows is not a claim about a new recording.",
    )
    add_fig(doc, figs[3], "Figure 4. Detection balanced accuracy under random windows, unseen recordings, and leave-one-severity-out.")
    add_fig(doc, figs[4], "Figure 5. Fault-type and severity balanced accuracy under random windows and recording hold-out.")
    add_p(
        doc,
        f"The healthy-only nearest-neighbour rule, over {h['n_rep']} repetitions and a target false-alarm rate of "
        f"{h['target_far']:.1f}, has mean false-alarm rate {h['mean_far']:.1f} and mean true-positive rate {h['mean_tpr']:.1f}. "
        "Both the healthy windows that were held out and the faulty windows fall beyond the threshold. "
        "The rule flags everything. It does not provide a false-alarm guarantee on this collection, which contains "
        "only two healthy recordings. Figure 6 shows that behaviour. The figure is included so that a conformal "
        "or healthy-only threshold is not inferred from the classification table.",
    )
    add_fig(doc, figs[5], "Figure 6. Healthy-only nearest-neighbour false-alarm behaviour. The target rate is not achieved.")

    add_h(doc, "5. Discussion")
    add_p(
        doc,
        "The measurement that this data set can support depends on the split. A detection balanced accuracy "
        f"near {det['random']['pooled']:.2f} describes windows drawn from recordings that also supplied the training "
        f"windows. A detection balanced accuracy near {det['recording']['pooled']:.2f} is the figure for a recording "
        "identifier that was held out. Fault type and severity, which look strong under a random split, fall to "
        "about 0.40 when the recording is held out. One severity hold-out fails completely. Those four statements "
        "are the result. They are properties of this Zenodo collection and this feature set.",
    )
    add_p(
        doc,
        "The collection is small: 121 windows and 11 recordings, and only two of the recordings are healthy. "
        "Group folds are therefore coarse, and the healthy-only false-alarm estimate is under-powered. "
        "Windows are non-overlapping, which removes one source of leakage, and it also keeps the sample small. "
        "No flight regime, payload, or wind condition is in the files. Rotor speed enters only through the "
        "severity and recording labels that define the splits. A larger ground-test library could move every "
        "number in Table 1. The audit does not claim a fleet diagnostic.",
    )

    add_h(doc, "6. Conclusions")
    add_p(
        doc,
        "On the public offboard laser-Doppler propeller set, random-window balanced accuracy overstates what "
        "an unseen recording and an unseen severity support. Detection falls from 0.932 to 0.758 when the "
        "recording is held out, and one severity hold-out falls to 0. Fault-type accuracy falls from 0.929 to "
        "0.404, and severity accuracy from 0.889 to 0.414. A healthy-only distance threshold aimed at a "
        "false-alarm rate of 0.1 does not control that rate. Reports of propeller-fault vibration classifiers "
        "should state the split unit beside the accuracy.",
    )
    add_h(doc, "Data and code")
    add_p(
        doc,
        f"Data: {data['dataset']['url']} (DOI {data['dataset']['doi']}). "
        "Code and outputs/results.json: https://github.com/parsasohrab1/articles-UAVGuard.",
    )
    add_h(doc, "References")
    for ref in [
        "Al-Haddad, L. Offboard laser Doppler vibrometry dataset for UAV propeller fault diagnosis. Zenodo, 2026. https://doi.org/10.5281/zenodo.21203159",
        "Brodersen, K.H., Ong, C.S., Stephan, K.E., Buhmann, J.M. The balanced accuracy and its posterior distribution. Proceedings of ICPR, 2010.",
        "Vovk, V., Gammerman, A., Shafer, G. Algorithmic Learning in a Random World. Springer, 2005.",
    ]:
        add_p(doc, ref, space_after=4)
    save(doc, dest / "UAVGuard-Measurement-manuscript.docx")

    short_doc(dest / "abstract.docx", "Abstract", [
        title,
        f"{AUTHOR}, {AFFIL}. {EMAIL}",
        f"On {data['dataset']['n_windows']} windows from {data['dataset']['n_recordings']} public laser-Doppler "
        "recordings of UAV propellers, a balanced random forest reaches detection balanced accuracy 0.932 when "
        "windows are split at random, 0.758 when a whole recording is held out, and a leave-one-severity mean of "
        "0.667 whose three hold-outs are 0, 1 and 1. Fault-type accuracy falls from 0.929 to 0.404, and severity "
        "accuracy from 0.889 to 0.414, under the recording hold-out. A healthy-only distance threshold aimed at "
        "a false-alarm rate of 0.1 yields a false-alarm rate of 1 on this set and is not a certified monitor.",
    ])
    short_doc(dest / "highlights.docx", "Highlights", [
        "One public LDV set, 11 recordings and 121 windows.",
        "Detection accuracy falls from 0.932 to 0.758 off-recording.",
        "One severity hold-out has detection accuracy 0.",
        "Fault-type accuracy falls from 0.929 to 0.404.",
        "A healthy-only threshold does not hold its false-alarm target.",
    ])
    short_doc(dest / "keywords.docx", "Keywords", [
        "propeller fault; laser Doppler vibrometry; UAV; domain shift; balanced accuracy; measurement audit",
    ])
    cover(
        dest / "cover-letter.docx",
        "Measurement",
        title,
        "ADVEI-D-26-14095",
        "Advanced Engineering Informatics",
        "Measurement is the appropriate home because the contribution is a sensor-data audit: the same vibration "
        "feature table supports different accuracies under a random-window split, a recording hold-out, and a severity hold-out.",
        [
            "UAVGuard-Measurement-manuscript.docx",
            "highlights.docx",
            "abstract.docx",
            "keywords.docx",
            "declaration.docx",
            "cover-letter.docx",
            "figures/f1.png … figures/f6.png",
        ],
    )
    declaration(
        dest / "declaration.docx",
        "ADVEI-D-26-14095",
        f"Zenodo DOI {data['dataset']['doi']}, {data['dataset']['url']}.",
        "https://github.com/parsasohrab1/articles-UAVGuard",
    )
    (dest / "00-بردار-برای-ثبت.txt").write_text(
        "\n".join([
            "UAVGuard — برای ثبت",
            "رد قبلی: ADVEI-D-26-14095 (Advanced Engineering Informatics، ۱ دسامبر ۲۰۲۶)",
            "دلیل رد: نوآوری کافی برای آن ژورنال نداشت.",
            "کار انجام‌شده: دست‌نوشته از pipeline و outputs/results.json ریپوی articles-UAVGuard نوشته شد.",
            "عددها: تشخیص ۰٫۹۳۲ (پنجره تصادفی) در برابر ۰٫۷۵۸ (ضبط دیده‌نشده)؛ یکی از سه شدت دقیقاً ۰؛",
            "نوع عیب ۰٫۹۲۹ به ۰٫۴۰۴؛ آستانهٔ فقط-سالم نرخ هشدار غلط را نگه نمی‌دارد (۱٫۰ در برابر هدف ۰٫۱).",
            "",
            "ژورنال مقصد: Measurement",
            "پورتال: https://www.editorialmanager.com/meas/",
            "نوع مقاله: Research paper",
            "توجه: مقالهٔ HydroGuard با شناسه MEAS-D-26-26460 همین ژورنال است و موضوع دیگری است. این فایل را به آن پرونده وصل نکن.",
            "",
            "قبل از Approve: ADVEI-D-26-14095 باید در پورتال بسته باشد و پیش‌نویس انتقال باز نماند.",
            "",
            "فایل‌ها:",
            "UAVGuard-Measurement-manuscript.docx",
            "cover-letter.docx  abstract.docx  highlights.docx  keywords.docx  declaration.docx",
            "figures/",
            "",
            f"نویسنده: {AUTHOR}",
            f"وابستگی: {AFFIL}",
            f"ایمیل: {EMAIL}",
        ]),
        encoding="utf-8",
    )
    return dest


# ---------------------------------------------------------------------------
# GridGuard
# ---------------------------------------------------------------------------

def gget(data, direction, beta, clf, rule, key):
    block = data["graded_shift"][direction]
    key_b = f"{float(beta):.1f}"
    return block[key_b][clf][rule][key]


def build_grid():
    data = json.loads((MATURE / "articles-GridGuard" / "outputs" / "results.json").read_text(encoding="utf-8"))
    dest = ROOT / "gridguard-upload" / "برای-ثبت"
    figs = copy_figs(ROOT / "gridguard-upload" / "figures", dest, [f"f{i}.png" for i in range(1, 8)])
    ns = data["no_shift"]
    title = (
        "Class-Conditional Reliability of Conformal Abstention for Power-Grid Stability Screening "
        "under Covariate Shift"
    )
    doc = new_doc()
    add_p(doc, title, bold=True, center=True, size=16)
    author_block(doc, "Research article prepared for Electric Power Systems Research")
    add_h(doc, "Abstract")
    add_p(
        doc,
        "A stability classifier that abstains when its conformal prediction set is not a singleton can be given "
        "a coverage target under exchangeability. Screening an operating point that was drawn under a different "
        "distribution of reaction time, price elasticity or consumption breaks that assumption. This paper "
        "compares three abstention rules on the public UCI electrical-grid stability simulation "
        f"({data['dataset']['n']} cases, unstable share {data['dataset']['unstable_share']:.3f}, "
        f"DOI {data['dataset']['doi']}). The miscoverage level is {data['alpha']:.2f}. "
        "Classifiers are logistic regression, gradient boosting, and a two-layer perceptron. "
        "Rules are class-wise split conformal, weighted pooled conformal, and weighted class-wise conformal. "
        "Weights are a logistic estimate of the density ratio between the calibration sample and the tilted test sample. "
        "Each figure is a mean over 12 repetitions with a 3000/3000/4000 train, calibration and pool split.",
    )
    add_p(
        doc,
        f"With no tilt, class-wise coverage is {ns['logistic']['coverage']:.3f}, {ns['gb']['coverage']:.3f} and "
        f"{ns['mlp']['coverage']:.3f} for the three classifiers, against a target of 0.95. "
        f"Referral rates are {ns['logistic']['referred']:.3f}, {ns['gb']['referred']:.3f} and {ns['mlp']['referred']:.3f}. "
        "Under a reaction-time tilt with β = 2, unweighted class-wise coverage of the stable class falls to "
        f"{gget(data,'reaction_time',2,'logistic','classwise','coverage_stable'):.3f} (logistic) and "
        f"{gget(data,'reaction_time',2,'mlp','classwise','coverage_stable'):.3f} (perceptron). "
        "Weighted pooled conformal falls further on the stable class, to "
        f"{gget(data,'reaction_time',2,'logistic','weighted_pooled','coverage_stable'):.3f} for logistic regression, "
        "because the pooled quantile follows the larger unstable class. Weighted class-wise conformal restores "
        f"stable-class coverage to {gget(data,'reaction_time',2,'logistic','weighted_classwise','coverage_stable'):.3f}, "
        f"{gget(data,'reaction_time',2,'gb','weighted_classwise','coverage_stable'):.3f} and "
        f"{gget(data,'reaction_time',2,'mlp','weighted_classwise','coverage_stable'):.3f}. "
        "The same rule raises the rate at which an unstable case is called stable as a singleton. "
        "On a disjoint reaction-time range the weighted class-wise gradient-boosting rule refers every test point "
        f"(referral {data['disjoint']['referred']:.2f}, mean set size {data['disjoint']['mean_size']:.2f}). "
        "It abstains outside the calibration range. The study is a simulation on one four-node benchmark.",
    )
    add_h(doc, "Keywords")
    add_p(doc, "power system stability; conformal prediction; covariate shift; selective classification; abstention")

    add_h(doc, "1. Introduction")
    add_p(
        doc,
        "Learned screening of small-signal stability can label an operating point as stable or unstable in "
        "milliseconds. Accuracy does not say which of those labels may be automated. Split conformal prediction "
        "builds a set of labels whose coverage is controlled when the calibration points and the test points are "
        "exchangeable. A shift in reaction time, price elasticity or power consumption removes exchangeability. "
        "Pooled coverage can stay near the nominal level while the stable class, which is the smaller class in "
        "this benchmark, falls well below it. The quantity an operator needs is the coverage of each class, the "
        "referral rate, and the rate at which an unstable point is returned as a singleton stable decision.",
    )
    add_p(
        doc,
        "The comparison uses one public simulated data set and three rules that differ only in how the quantile "
        "is formed. The paper reports which rule holds class-conditional coverage as a designed tilt grows, and "
        "what that rule does to unsafe automation and to referral.",
    )

    add_h(doc, "2. Data and methods")
    add_h(doc, "2.1 Data and classifiers", level=2)
    add_p(
        doc,
        f"The UCI Electrical Grid Stability Simulated Data set has {data['dataset']['n']} operating points on a "
        f"four-node network ({data['dataset']['url']}). The unstable share is {data['dataset']['unstable_share']:.3f}. "
        "Features are the reaction times (tau), the price-elasticity coefficients (g) and the consumption values (p) "
        "stored with the set. Three classifiers are trained: logistic regression with standardised inputs; "
        "gradient boosting with a fixed seed; and a perceptron with two hidden layers of 64 units, early stopping, "
        "and a maximum of 200 iterations, also on standardised inputs. Point accuracy is recorded only for the "
        "exchangeable split. The screening decision itself is the prediction set.",
    )
    add_h(doc, "2.2 Conformal rules", level=2)
    add_p(
        doc,
        f"The nonconformity score of a labelled calibration point is one minus the predicted probability of its "
        f"true class. For a miscoverage level α = {data['alpha']:.2f}, the quantile includes the usual extra unit "
        "of weight for the test point: calibration scores are sorted, weights are cumulated, and the smallest "
        "score whose cumulative weight reaches (1 − α) times (total calibration weight + 1) is the threshold. "
        "A label enters the prediction set when one minus its predicted probability is at most the threshold.",
    )
    add_p(
        doc,
        "The class-wise rule computes that quantile inside each true class and applies the class threshold to "
        "that class’s score. The pooled rule uses one quantile for every class. Weighted versions replace equal "
        "weights by a density-ratio estimate. A logistic regression is trained to separate calibration features "
        "from test features; if p is its predicted probability that a calibration point looks like a test point, "
        "the weight is p / (1 − p), clipped away from 0 and 1. Weighted class-wise quantiles use those weights "
        "inside each class. A case is referred when the set is empty or contains both labels. A case is an "
        "unsafe automation when the set is the singleton {stable} and the true label is unstable. Coverage is "
        "the fraction of cases whose true label sits in the set, overall and inside each class.",
    )
    add_h(doc, "2.3 Shifts", level=2)
    add_p(
        doc,
        "Each repetition draws a training slice of 3000 points, a calibration slice of 3000, and a pool of the "
        "rest. Twelve repetitions are averaged. The no-shift test uses 4000 points from a permutation of the "
        "whole set. A graded tilt standardises a direction — mean reaction time, mean price elasticity, or "
        "minus mean consumption — and resamples 4000 pool points with probability proportional to exp(β z), "
        "for β in {0, 1, 2}. The disjoint test trains and calibrates gradient boosting on reaction-time scores "
        "at or below the 60th percentile and tests on scores at or above the 80th percentile, again with "
        "density-ratio class-wise weights. There is no field PMU or SCADA stream in the study.",
    )
    add_fig(doc, figs[0], "Figure 1. Pipeline: classifier, calibration quantile, tilt, and class-conditional metrics.")

    add_h(doc, "3. Results")
    add_h(doc, "3.1 Exchangeable split", level=2)
    add_table(
        doc,
        ["Classifier", "Accuracy", "Coverage", "Stable cov.", "Unstable cov.", "Referral", "Unsafe"],
        [
            ["Logistic", f"{ns['logistic']['accuracy']:.3f}", f"{ns['logistic']['coverage']:.3f}",
             f"{ns['logistic']['coverage_stable']:.3f}", f"{ns['logistic']['coverage_unstable']:.3f}",
             f"{ns['logistic']['referred']:.3f}", f"{ns['logistic']['unstable_called_stable']:.3f}"],
            ["Gradient boosting", f"{ns['gb']['accuracy']:.3f}", f"{ns['gb']['coverage']:.3f}",
             f"{ns['gb']['coverage_stable']:.3f}", f"{ns['gb']['coverage_unstable']:.3f}",
             f"{ns['gb']['referred']:.3f}", f"{ns['gb']['unstable_called_stable']:.3f}"],
            ["Perceptron", f"{ns['mlp']['accuracy']:.3f}", f"{ns['mlp']['coverage']:.3f}",
             f"{ns['mlp']['coverage_stable']:.3f}", f"{ns['mlp']['coverage_unstable']:.3f}",
             f"{ns['mlp']['referred']:.3f}", f"{ns['mlp']['unstable_called_stable']:.3f}"],
        ],
    )
    add_p(
        doc,
        "Table 1. Class-wise split conformal prediction with no designed tilt. Means of 12 repetitions. "
        "Unsafe is the share of all test points that are unstable and returned as a singleton stable set. "
        "The nominal coverage target is 0.95.",
        italic=True, size=11,
    )
    add_p(
        doc,
        f"Overall coverage sits at the target for all three classifiers. The perceptron has the highest point "
        f"accuracy ({ns['mlp']['accuracy']:.3f}) and the lowest referral ({ns['mlp']['referred']:.3f}). "
        f"Logistic regression refers {ns['logistic']['referred']:.3f} of points to reach a similar coverage. "
        f"Unsafe automation stays near {ns['mlp']['unstable_called_stable']:.3f} even for the strongest classifier. "
        "Exchangeability is the setting in which the class-wise rule does what it is constructed to do.",
    )
    add_fig(doc, figs[1], "Figure 2. Class-wise coverage without a designed shift.")

    add_h(doc, "3.2 Reaction-time and price-elasticity tilts", level=2)
    add_p(
        doc,
        "Table 2 keeps the two tilts that move stable-class coverage, at β = 2, and all three rules. "
        "Consumption tilts are milder and are summarised after the table.",
    )

    def shift_rows(direction):
        rows = []
        names = [("logistic", "Logistic"), ("gb", "Grad. boost."), ("mlp", "Perceptron")]
        rules = [("classwise", "Class-wise"), ("weighted_pooled", "Wt. pooled"), ("weighted_classwise", "Wt. class-wise")]
        for ck, cn in names:
            for rk, rn in rules:
                rows.append([
                    direction, cn, rn,
                    f"{gget(data, direction, 2.0, ck, rk, 'coverage'):.3f}",
                    f"{gget(data, direction, 2.0, ck, rk, 'coverage_stable'):.3f}",
                    f"{gget(data, direction, 2.0, ck, rk, 'coverage_unstable'):.3f}",
                    f"{gget(data, direction, 2.0, ck, rk, 'referred'):.3f}",
                    f"{gget(data, direction, 2.0, ck, rk, 'unstable_called_stable'):.3f}",
                ])
        return rows

    add_table(
        doc,
        ["Tilt", "Model", "Rule", "Cov.", "Stable", "Unstable", "Referral", "Unsafe"],
        shift_rows("reaction_time") + shift_rows("price_elasticity"),
    )
    add_p(
        doc,
        "Table 2. Graded covariate shift at β = 2. Stable and Unstable are class-conditional coverages. "
        "Unsafe is the share of test points that are unstable and automated as stable.",
        italic=True, size=11,
    )
    add_p(
        doc,
        "Two patterns are stable across the table. First, a single pooled weighted quantile protects the "
        "unstable class and gives up the stable class. At reaction-time β = 2 the logistic stable-class coverage "
        f"is {gget(data,'reaction_time',2,'logistic','weighted_pooled','coverage_stable'):.3f} under weighted pooling "
        f"and {gget(data,'reaction_time',2,'logistic','classwise','coverage_stable'):.3f} under unweighted class-wise "
        "thresholds. Overall coverage still looks acceptable because most points are unstable. "
        "Second, weighted class-wise thresholds bring stable-class coverage back near 0.95, and they increase "
        "unsafe singleton decisions. For logistic regression on the reaction-time tilt the unsafe rate moves from "
        f"{gget(data,'reaction_time',2,'logistic','classwise','unstable_called_stable'):.3f} (class-wise) to "
        f"{gget(data,'reaction_time',2,'logistic','weighted_classwise','unstable_called_stable'):.3f} "
        "(weighted class-wise). The same exchange appears on the price-elasticity tilt: logistic stable-class "
        f"coverage is {gget(data,'price_elasticity',2,'logistic','classwise','coverage_stable'):.3f} without weights "
        f"and {gget(data,'price_elasticity',2,'logistic','weighted_classwise','coverage_stable'):.3f} with class-wise "
        f"weights, while referral rises from "
        f"{gget(data,'price_elasticity',2,'logistic','classwise','referred'):.3f} to "
        f"{gget(data,'price_elasticity',2,'logistic','weighted_classwise','referred'):.3f}.",
    )
    add_p(
        doc,
        "The consumption tilt does not reproduce this collapse. At β = 2, unweighted class-wise stable coverage "
        f"remains {gget(data,'consumption',2,'logistic','classwise','coverage_stable'):.3f}, "
        f"{gget(data,'consumption',2,'gb','classwise','coverage_stable'):.3f} and "
        f"{gget(data,'consumption',2,'mlp','classwise','coverage_stable'):.3f}. "
        "A shift along a direction that is weakly tied to the label is a different test from a shift along reaction time.",
    )
    add_fig(doc, figs[2], "Figure 3. Stable-class coverage under a reaction-time tilt with β = 2.")
    add_fig(doc, figs[3], "Figure 4. Stable-class coverage under a price-elasticity tilt with β = 2.")
    add_fig(doc, figs[4], "Figure 5. Referral rate when class-wise weighting is applied.")
    add_fig(doc, figs[6], "Figure 6. Stable-class coverage across classifiers and rules.")

    add_h(doc, "3.3 Disjoint reaction-time range", level=2)
    d = data["disjoint"]
    add_p(
        doc,
        f"When gradient boosting is calibrated on the lower 60 percent of the reaction-time score and tested on "
        f"the upper tail, above the 80th percentile, weighted class-wise sets have coverage {d['coverage']:.2f}, "
        f"stable-class coverage {d['coverage_stable']:.2f}, referral {d['referred']:.2f}, mean set size "
        f"{d['mean_size']:.2f}, and unsafe rate {d['unstable_called_stable']:.2f} "
        f"(mean test count {d['n_test']:.0f}). Coverage is complete because every set contains both labels. "
        "The rule makes no automated stability decision on that tail. That is the behaviour a screening rule "
        "should show when the test margin lies outside the calibration range, and it is a different outcome "
        "from a pooled accuracy number on a random split.",
    )
    add_fig(doc, figs[5], "Figure 7. Disjoint-range behaviour of the weighted class-wise rule: full referral.")

    add_h(doc, "4. Discussion")
    add_p(
        doc,
        "The technical content of the comparison is the split between overall coverage and stable-class coverage, "
        "and the split between stable-class coverage and unsafe automation. On this benchmark a pooled rule can "
        "be quoted as “about 95 percent coverage” while missing most stable points under a strong reaction-time "
        "or price tilt. Repairing the stable class with a class-wise weighted quantile spends some of the "
        "unstable-class protection: more unstable points become singleton stable decisions. Referral is the "
        "third term. On the disjoint tail the weighted class-wise rule spends all of its decisions on referral. "
        "A deployment choice is which of those three rates is allowed to move.",
    )
    add_p(
        doc,
        "The limits are part of the result. The network is the four-node UCI simulation. Tilts reweight the same "
        "feature generator; they are not a change of topology, protection settings, or an unseen contingency. "
        "Density-ratio weights are estimated by a logistic classifier and can be wrong when the tilt is not a "
        "smooth reweighting. Twelve repetitions fix the seed protocol; they are not a utility-scale sample. "
        "No operator study is included. The paper does not claim a phasor-measurement deployment.",
    )

    add_h(doc, "5. Conclusions")
    add_p(
        doc,
        "On the UCI four-node stability set, class-wise conformal abstention holds a coverage near 0.95 for "
        "logistic regression, gradient boosting and a perceptron when the test sample is exchangeable with "
        "calibration. Under a reaction-time or price-elasticity tilt of β = 2, pooled weighting lets stable-class "
        "coverage fall as low as 0.32, and class-wise weighting restores it near the nominal level at the cost "
        "of a higher unsafe-automation rate and, on a disjoint reaction-time range, a complete refusal to decide. "
        "Stability screening with conformal abstention should publish class-conditional coverage, referral and "
        "unsafe automation together.",
    )
    add_h(doc, "Data and code")
    add_p(
        doc,
        f"Data: {data['dataset']['url']} (DOI {data['dataset']['doi']}). "
        "Code and outputs/results.json: https://github.com/parsasohrab1/articles-GridGuard.",
    )
    add_h(doc, "References")
    for ref in [
        "Arzamasov, V. Electrical Grid Stability Simulated Data. UCI Machine Learning Repository, 2018. https://doi.org/10.24432/C5PG66",
        "Vovk, V., Gammerman, A., Shafer, G. Algorithmic Learning in a Random World. Springer, 2005.",
        "Tibshirani, R.J., Foygel Barber, R., Candes, E.J., Ramdas, A. Conformal prediction under covariate shift. Advances in Neural Information Processing Systems, 2019.",
        "Romano, Y., Sesia, M., Candes, E.J. Classification with valid and adaptive coverage. Advances in Neural Information Processing Systems, 2020.",
    ]:
        add_p(doc, ref, space_after=4)
    save(doc, dest / "GridGuard-EPSR-manuscript.docx")

    short_doc(dest / "abstract.docx", "Abstract", [
        title, f"{AUTHOR}, {AFFIL}. {EMAIL}",
        "Class-wise, weighted pooled, and weighted class-wise conformal abstention are compared on 10,000 "
        "simulated four-node stability cases (UCI). With no tilt, class-wise coverage is about 0.95 for logistic "
        "regression, gradient boosting and a perceptron. At a reaction-time tilt β = 2, weighted pooling drops "
        "logistic stable-class coverage to 0.323, while weighted class-wise thresholds restore it to 0.926 and "
        "raise the rate of unstable points automated as stable. On a disjoint reaction-time range the weighted "
        "class-wise rule refers every test point. The benchmark is one public simulation.",
    ])
    short_doc(dest / "highlights.docx", "Highlights", [
        "Three conformal abstention rules on 10,000 stability cases.",
        "Exchangeable class-wise coverage stays near the 0.95 target.",
        "Pooled weights drop stable-class coverage to 0.32 under tilt.",
        "Class-wise weights restore stable coverage and raise unsafe calls.",
        "Outside the calibration range the rule refers every test point.",
    ])
    short_doc(dest / "keywords.docx", "Keywords", [
        "power system stability; conformal prediction; covariate shift; selective classification; abstention",
    ])
    cover(
        dest / "cover-letter.docx",
        "Electric Power Systems Research",
        title,
        "ADVEI-D-26-14101",
        "Advanced Engineering Informatics",
        "Electric Power Systems Research is the appropriate home because the contribution is a power-system "
        "screening result: which abstention rule holds class-conditional coverage of stability labels when reaction "
        "time or price elasticity is tilted, and what that rule does to unsafe automation.",
        [
            "GridGuard-EPSR-manuscript.docx",
            "highlights.docx", "abstract.docx", "keywords.docx", "declaration.docx", "cover-letter.docx",
            "figures/f1.png … figures/f7.png",
        ],
    )
    declaration(
        dest / "declaration.docx",
        "ADVEI-D-26-14101",
        f"UCI Electrical Grid Stability Simulated Data, DOI {data['dataset']['doi']}.",
        "https://github.com/parsasohrab1/articles-GridGuard",
    )
    (dest / "00-بردار-برای-ثبت.txt").write_text(
        "\n".join([
            "GridGuard — برای ثبت",
            "رد قبلی: ADVEI-D-26-14101 (Advanced Engineering Informatics، ۱ دسامبر ۲۰۲۶)",
            "دلیل رد: نوآوری کافی برای آن ژورنال نداشت.",
            "کار انجام‌شده: دست‌نوشته از conformal.py و outputs/results.json ریپوی articles-GridGuard نوشته شد.",
            "جدول β=۲ برای زمان واکنش و کشش قیمت، سه مدل و سه قاعده، داخل متن است.",
            "نتیجهٔ فنی: پوشش کلی می‌تواند نزدیک ۰٫۹۵ بماند در حالی که پوشش کلاس پایدار تا ۰٫۳۲ بیفتد؛",
            "وزن کلاس‌به‌کلاس پوشش را برمی‌گرداند و نرخ تصمیم ناامن را بالا می‌برد؛ خارج از بازه، ارجاع کامل است.",
            "",
            "ژورنال مقصد: Electric Power Systems Research",
            "پورتال: https://www.editorialmanager.com/epsr/",
            "نوع مقاله: Research paper",
            "",
            "قبل از Approve: در پورتال AEI مطمئن شو ADVEI-D-26-14101 بسته است",
            "و پیش‌نویس ناتمام EPSR از قبل باز نیست. اگر پیش‌نویس باز است، فایل‌های همین پوشه را در همان پیش‌نویس بگذار، ارسال دوم نساز.",
            "",
            "فایل‌ها:",
            "GridGuard-EPSR-manuscript.docx",
            "cover-letter.docx  abstract.docx  highlights.docx  keywords.docx  declaration.docx",
            "figures/",
            "",
            f"نویسنده: {AUTHOR}",
            f"وابستگی: {AFFIL}",
            f"ایمیل: {EMAIL}",
        ]),
        encoding="utf-8",
    )
    return dest


# ---------------------------------------------------------------------------
# CO2
# ---------------------------------------------------------------------------

def build_co2():
    ev = json.loads((MATURE / "articles-CO2Store" / "outputs" / "evidence.json").read_text(encoding="utf-8"))
    dest = ROOT / "co2-storage-upload" / "برای-ثبت"
    names = ["f1.png", "f2.png", "f3.png", "f4.png", "f5.png", "f6.png"]
    figs = copy_figs(ROOT / "co2-storage-upload" / "figures", dest, names)
    loco = ev["leave_one_country_out"]["by_country"]
    countries = sorted(loco, key=lambda c: -loco[c]["n"])
    loc = ev["local_recalibration"]
    aud, ridge, boost = ev["audit"], ev["ridge_random"], ev["boosting_random"]
    title = (
        "Do Screening Intervals Cross Borders? Record Consistency and Conformal Calibration "
        "of CO2 Storage Capacity in the European CO2StoP Database"
    )
    doc = new_doc()
    add_p(doc, title, bold=True, center=True, size=16)
    author_block(doc, "Research article prepared for the International Journal of Greenhouse Gas Control")
    add_h(doc, "Abstract")
    add_p(
        doc,
        "Regional screening of saline aquifers uses compiled storage-capacity figures whose recomputation from "
        "the stored volumetric inputs, and whose transfer from one country to another, are rarely measured on "
        "the same table. This paper does both measurements on the open CO2StoP compilation "
        f"(DOI {ev['doi']}). Of {ev['n_units_raw_positive_capacity']} units with a positive reported capacity, "
        f"{ev['n_analysis_units']} units in {ev['n_countries']} countries have area, thickness, porosity and CO2 density. "
        f"The volumetric audit, on {aud['n']} units that also store an efficiency factor, compares the reported "
        "capacity with A · h · r · φ · ρ · E · 10⁻³, in megatonnes, after percentages stored above 1.5 are converted "
        "to fractions. The median reported-to-recomputed ratio is "
        f"{aud['median_ratio']:.2f}. Only {aud['within_10pct']:.1%} of units agree within 10 percent, "
        f"{aud['within_factor_2']:.0%} agree within a factor of two, and the standard deviation of the base-10 "
        f"log ratio is {aud['sd_log10_ratio']:.3f}.",
    )
    add_p(
        doc,
        "A ridge regression on log area, log thickness, log porosity, log density, net-to-gross, depth, "
        "temperature and pressure, with absolute-residual split conformal intervals at miscoverage 0.10, "
        f"has random-split coverage {ridge['coverage']:.3f}, mean width {ridge['width']:.2f} decades and "
        f"mean absolute error {ridge['mae']:.3f} decades (20 seeds). Histogram gradient boosting is wider "
        f"({boost['width']:.2f} decades) and slightly less accurate. Leave-one-country-out coverage, weighted "
        f"by the number of units, is {ev['leave_one_country_out']['overall_coverage']:.3f}. "
        f"Hungary ({loco['HU']['n']} units) falls to {loco['HU']['coverage']:.3f} and Ireland "
        f"({loco['IE']['n']} units) to {loco['IE']['coverage']:.3f}. "
        "On countries with enough local rows to spare, a local residual quantile restores coverage near 0.90, "
        "while subtracting the local median residual leaves the interval width unchanged and often lowers coverage. "
        "A pooled European screening interval should not be copied into a country that was absent from calibration.",
    )
    add_h(doc, "Keywords")
    add_p(doc, "CO2 storage capacity; CO2StoP; saline aquifers; conformal prediction; data audit; domain shift")

    add_h(doc, "1. Introduction")
    add_p(
        doc,
        "Before a storage site is characterised in detail, screening compares many formations. The numbers in "
        "that comparison often come from a compiled database rather than from a new volumetric calculation. "
        "Two questions decide whether a compiled figure can be used outside the country that submitted it. "
        "The first is internal: does the stored capacity follow from the stored area, thickness, net-to-gross, "
        "porosity, CO2 density and efficiency. The second is statistical: if a model is calibrated on every "
        "country except one, do absolute-residual intervals still cover the held-out country at the nominal rate.",
    )
    add_p(
        doc,
        "Both questions are answered here on CO2StoP, with the formula, the sample counts, the country table "
        "and the local correction written so that a reader can recompute them. The paper applies split conformal "
        "intervals and a local residual margin. It does not propose a new capacity equation.",
    )

    add_h(doc, "2. Data and methods")
    add_h(doc, "2.1 Volumetric audit", level=2)
    add_p(
        doc,
        f"CO2StoP is read from Zenodo ({ev['doi']}). Units with non-positive reported capacity are removed "
        f"({ev['n_units_raw_positive_capacity']} remain). The analysis table keeps units that have area, gross "
        f"thickness, porosity and CO2 density ({ev['n_analysis_units']} units, {ev['n_countries']} countries). "
        "Zeros in numeric fields are treated as missing. The recomputed capacity in megatonnes is",
    )
    add_p(doc, "M = A · h · r · φ · ρ · E · 10⁻³", center=True)
    add_p(
        doc,
        "where A is area in km², h is thickness in m, r is net-to-gross, φ is porosity, ρ is CO2 density in kg/m³ "
        "and E is the storage efficiency. The factor 10⁻³ converts A(km²)·h(m)·ρ(kg/m³) into megatonnes when "
        "r = φ = E = 1. If r, φ or E is stored above 1.5 it is divided by 100 before use, because several source "
        "tables store those quantities as percentages. The audit ratio is the reported capacity divided by M. "
        "Agreement within 10 percent means the absolute base-10 log of the ratio is at most log10(1.1). "
        f"This ratio is defined for the {aud['n']} units that also contain an efficiency factor.",
    )
    add_h(doc, "2.2 Screening intervals", level=2)
    add_p(
        doc,
        "The screening target is the base-10 logarithm of reported capacity. Predictors are log10 area, "
        "log10 thickness, log10 porosity, log10 density, net-to-gross, depth, temperature and pressure. "
        "The primary model is ridge regression with penalty 1, after median imputation and standardisation. "
        "The comparison model is a histogram gradient boosting regressor with 150 iterations, learning rate 0.05 "
        "and maximum depth 3. For each of 20 seeds the fitting rows are split into a training part and a "
        "calibration part. The interval half-width is the split-conformal absolute residual quantile at "
        "miscoverage 0.10: residuals are sorted by absolute value and the rank is the ceiling of "
        "(n_cal + 1) · 0.90. Width is twice that quantile and is expressed in decades of capacity. "
        "Leave-one-country-out repeats the same construction with the held-out country as the test set, "
        "for countries with at least five units. Overall coverage is the unit-weighted mean of the country coverages.",
    )
    add_h(doc, "2.3 Local offset and local margin", level=2)
    add_p(
        doc,
        "Countries with at least 14 units are eligible for a local correction (10 local rows plus a test remainder). "
        "The ridge model is fit on the other countries, with a calibration slice for the pooled margin. "
        "Inside the target country, 200 draws hold out 10 units. Three intervals are scored on the remainder. "
        "The pooled interval uses the foreign residual quantile. The offset interval subtracts the median local "
        "residual from the prediction and keeps the foreign quantile, so the width does not change. "
        "The local-margin interval keeps the foreign prediction and replaces the quantile with the absolute-residual "
        "quantile of the 10 local residuals, again at miscoverage 0.10. Coverage, width and mean absolute error "
        "are averaged over the draws.",
    )
    add_fig(doc, figs[0], "Figure 1. Audit, random-split intervals, leave-one-country-out, and local margin.")

    add_h(doc, "3. Results")
    add_h(doc, "3.1 Can the stored capacity be recomputed?", level=2)
    add_p(
        doc,
        f"On {aud['n']} units the median ratio of reported to recomputed capacity is {aud['median_ratio']:.2f}. "
        f"The centre of the compilation is consistent with the volumetric product. The spread is not small: "
        f"{aud['within_10pct']:.1%} lie within 10 percent, {aud['within_factor_2']:.0%} lie within a factor of two, "
        f"and the standard deviation of log10(ratio) is {aud['sd_log10_ratio']:.3f}, a little more than half a decade. "
        "A median ratio of one is compatible with a large country-to-country scatter. Screening that treats every "
        "stored capacity as interchangeable with its own inputs will be right on the median unit and wrong by "
        "more than a factor of two on a quarter of the units.",
    )
    add_fig(doc, figs[1], "Figure 2. Units per country and the distribution of reported capacity.")
    add_fig(doc, figs[2], "Figure 3. Reported capacity against the volumetric recomputation.")
    add_fig(doc, figs[3], "Figure 4. Share of units reproducible within 10 percent, by country.")

    add_h(doc, "3.2 Random splits and held-out countries", level=2)
    add_table(
        doc,
        ["Model", "Coverage", "Width (decades)", "MAE (decades)", "Coverage 5th–95th"],
        [
            ["Ridge", f"{ridge['coverage']:.3f}", f"{ridge['width']:.2f}", f"{ridge['mae']:.3f}",
             f"{ridge['coverage_p05']:.3f}–{ridge['coverage_p95']:.3f}"],
            ["Gradient boosting", f"{boost['coverage']:.3f}", f"{boost['width']:.2f}", f"{boost['mae']:.3f}",
             f"{boost['coverage_p05']:.3f}–{boost['coverage_p95']:.3f}"],
        ],
    )
    add_p(
        doc,
        "Table 1. Random-split conformal screening of log10 capacity, miscoverage target 0.10, 20 seeds. "
        "The 5th and 95th percentiles are across seeds.",
        italic=True, size=11,
    )
    add_p(
        doc,
        f"Ridge coverage of {ridge['coverage']:.3f} matches the 0.90 target under a random split. "
        f"The interval is {ridge['width']:.2f} decades wide, so a point prediction is a coarse rank even when it is calibrated. "
        f"Boosting does not tighten the interval (width {boost['width']:.2f}, MAE {boost['mae']:.3f}). "
        f"Holding out a country lowers the unit-weighted coverage to "
        f"{ev['leave_one_country_out']['overall_coverage']:.3f}, with mean width "
        f"{ev['leave_one_country_out']['overall_width']:.2f} decades and MAE "
        f"{ev['leave_one_country_out']['overall_mae']:.3f}.",
    )
    add_table(
        doc,
        ["Country", "Units", "Coverage", "Width (decades)", "MAE (decades)"],
        [[c, loco[c]["n"], f"{loco[c]['coverage']:.3f}", f"{loco[c]['width']:.2f}", f"{loco[c]['mae']:.3f}"] for c in countries],
    )
    add_p(
        doc,
        "Table 2. Leave-one-country-out conformal coverage for countries with at least five analysis units. "
        "Coverage is the fraction of held-out units whose reported log capacity falls inside the interval built without that country.",
        italic=True, size=11,
    )
    add_p(
        doc,
        f"Spain ({loco['ES']['n']} units, coverage {loco['ES']['coverage']:.3f}), Slovenia "
        f"({loco['SI']['coverage']:.3f}) and Bulgaria ({loco['BG']['coverage']:.3f}) stay at or above the nominal level. "
        f"Slovakia, the second-largest block, is at {loco['SK']['coverage']:.3f}. "
        f"Ireland is at {loco['IE']['coverage']:.3f} with MAE {loco['IE']['mae']:.2f} decades. "
        f"Hungary is at {loco['HU']['coverage']:.3f} on {loco['HU']['n']} units, with MAE {loco['HU']['mae']:.2f} decades, "
        "inside an interval that is still about two decades wide. A European interval that is valid on a shuffled "
        "table does not cover Hungarian units. The country label is a real shift, not a cosmetic split.",
    )
    add_fig(doc, figs[4], "Figure 5. Leave-one-country-out coverage. The nominal target is 0.90.")

    add_h(doc, "3.3 Local margin versus a local offset", level=2)
    add_table(
        doc,
        ["Country", "Pooled cov.", "Offset cov.", "Local-margin cov.", "Pooled width", "Local width"],
        [
            [
                c,
                f"{loc[c]['pooled']['coverage']:.3f}",
                f"{loc[c]['offset']['coverage']:.3f}",
                f"{loc[c]['local_margin']['coverage']:.3f}",
                f"{loc[c]['pooled']['width']:.2f}",
                f"{loc[c]['local_margin']['width']:.2f}",
            ]
            for c in loc
        ],
    )
    add_p(
        doc,
        "Table 3. Local correction inside countries with enough units for 10 local residuals. "
        "Offset coverage uses the foreign interval width. Local width is the mean width of the local residual quantile. "
        "Means of 200 draws.",
        italic=True, size=11,
    )
    add_p(
        doc,
        f"Subtracting the local median residual does not repair coverage. In Spain it moves coverage from "
        f"{loc['ES']['pooled']['coverage']:.3f} to {loc['ES']['offset']['coverage']:.3f} and raises MAE from "
        f"{loc['ES']['pooled']['mae']:.3f} to {loc['ES']['offset']['mae']:.3f}, at the same width. "
        f"In Italy the offset moves coverage from {loc['IT']['pooled']['coverage']:.3f} to "
        f"{loc['IT']['offset']['coverage']:.3f}. The local residual quantile does change the width. "
        f"Slovakia rises from {loc['SK']['pooled']['coverage']:.3f} to {loc['SK']['local_margin']['coverage']:.3f} "
        f"while the width grows from {loc['SK']['pooled']['width']:.2f} to {loc['SK']['local_margin']['width']:.2f} decades. "
        f"Italy rises from {loc['IT']['pooled']['coverage']:.3f} to {loc['IT']['local_margin']['coverage']:.3f}. "
        f"Slovenia, already fully covered by the pooled interval (coverage {loc['SI']['pooled']['coverage']:.3f}, "
        f"width {loc['SI']['pooled']['width']:.2f}), becomes narrower under the local margin "
        f"(coverage {loc['SI']['local_margin']['coverage']:.3f}, width {loc['SI']['local_margin']['width']:.2f}). "
        "The correction that matches the miscoverage budget is a local margin. A bias shift with a foreign margin does not.",
    )
    add_fig(doc, figs[5], "Figure 6. Local offset against the local residual margin.")

    add_h(doc, "4. Discussion")
    add_p(
        doc,
        "The compilation can be used in two different ways, and the measurements separate them. As a check on "
        "data entry, the median unit is consistent with the volumetric product of its own fields, and half the "
        "units are within 10 percent. As a screening interval that is trained in one set of countries and applied "
        "in another, random-split calibration is misleading: Hungary and Ireland are far below the nominal "
        "coverage, and the interval that does travel is about two decades wide. Where a country can contribute "
        "about ten local capacities, those residuals should set the margin. They should not be used only to "
        "shift the point prediction.",
    )
    add_p(
        doc,
        "The limits follow from the table. CO2StoP is a European compilation of submitted volumetric estimates, "
        "not a set of injection histories. Countries with fewer than five units do not appear in the hold-out "
        "table. The local-margin experiment needs fourteen units and is reported for four countries. "
        "Efficiency, porosity and net-to-gross are rescaled when they are stored as percentages; a different "
        "cutoff would move the audit ratios. The conformal construction assumes exchangeability inside the "
        "calibration draw, which is the assumption the country hold-out is designed to break. "
        "No site characterisation and no dynamic capacity are claimed.",
    )

    add_h(doc, "5. Conclusions")
    add_p(
        doc,
        f"In CO2StoP, {aud['within_10pct']:.1%} of audited capacities match the volumetric product of their stored "
        f"inputs within 10 percent, and the median ratio is {aud['median_ratio']:.2f}. "
        f"Ridge conformal intervals cover {ridge['coverage']:.0%} of randomly held-out units at a width of "
        f"{ridge['width']:.1f} decades. Leave-one-country-out coverage falls to "
        f"{ev['leave_one_country_out']['overall_coverage']:.0%}, and to {loco['HU']['coverage']:.0%} in Hungary. "
        "A local residual margin restores coverage near the nominal 90 percent in the countries where it can be "
        "estimated. An offset correction does not. Cross-border screening should carry a country-wise coverage, "
        "or a locally estimated margin, next to the capacity number.",
    )
    add_h(doc, "Data and code")
    add_p(
        doc,
        f"Data: CO2StoP, https://doi.org/{ev['doi']}. "
        "Code and outputs/evidence.json: https://github.com/parsasohrab1/articles-CO2Store.",
    )
    add_h(doc, "References")
    for ref in [
        "CO2StoP consortium. European CO2 storage potential database, CO2StoP. Zenodo. https://doi.org/10.5281/zenodo.15837736",
        "Goodman, A., et al. U.S. DOE methodology for the development of geologic storage potential. International Journal of Greenhouse Gas Control 5 (2011) 952–965.",
        "Vovk, V., Gammerman, A., Shafer, G. Algorithmic Learning in a Random World. Springer, 2005.",
        "Lei, J., G’Sell, M., Rinaldo, A., Tibshirani, R.J., Wasserman, L. Distribution-free predictive inference for regression. Journal of the American Statistical Association 113 (2018) 1094–1111.",
    ]:
        add_p(doc, ref, space_after=4)
    save(doc, dest / "CO2StoP-IJGGC-manuscript.docx")

    short_doc(dest / "abstract.docx", "Abstract", [
        title, f"{AUTHOR}, {AFFIL}. {EMAIL}",
        "On the open CO2StoP table, 50.5 percent of 184 audited storage units match a volumetric recomputation "
        "of their own inputs within 10 percent (median ratio 1.00). Ridge conformal intervals at miscoverage 0.10 "
        "cover 92 percent of randomly held-out units and are 2.14 decades wide. Leave-one-country-out coverage "
        "is 87 percent overall and 4 percent in Hungary. A local residual margin restores coverage near 90 percent "
        "where ten local units can be spared. Subtracting a local median residual does not.",
    ])
    short_doc(dest / "highlights.docx", "Highlights", [
        "CO2StoP audit: median capacity ratio 1.00 on 184 units.",
        "Only 50.5 percent of units match their inputs within 10 percent.",
        "Random-split ridge intervals cover 92 percent at 2.14 decades.",
        "Leave-one-country-out coverage falls to 4 percent in Hungary.",
        "A local residual margin restores coverage; an offset does not.",
    ])
    short_doc(dest / "keywords.docx", "Keywords", [
        "CO2 storage capacity; CO2StoP; saline aquifers; conformal prediction; data audit; domain shift",
    ])
    cover(
        dest / "cover-letter.docx",
        "International Journal of Greenhouse Gas Control",
        title,
        "ADVEI-D-26-14033",
        "Advanced Engineering Informatics",
        "The International Journal of Greenhouse Gas Control is the appropriate home because the contribution is "
        "a storage-database result: how often CO2StoP capacities recompute from their volumetric inputs, and how "
        "conformal screening coverage changes when a whole country is held out.",
        [
            "CO2StoP-IJGGC-manuscript.docx",
            "highlights.docx", "abstract.docx", "keywords.docx", "declaration.docx", "cover-letter.docx",
            "figures/f1.png … figures/f6.png",
        ],
    )
    declaration(
        dest / "declaration.docx",
        "ADVEI-D-26-14033",
        f"CO2StoP, https://doi.org/{ev['doi']}.",
        "https://github.com/parsasohrab1/articles-CO2Store",
    )
    (dest / "00-بردار-برای-ثبت.txt").write_text(
        "\n".join([
            "CO2 storage — برای ثبت",
            "رد قبلی: ADVEI-D-26-14033 (Advanced Engineering Informatics، ۲ دسامبر ۲۰۲۶)",
            "دلیل رد: ممیزی یک پایگاه با روش‌های موجود، پوشش محدود کشور، و نبود پیشرفت روش اینفورماتیک.",
            "کار انجام‌شده: دست‌نوشته از audit.py، evidence.py و outputs/evidence.json ریپوی articles-CO2Store نوشته شد.",
            "فرمول حجمی، جدول ۹ کشور، و مقایسهٔ offset در برابر حاشیهٔ محلی داخل متن است.",
            "مجارستان پوشش ۰٫۰۴۳؛ حاشیهٔ محلی پوشش را نزدیک ۰٫۹۰ برمی‌گرداند و شیفت میانه این کار را نمی‌کند.",
            "",
            "ژورنال مقصد: International Journal of Greenhouse Gas Control",
            "پورتال: https://www.editorialmanager.com/jggc/",
            "نوع مقاله: Research paper",
            "",
            "قبل از Approve: ADVEI-D-26-14033 باید بسته باشد. اگر پیش‌نویس IJGGC از قبل باز است،",
            "فایل‌های همین پوشه را آنجا بگذار و ارسال دوم نساز.",
            "",
            "فایل‌ها:",
            "CO2StoP-IJGGC-manuscript.docx",
            "cover-letter.docx  abstract.docx  highlights.docx  keywords.docx  declaration.docx",
            "figures/",
            "",
            f"نویسنده: {AUTHOR}",
            f"وابستگی: {AFFIL}",
            f"ایمیل: {EMAIL}",
        ]),
        encoding="utf-8",
    )
    return dest


def word_count(path: Path) -> int:
    import zipfile
    import xml.etree.ElementTree as ET
    with zipfile.ZipFile(path) as z:
        root = ET.fromstring(z.read("word/document.xml"))
    texts = []
    for t in root.iter("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t"):
        if t.text:
            texts.append(t.text)
    return len(" ".join(texts).split())


def main():
    dests = [build_controltune(), build_uav(), build_grid(), build_co2()]
    index = ROOT / "گزارش مقالات رد شده" / "آدرس-برداشت-برای-ثبت.txt"
    lines = [
        "آدرس فایل‌های ثبت — مقاله‌هایی که به‌خاطر کمبود بُعد فنی و نوآوری رد شده بودند",
        "تاریخ ساخت: ۹ دسامبر ۲۰۲۶",
        "نویسنده روی همهٔ فایل‌ها: Mohammad Parsa Sohrabi · Petro Pala Toos, Tehran, Iran · oil.ms.sohrabi@gmail.com",
        "",
        "این چهار تا را بردار. هر پوشه نامه، چکیده، نکات، کلیدواژه، اعلامیه و شکل‌ها را دارد.",
        "قبل از Approve در پورتال مقصد، پروندهٔ AEI همان مقاله باید بسته باشد و پیش‌نویس تکراری باز نباشد.",
        "",
    ]
    labels = [
        ("۱. تنظیم PI (ControlTune)", "Journal of Process Control", "https://www.editorialmanager.com/jprocont/", "ADVEI-D-26-14089"),
        ("۲. عیب پروانه پهپاد (UAVGuard)", "Measurement", "https://www.editorialmanager.com/meas/", "ADVEI-D-26-14095"),
        ("۳. پایداری شبکه (GridGuard)", "Electric Power Systems Research", "https://www.editorialmanager.com/epsr/", "ADVEI-D-26-14101"),
        ("۴. ظرفیت ذخیره CO2", "International Journal of Greenhouse Gas Control", "https://www.editorialmanager.com/jggc/", "ADVEI-D-26-14033"),
    ]
    for (label, journal, url, prior), dest in zip(labels, dests):
        lines.append(label)
        lines.append(f"   رد قبلی: {prior}")
        lines.append(f"   مقصد: {journal}")
        lines.append(f"   پورتال: {url}")
        lines.append(f"   پوشه: {dest}")
        lines.append("")
    lines += [
        "این‌ها را با این گزارش دوباره ثبت نکن:",
        "",
        "۵. برق HVAC خارج از ساعات کار",
        "   رد ENB-D-26-10731 بوده و بعداً با شناسه ENB-D-26-10852 در Energy and Buildings ثبت شده است.",
        "   ارسال تازه، از جمله به BSERT، همان نتیجه را تکراری می‌کند.",
        "",
        "۶. پیش‌بینی برداشت گاز (APEN-D-26-31176)",
        "   گزارش رد، این شماره را در ۵ دسامبر به‌خاطر نوآوری رد شده می‌داند.",
        "   فهرست وضعیت ۹ دسامبر همین شماره را هنوز «ثبت‌شده، دست نزن» گذاشته است.",
        "   تا وقتی در پورتال Applied Energy وضعیت را Rejected نبینی، نسخهٔ تازه نساز. اگر دیدی بسته است بگو تا از ریپوی گاز توسعه داده شود.",
        "",
        "۷. بازکالیبراسیون بار",
        "   دلیل رد «اولویت پایین ژورنال» بود، نه فقدان نوآوری، و با ENB-D-26-10856 ثبت شده است.",
        "",
        "۸. IPIND",
        "   دلیل رد تناقض چکیده و متن بود. انتقال ADVEI-D-26-14005 به Materials and Design باز است. پروندهٔ جدید نساز.",
        "   اگر تکمیل شود وابستگی سلامت است: Parsa International Group, Istanbul, Turkey.",
        "",
        "۹. زمان تشخیص حادثه در HMI نیروگاه",
        "   انتقال ADVEI-D-26-14006 به Nuclear Engineering and Technology باز است. ارسال موازی نساز.",
        "   دادهٔ ریپو همان ۳۱۶ اجرای شبیه‌سازی است و آزمون اپراتور ندارد؛ توسعهٔ متن این کمبود را پر نمی‌کند.",
        "",
    ]
    index.write_text("\n".join(lines), encoding="utf-8")
    print("INDEX", index)
    for dest in dests:
        for docx in sorted(dest.glob("*.docx")):
            if "manuscript" in docx.name.lower() or docx.name.startswith("CO2") or docx.name.startswith("Control") or docx.name.startswith("UAV") or docx.name.startswith("Grid"):
                print(f"{word_count(docx):5d} words  {docx}")


if __name__ == "__main__":
    main()
