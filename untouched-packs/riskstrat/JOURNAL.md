<!-- pack-revision: IJMEDI-07809-remediation-2026-12-17 -->
# Journal choice — inpatient acuity strata (17 December 2026)

International Journal of Medical Informatics declined **IJMEDI-D-26-07809** on 17 December 2026 for author-guideline issues and editorial concern that the text overlapped sibling manuscripts submitted in the same wave. This pack does **not** return to IJMEDI. The rewritten study targets **Artificial Intelligence in Medicine**, follows the [guide for authors](https://www.sciencedirect.com/journal/artificial-intelligence-in-medicine/publish/guide-for-authors), and is textually distinct from the calibration (ClinCal) and neuroimaging volumetrics (NPA) siblings.

**Chosen:** Artificial Intelligence in Medicine (Elsevier), hybrid, subscription route.

**Journal home:** https://www.sciencedirect.com/journal/artificial-intelligence-in-medicine  
**Guide for authors:** https://www.sciencedirect.com/journal/artificial-intelligence-in-medicine/publish/guide-for-authors  
**Portal:** https://www.editorialmanager.com/aiim/

**Peer review:** upload an anonymised manuscript if the workflow asks for blind review; keep author details on the title page and cover letter.

**APC / route:** Subscription / non–open-access. Decline Gold Open Access / Open Choice. No payment before acceptance.

**Author:** Mohammad Parsa Sohrabi (محمد پارسا سهرابی)  
**Affiliation:** Parsa International Group, Istanbul, Turkey  
**Email:** oil.ms.sohrabi@gmail.com  
**ORCID:** not available in author records (do not invent; OAuth login is user-only)

Target journal: Artificial Intelligence in Medicine  
Revision of: none  
Affiliation: Parsa International Group, Istanbul, Turkey

## Sanctions note
Elsevier trade-sanctions policy: publishing is allowed when the author is not an SDN and publishes in a personal capacity. State personal capacity on portal forms if asked.

## Aims and scope
Quote: "Artificial Intelligence in Medicine publishes original articles from a wide variety of interdisciplinary perspectives concerning the theory and practice of artificial intelligence (AI) in medicine, medically-oriented human biology, and health care."
Source: https://www.sciencedirect.com/journal/artificial-intelligence-in-medicine/publish/guide-for-authors

## Why this paper fits
AIIM lists AI-based clinical decision making and machine learning in medicine among its topics. This paper evaluates a three-way conformal risk stratum—low acuity, high acuity, or abstain for manual review—on 71,518 first-encounter rows from the public Diabetes 130 extract, with temporal and admission-source hold-outs and a batch streaming replay. The clinical question is operational triage for an acuity proxy (emergency admission or stay of at least eight days), not probability calibration alone and not a readmission endpoint.

## APC
APC decision: subscription  
Open Choice: decline  
Payment before acceptance: no

## Prior rejections
- IJMEDI-D-26-07809 | International Journal of Medical Informatics | author-guideline issues; editorial note of high textual similarity to two sibling submissions in the same family

## Novelty versus prior work
Named prior work: Strack et al., 2014, released the Diabetes 130-US hospitals extract used widely for readmission benchmarks but not for this acuity proxy with abstaining strata; Romano et al., 2020, defined split conformal prediction sets for classification with coverage guarantees under exchangeability; Vickers et al., 2019, surveyed how prediction-model reporting should separate discrimination from deployment decisions in health settings
Delta: This manuscript fixes a diabetes acuity proxy distinct from 30-day readmission, maps conformal sets to explicit low/high/abstain strata for batch triage replay, and reports admission-source leave-one-out degradation alongside a Heart-dataset transport check on a different label, whereas the sibling calibration paper stays on Heart–WDBC reliability alerts and the sibling volumetrics paper stays on OASIS dementia screening.

## Maturity
Level: maturity level 5  
Public data: UCI Diabetes 130-US hospitals | https://archive.ics.uci.edu/dataset/296/diabetes+130-us+hospitals+for+years+1999-2008 | CC BY 4.0 | accessed 2026-12-17  
Public data: UCI Heart Disease (Cleveland) | https://archive.ics.uci.edu/dataset/45/heart+disease | CC BY 4.0 | accessed 2026-12-17  
Reproduce: `./scripts/run_all.sh` from `untouched-products/riskstrat/`  
Results file: results.json  
Baselines: L2-regularised logistic regression; gradient boosting classifier on the same tabular features  
Statistics: Bootstrap percentile intervals for ROC-AUC (1000 resamples on temporal hold-out); expected calibration error on held-out probabilities  
Limits: Public de-identified extracts only; no live hospital CDSS deployment, no causal effect of triage policy, and the Heart check uses a different outcome definition as a transport stress test only.

## Design framing
Framing: empirical

## Significance
Who acts: a hospital operations analyst prioritising chart review for likely high-acuity diabetes admissions  
Measured comparison: gradient boosting raised temporal hold-out ROC-AUC from 0.717 (logistic regression) to 0.766 with similar calibration error; conformal replay abstained on 49% of streamed encounters while retaining roughly 90% set coverage on the temporal test tail

## Claims
Attributions: UCI ML Repository Diabetes 130 and Heart Disease extracts; scikit-learn learners; split conformal set construction following Romano et al. 2020  
Simulation or synthetic labelled: not applicable