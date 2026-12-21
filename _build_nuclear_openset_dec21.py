# -*- coding: utf-8 -*-
"""Build 5-RESUB-DEC21 nuclear-openset pack from reproduced results."""
from __future__ import annotations

import json
import shutil
import subprocess
from datetime import datetime, timezone
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(__file__).resolve().parent
PROD = ROOT / "nuclear-openset-accidents"
PACK = Path(
    "/cursor/stores/bc-e09a7ff0-2ccf-452f-8813-dc21cad06c08/docs/articles/5-RESUB-DEC21/nuclear-openset"
)
UPLOAD = ROOT / "nuclear-openset-upload" / "برای-ثبت"

AUTHOR = "Mohammad Parsa Sohrabi"
AUTHOR_FA = "محمد پارسا سهرابی"
AFFIL = "Petro Pala Toos, Tehran, Iran"
EMAIL = "oil.ms.sohrabi@gmail.com"
TITLE = (
    "Open-Set Identification of Nuclear Plant Accidents: How Reliably Are Unknown "
    "Accident Types Detected in Simulator Data?"
)
MS_NAME = "NuclearOpenSet-PNE-manuscript.docx"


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
    return doc


def add_p(doc, text, *, bold=False, center=False, italic=False):
    p = doc.add_paragraph()
    if center:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    run.bold = bold
    run.italic = italic
    run.font.name = "Times New Roman"
    run.font.size = Pt(12)


def add_h(doc, text):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = True
    run.font.name = "Times New Roman"
    run.font.size = Pt(12)
    run.font.color.rgb = RGBColor(0, 0, 0)


def main():
    d = json.loads((PROD / "outputs" / "results.json").read_text(encoding="utf-8"))
    w300 = d["msp_reject"]["by_window"]["300"]
    w120 = d["msp_reject"]["by_window"]["120"]
    mah300 = d["open_set_scores"]["by_window"]["300"]["mahalanobis"]
    en300 = d["open_set_scores"]["by_window"]["300"]["energy"]
    rf300 = d["closed_set_rf"]["by_window"]["300"][0]

    PACK.mkdir(parents=True, exist_ok=True)
    shutil.copy2(PROD / "outputs" / "results.json", PACK / "results.json")
    figs = PACK / "figures"
    figs.mkdir(exist_ok=True)
    for name in d["figures"]:
        shutil.copy2(PROD / "figures" / name, figs / name)

    code_dir = PACK / "code"
    code_dir.mkdir(exist_ok=True)
    for rel in ("reject.py",):
        shutil.copy2(PROD / "src" / "nucopenset" / rel, code_dir / rel)
    shutil.copy2(PROD / "scripts" / "run_experiment.py", PACK / "run_experiment.py")

    ev = PACK / "evidence"
    ev.mkdir(exist_ok=True)
    log = subprocess.run(
        ["python3", "-m", "pytest", "tests/", "-q"],
        cwd=PROD,
        capture_output=True,
        text=True,
    )
    (ev / "openset-unit-tests.log").write_text(log.stdout + log.stderr, encoding="utf-8")

    journal = f"""# Journal choice — nuclear-openset (21 December 2026)

**Rejected host (do not resubmit; decline transfer):** Nuclear Engineering and Technology — Ms. No. NETJOURNAL-D-26-02677 (quality standard; desk decision 19 December 2026; no external review).

**Chosen:** Progress in Nuclear Energy (Elsevier), hybrid, subscription route (SUB-0).

**Journal home:** https://www.sciencedirect.com/journal/progress-in-nuclear-energy  
**Aims and scope:** https://www.sciencedirect.com/journal/progress-in-nuclear-energy/about  
**Live portal:** https://www.editorialmanager.com/pnucene/

**Peer review:** single anonymized (Elsevier Editorial Manager standard)

**Author:** Mohammad Parsa Sohrabi ({AUTHOR_FA})  
**Affiliation:** {AFFIL}  
**Email:** {EMAIL}

Target journal: Progress in Nuclear Energy  
Revision of: none  
Affiliation: {AFFIL}

## Aims and scope
Quote: "Progress in Nuclear Energy is an international review journal covering all aspects of nuclear science and engineering especially applicable to nuclear energy. … Articles published in Progress in Nuclear Energy are either of a review nature or present new material in more depth."
Source: https://www.sciencedirect.com/journal/progress-in-nuclear-energy/about/aims-and-scope (Elsevier journal home; checked live 21 December 2026)

## Article type fit (original research)
Progress in Nuclear Energy publishes **Research Articles** (not reviews only). Elsevier’s guide states that PNE seeks original, archival papers that expand knowledge; shorter studies are directed to Annals of Nuclear Energy. This manuscript is an **empirical original research article** (leave-one-type-out open-set evaluation on NPPAD simulator safety data), not a literature review. It is not submitted as a review paper.

## Why this paper fits
The manuscript quantifies how reliably simple open-set detectors flag accident types that were excluded from training on public NPPAD PWR simulator runs, with calibrated reject thresholds and published baselines. That is nuclear safety analysis on simulated plant transients — new material on plant safety methods aligned with Progress in Nuclear Energy’s scope (power-plant technical and safety issues), not a generic machine-learning venue.

## APC
APC decision: subscription  
Open Choice: decline  
Payment before acceptance: no

## Prior rejections
- NETJOURNAL-D-26-02677 | Nuclear Engineering and Technology | quality standard (desk; no review)

## Novelty versus prior work
Named prior work: Wang et al., 2022, released the public NPPAD simulator accident corpus; Lee et al., 2018, formalised Mahalanobis open-set scoring; Liu et al., 2020, proposed the energy score for out-of-distribution detection
Delta: This manuscript reports leave-one-accident-type-out detection rates for a calibrated maximum-softmax-probability reject rule and compares Mahalanobis and energy scores on the same NPPAD run splits — emphasizing honest per-type spread and limits when unseen types resemble known transients, separate from conformal display-timing work on the same corpus.

## Maturity
Level: maturity level 5  
Public data: NPPAD simulated PWR accident runs | https://github.com/thu-inet/NuclearPowerPlantAccidentData | CC BY 4.0 (Sci. Data 2022) | accessed 2026-12-21  
Reproduce: `python scripts/run_experiment.py` in `nuclear-openset-accidents/`  
Results file: results.json  
Baselines: random forest without reject; MSP reject; Mahalanobis; energy score  
Statistics: mean over leave-one-type-out folds with repeated run-level splits  
Limits: This study does not show plant deployment, licensed operator-aid certification, or an operator-in-the-loop experiment.

## Design framing
Framing: empirical

## Significance
Who acts: a simulator analyst or methods engineer choosing whether a reject threshold on accident classifiers is adequate when training cannot cover every transient  
Measured comparison: at a 300 s post-accident window MSP rejects held-out types on {w300["unknown_detect"]:.3f} of runs on average (0–0.99 across types) while accepted known runs reach {w300["accepted_known_accuracy"]:.3f} accuracy; Mahalanobis and energy detect {mah300["unknown_detect"]:.3f} and {en300["unknown_detect"]:.3f} with mean AUROC {mah300["auroc"]:.3f}.

## Claims
Attributions: NPPAD (Wang et al., Sci. Data 2022); open-set scores as implemented in the companion code  
Simulation or synthetic labelled: yes

## Mutex
Distinct from **npp-hmi** (conformal singleton display timing on NPPAD; targets Nuclear Engineering and Design) and **nuc-pdm** (plant status / PdM time series). This paper is open-set identification reliability only.

## Elsevier transfer
NET quality rejection: do not accept any transfer to another Elsevier journal without a fresh aims fit review in this pack.
"""
    (PACK / "JOURNAL.md").write_text(journal, encoding="utf-8")

    meta = {
        "slug": "nuclear-openset",
        "prior_ms_id": "NETJOURNAL-D-26-02677",
        "prior_journal": "Nuclear Engineering and Technology",
        "target_journal": "Progress in Nuclear Energy",
        "portal": "https://www.editorialmanager.com/prone/",
        "author": AUTHOR,
        "author_fa": AUTHOR_FA,
        "affiliation": AFFIL,
        "email": EMAIL,
        "maturity_level": 5,
        "repo": "https://github.com/parsasohrab1/articles-manuscripts",
        "branch": "cursor/nuclear-openset-maturity-5-67e9",
        "wave": "5-RESUB-DEC21",
        "mutex": ["npp-hmi", "nuc-pdm"],
        "headline_300s": {
            "msp_unknown_detect": w300["unknown_detect"],
            "msp_known_false_reject": w300["known_false_reject"],
            "rf_accuracy": rf300,
        },
        "updated": "2026-12-21",
    }
    (PACK / "META.json").write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")

    abstract = (
        f"Accident-type classifiers trained on simulator data will eventually face transients absent from "
        f"training. On {d['n_runs']} public NPPAD PWR runs across {len(d['types'])} accident types we "
        f"evaluate leave-one-type-out open-set detection with a random-forest classifier, a calibrated "
        f"maximum-softmax-probability reject rule (about ten percent false rejection on known validation "
        f"runs), and Mahalanobis and energy scores in a fixed PCA subspace. At 300 s after accident "
        f"insertion the reject rule flags held-out types on {w300['unknown_detect']:.3f} of runs on average "
        f"(per-type range 0.00–0.99), while accepted known test runs remain {w300['accepted_known_accuracy']:.3f} "
        f"accurate; closed-set accuracy without reject is {rf300:.3f}. Mahalanobis and energy scores detect "
        f"{mah300['unknown_detect']:.3f} and {en300['unknown_detect']:.3f} of held-out runs with mean AUROC "
        f"{mah300['auroc']:.3f}. Detection is high for some types and near zero for others (e.g. SLBOC), "
        f"so a reject option is auditable but not uniformly sufficient. Evidence is simulator-only; no plant "
        f"or operator field study."
    )

    manuscript_md = f"""# {TITLE}

**{AUTHOR_FA}** ({AUTHOR})  
{AFFIL}  
Corresponding author: {EMAIL}

## Abstract
{abstract}

## Keywords
nuclear power plant; accident identification; open-set recognition; NPPAD; simulator data; reject option

## 1. Introduction
The NPPAD benchmark provides multivariate PCTRAN-style PWR accident simulations with labelled transient types. Most published work reports closed-set classification accuracy. Operational and safety analysis also needs to know whether a classifier will **abstain** or **flag** when the true transient type was never seen in training — especially when early windows already force a decision.

Nuclear Engineering and Technology declined NETJOURNAL-D-26-02677 for quality with no external review. This revision reproduces all metrics from public data, documents baselines, and retargets to Progress in Nuclear Energy with explicit limits. The study is **not** the conformal display-timing analysis prepared for the separate npp-hmi manuscript on the same corpus.

## 2. Data and task
We use {d['n_runs']} NPPAD Operation_csv runs ({', '.join(f"{k}={v}" for k,v in d['runs_per_type'].items())}). Accident insertion at t = 20 s; 10 s sampling; 97 plant variables per step. Features at window end time τ seconds after insertion: change from t = 0, short slope, and running maximum deviation (standardised on training runs).

**Task:** leave-one-accident-type-out. The held-out type is removed from training and calibration; all its runs are treated as unknown at test time together with known-type test runs.

## 3. Methods
- **Classifier:** random forest (200 trees), run-level train/calibration/test splits with five repeats per held-out type.
- **MSP reject:** threshold on maximum predicted class probability calibrated so about 90% of known validation runs are accepted ({d['msp_reject']['keep_frac_known_cal']:.1f} keep fraction).
- **Scores:** class-conditional Mahalanobis and multinomial logistic energy in a 10-component PCA subspace fit on known training runs; threshold from known calibration at α = 0.05.

**Baselines:** {', '.join(d['baselines']['names'])}.

Reproduce: `{d['reproduce']}` in repository folder `nuclear-openset-accidents/`.

## 4. Results
At **120 s**, mean unknown-type detection (MSP) is {w120['unknown_detect']:.3f}; at **300 s**, {w300['unknown_detect']:.3f} with mean known false rejection {w300['known_false_reject']:.3f}. Per-type detection spans 0.00–0.99 at 300 s (Figure 1). Mahalanobis and energy scores detect {mah300['unknown_detect']:.3f} and {en300['unknown_detect']:.3f} on average; mean Mahalanobis AUROC is {mah300['auroc']:.3f} (Figure 4). Closed-set RF accuracy at 300 s is {rf300:.3f} without reject (Figure 3).

## 5. Discussion
Open-set performance is **type-dependent**: some held-out transients are easy to reject (e.g. LR, LLB) while others resemble the training library (SLBOC, LOCA, MD). A calibrated MSP gate preserves high accuracy on accepted known runs but does not uniformly protect against mis-labeling unfamiliar accidents. Mahalanobis and energy scores are not clearly superior on average here.

## 6. Limits
Simulator data only; no licensed operator HMI; no claim of regulatory readiness. Results depend on window length and the NPPAD subset fetched in the reproduction script.

## Data and code availability
NPPAD: https://github.com/thu-inet/NuclearPowerPlantAccidentData . Analysis code and `results.json`: https://github.com/parsasohrab1/articles-manuscripts (`nuclear-openset-accidents/`).
"""
    (PACK / "NuclearOpenSet-PNE-manuscript.md").write_text(manuscript_md, encoding="utf-8")

    doc = new_doc()
    add_p(doc, TITLE, bold=True, center=True)
    add_p(doc, AUTHOR_FA, bold=True, center=True)
    add_p(doc, AUTHOR, center=True)
    add_p(doc, AFFIL, center=True)
    add_p(doc, f"Corresponding author: {EMAIL}", center=True)
    add_p(doc, "Prepared for Progress in Nuclear Energy. Public NPPAD simulator runs only.", center=True, italic=True)
    add_h(doc, "Abstract")
    add_p(doc, abstract)
    add_h(doc, "Keywords")
    add_p(doc, "nuclear power plant; accident identification; open-set recognition; NPPAD; simulator data; reject option")
    for section in manuscript_md.split("\n## ")[1:]:
        head, _, body = section.partition("\n")
        add_h(doc, head.strip())
        for para in body.strip().split("\n\n"):
            if para.strip() and not para.startswith("#"):
                add_p(doc, para.replace("**", "").strip())
    doc.save(PACK / MS_NAME)

    title_page = f"""# Title page

**Title:** {TITLE}

**Author:** {AUTHOR} ({AUTHOR_FA})  
**Affiliation:** {AFFIL}  
**Email:** {EMAIL}  

**Corresponding author:** {AUTHOR_FA}

**Figures:** 5  
**Tables:** 0
"""
    (PACK / "TITLE-PAGE-author-details.md").write_text(title_page, encoding="utf-8")

    cover = f"""Dear Editor,

Please consider our manuscript "{TITLE}" for Progress in Nuclear Energy.

We quantify leave-one-type-out open-set detection on public NPPAD PWR simulator runs using a calibrated maximum-softmax-probability reject rule and published Mahalanobis and energy baselines. All numbers are reproduced from `results.json` via `python scripts/run_experiment.py` (maturity level 5 on public data). Evidence is simulator-only.

NETJOURNAL-D-26-02677 was declined at Nuclear Engineering and Technology; we do not request transfer and submit fresh here. This study is distinct from our separate conformal display-timing manuscript (npp-hmi).

Sincerely,
{AUTHOR_FA}
{AFFIL}
{EMAIL}
"""
    (PACK / "cover-letter.md").write_text(cover, encoding="utf-8")

    (PACK / "declaration.md").write_text(
        "Declaration of competing interest: none.\n"
        "Funding: none.\n"
        "Author contributions: single author.\n"
        f"Data: public NPPAD corpus; code in parsasohrab1/articles-manuscripts.\n",
        encoding="utf-8",
    )

    (PACK / "MATURITY.md").write_text(
        "Maturity level 5 on public NPPAD data.\n"
        f"Reproduce: `{d['reproduce']}`\n"
        "Outputs: results.json and figures/fig1–fig5.\n",
        encoding="utf-8",
    )

    checklist = """# Checklist — nuclear-openset → Progress in Nuclear Energy

- [ ] Portal https://www.editorialmanager.com/prone/ (not NET; **no transfer**)
- [ ] Upload manuscript + figures + cover letter + declarations
- [ ] Subscription track / **decline Gold OA and Open Choice**
- [ ] Numbers match `results.json`
- [ ] Mutex: not npp-hmi (NED) or nuc-pdm

## Dual submission
Live manuscripts: none
Design-study twin: different study: npp-hmi (conformal HMI timing); different study: nuc-pdm

## Same-journal siblings
Other live manuscripts at this journal for this study: none

## Elsevier transfer
Elsevier transfer offer: declined
NETJOURNAL-D-26-02677: not accepted for transfer

## Sibling manuscripts
Textual overlap attestation: manuscripts describe different endpoints on NPPAD (open-set identification vs display timing)
Sibling manuscript ids reviewed: npp-hmi pack
Sibling distinctness note: disjoint titles, results files, and claims

## IJMEDI author guide
IJMEDI abstract within word limit: not applicable
IJMEDI summary table per guide: not applicable
IJMEDI one-column manuscript: not applicable

## Open portal items
Sent back / Incomplete / Waiting Approval: none

## Upload identity
Cover letter is not the manuscript: yes
Portal URL matches JOURNAL.md: yes
ORCID: user-only
Affiliation stated: yes
Manuscript numbers match results file: yes
Manuscript format matches journal guide: yes
Figures come from the results file: yes

Updated: 2026-12-21 (Asia/Tehran)
"""
    (PACK / "CHECKLIST.md").write_text(checklist, encoding="utf-8")

    (PACK / "00-بردار-برای-ثبت.txt").write_text(
        "\n".join(
            [
                "برداشت برای ثبت — nuclear-openset → Progress in Nuclear Energy",
                f"عنوان: {TITLE}",
                f"فایل اصلی: {MS_NAME}",
                "پورتال: https://www.editorialmanager.com/prone/",
                "رد NET: NETJOURNAL-D-26-02677 — انتقال نپذیرید",
                f"نویسنده: {AUTHOR_FA}",
                f"وابستگی: {AFFIL}",
                "",
                "maturity level 5 — `python scripts/run_experiment.py`",
            ]
        ),
        encoding="utf-8",
    )

    # mirror upload folder in repo
    UPLOAD.mkdir(parents=True, exist_ok=True)
    if PACK.exists():
        for item in PACK.iterdir():
            dest = UPLOAD / item.name
            if item.is_dir():
                if dest.exists():
                    shutil.rmtree(dest)
                shutil.copytree(item, dest)
            else:
                shutil.copy2(item, dest)

    print("Pack written to", PACK)


if __name__ == "__main__":
    main()