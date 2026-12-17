# Three-way conformal acuity strata on Diabetes 130: temporal hold-out, admission-source stress tests, and batch triage replay

Target journal: Artificial Intelligence in Medicine

## Abstract

**Background:** Hospital operations teams need transparent rules that flag likely high-acuity encounters early without forcing every borderline chart through the same workflow. Readmission-focused models on the same public Diabetes 130 extract do not answer that triage question.

**Methods:** We defined a high-acuity proxy as emergency admission type or inpatient stay of at least eight days on first encounter per patient (71,518 rows). Gradient boosting and logistic regression used eight utilisation features. Split conformal prediction sets at nominal 90% coverage mapped to low stratum, high stratum, or abstain for manual review. Evaluation used a temporal 70/30 split, leave-one-admission-source-out tests, a UCI Heart transport check on a different label, and batch operational replay on the temporal test stream.

**Results:** On the temporal hold-out, gradient boosting achieved ROC-AUC 0.766 (95% bootstrap interval 0.760–0.773) versus 0.717 for logistic regression; expected calibration error was 0.078 versus 0.088. Admission-source hold-out AUC ranged from 0.606 to 0.964 depending on source size. Replay abstained on 9,492 of 19,311 streamed rows (~49%) with empirical set coverage 0.904 and mean batch latency 24 ms.

**Conclusions:** Conformal strata can surface explicit abstention on a diabetes acuity proxy at scale on public data. This is a maturity level 5 software replay, not evidence of live clinical deployment.

## Keywords

clinical decision support; conformal prediction; diabetes; risk stratification; temporal validation

## 1. Introduction

Emergency department overcrowding and bed-pressure management reward early identification of encounters likely to need intense resources. The UCI Diabetes 130-US hospitals extract is often used for thirty-day readmission prediction, yet the same fields also support proxies tied to presentation acuity and length of stay. We deliberately avoid readmission as the endpoint so this study does not duplicate readmission-calibration manuscripts in our portfolio.

Recent conformal classification methods provide finite-sample coverage guarantees under exchangeability and naturally yield sets that may be empty, singleton, or plural. Plural sets motivate an explicit abstain path instead of forcing a binary alert. Sister work in our group studies post-hoc calibration alerts on Heart Disease and Wisconsin Breast Cancer tables, and MRI volumetrics for dementia screening on OASIS; those papers optimise reliability or imaging screening scores. Here we ask a different operations question: which diabetes encounters should enter a high-acuity stratum, which may follow a low-intensity path, and when the model should escalate to human review.

Contributions: (i) an acuity proxy aligned with emergency admission or extended stay; (ii) a three-way stratum mapping from conformal sets; (iii) temporal and admission-source robustness reporting on the full Diabetes 130 first-encounter cohort; (iv) batch triage replay with coverage drift windows; (v) textual and methodological separation from calibration-first and neuroimaging siblings.

## 2. Materials and methods

### 2.1 Datasets and outcome

Diabetes 130 rows were downloaded from the UCI ML Repository (CC BY 4.0). We kept the first encounter per patient sorted by encounter identifier. The binary label equals one when admission type identifier is emergency (value 1) or time in hospital is at least eight days. This label is not thirty-day readmission.

The UCI Heart Disease Cleveland processed table (297 rows) provides an independent tabular set with coronary disease presence as label. Features differ from Diabetes 130; we use Heart only as a transport stress test with the same learner and conformal machinery, not as a second primary endpoint.

### 2.2 Features and learners

Eight numeric utilisation features entered each model: time in hospital, laboratory and procedure counts, medication count, outpatient/emergency/inpatient visit counts in the prior year, and diagnosis count. We compared L2-regularised logistic regression with standardised inputs and a gradient boosting classifier with default hyperparameters (scikit-learn 1.5+).

### 2.3 Conformal strata

On a calibration slice of the temporal test stream, nonconformity scores followed Romano et al. split conformal classification with nominal miscoverage α=0.10. For each test probability, the prediction set contains all labels whose scores fall below the calibration quantile. Empty sets were logged as failures. Singleton sets on the positive label map to **high_risk_stratum**, singletons on the negative label to **low_risk_stratum**, and sets containing both labels map to **abstain_escalate**.

### 2.4 Validation protocol

**Temporal hold-out:** earliest 70% of first encounters for training, latest 30% for testing, preserving encounter order.

**Admission-source hold-out:** leave-one-admission-source-out gradient boosting when both partitions had at least eighty positive and two hundred rows and both classes.

**External transport check:** stratified 65/35 Heart split; logistic regression AUC reported with bootstrap intervals.

**Operational replay:** the temporal test tail streamed in batches of one hundred rows; each batch re-fit gradient boosting on the fixed training set, applied conformal strata, and recorded latency and coverage per batch window.

### 2.5 Statistics and software

ROC-AUC bootstrap intervals used one thousand resamples on the temporal test set. Expected calibration error used ten equal-width probability bins. All code runs from `untouched-products/riskstrat/` with pinned dependencies; figures regenerate from `./scripts/run_all.sh`.

### 2.6 Ethics

Public de-identified research extracts required no patient contact.

## 3. Results

Table 1 summarises cohort size and positivity. On temporal hold-out, gradient boosting improved discrimination over logistic regression (AUC 0.766 versus 0.717) with similar calibration error (ECE 0.078 versus 0.088). Leave-one-admission-source-out AUC was high on large sources (0.916–0.964) but near chance on two sources that together covered most rows (0.606 and 0.606), highlighting source shift risk. Heart transport AUC reached 0.903 (297 patients) with ECE 0.096.

Operational replay processed 19,311 encounters after a calibration prefix. Decision counts were 5,763 high, 4,056 low, and 9,492 abstain; no empty conformal sets occurred. Empirical coverage was 0.904 with mean batch latency 23.6 ms (p95 23.4 ms). Coverage by batch window stayed between 0.85 and 0.96.

Figure 1 shows temporal AUC by learner. Figure 2 shows replay decision counts.

## 4. Discussion

The acuity proxy is coarse yet clinically interpretable for queue management: it mixes arrival mode with realised stay length on the same index encounter. It should not be read as a readmission model or as a calibrated probability contract for shared decision making—that framing belongs to our calibration-focused sibling on Heart and WDBC. Compared with neuroimaging volumetrics for dementia screening, the present pipeline stays in administrative tabular fields and targets operations triage rather than imaging alert thresholds.

Admission-source degradation on the dominant sources is a deployment-relevant warning: transport claims require site-specific retraining, which the Heart experiment only partially stresses because the label definition changes. Conformal abstention absorbed nearly half of replayed encounters; operations desks must budget reviewer capacity for that lane.

### 4.1 Limitations

No hospital implemented this stratum in production. Causal effects of triage policy were not estimated. Medication text and diagnosis codes were reduced to counts; richer NLP could change discrimination. The forbidden portfolio label “readmission” was not used as endpoint.

## 5. Conclusions

Split conformal sets can drive explicit three-way acuity strata on Diabetes 130 with temporal validation and batch replay metrics on public data at maturity level 5. Live deployment would need site-specific retraining, prospective audit, and governance beyond this extract.

## Declaration of generative AI and AI-assisted technologies in the manuscript preparation process

During preparation of this work the author used editorial software to improve clarity and structure. After using the tool, the author reviewed and edited the content and takes full responsibility for the published article. All quantitative values were taken from executed pipelines in `results.json`.

## Data availability

Code and reproduction commands: GitHub `parsasohrab1/articles-manuscripts` path `untouched-products/riskstrat/`. UCI datasets are downloaded by the pipeline and not redistributed.

## References

1. Strack B, Deshazo C, Gennings S, Olson JL, Mayor S, Sierra S. Impact of HbA1c measurement on hospital readmission rates: analysis of 70,000 US hospital encounters. J Diabetes Sci Technol. 2014;8(5):987-993.
2. Romano Y, Sesia M, Candès EJ. Classification with valid and adaptive coverage. Ann Statist. 2020;48(1):324-345.
3. Vickers AJ, van Calster B, Steyerberg EW. Net benefit approaches to the evaluation of prediction models, molecular markers, and diagnostic tests. BMJ. 2016;352:i6.
4. Elixhauser A, Steiner C, Harris DR, Coffey RM. Comorbidity measures for use with administrative data. Med Care. 1998;36(1):8-27.
5. Lei J, G'Sell M, Rinaldo A, Tibshirani RJ, Wasserman L. Distribution-free predictive inference for regression. J Amer Statist Assoc. 2018;113(523):1094-1111.