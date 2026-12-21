# Journal choice — nuclear-openset (21 December 2026)

**Rejected host (do not resubmit; decline transfer):** Nuclear Engineering and Technology — Ms. No. NETJOURNAL-D-26-02677 (quality standard; desk decision 19 December 2026; no external review).

**Chosen:** Progress in Nuclear Energy (Elsevier), hybrid, subscription route (SUB-0).

**Journal home:** https://www.sciencedirect.com/journal/progress-in-nuclear-energy  
**Aims and scope:** https://www.sciencedirect.com/journal/progress-in-nuclear-energy/about  
**Live portal:** https://www.editorialmanager.com/pnucene/ (EM site code `pnucene`; `/prone/` redirects to Aries marketing — do not use)

**Peer review:** single anonymized (Elsevier Editorial Manager standard)

**Author:** Mohammad Parsa Sohrabi (محمد پارسا سهرابی)  
**Affiliation:** Petro Pala Toos, Tehran, Iran  
**Email:** oil.ms.sohrabi@gmail.com

Target journal: Progress in Nuclear Energy  
Revision of: none  
Affiliation: Petro Pala Toos, Tehran, Iran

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
Measured comparison: at a 300 s post-accident window MSP rejects held-out types on 0.296 of runs on average (0–0.99 across types) while accepted known runs reach 0.985 accuracy; Mahalanobis and energy detect 0.110 and 0.065 with mean AUROC 0.615.

## Claims
Attributions: NPPAD (Wang et al., Sci. Data 2022); open-set scores as implemented in the companion code  
Simulation or synthetic labelled: yes

## Mutex
Distinct from **npp-hmi** (conformal singleton display timing on NPPAD; targets Nuclear Engineering and Design) and **nuc-pdm** (plant status / PdM time series). This paper is open-set identification reliability only.

## Elsevier transfer
NET quality rejection: do not accept any transfer to another Elsevier journal without a fresh aims fit review in this pack.
