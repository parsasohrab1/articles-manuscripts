# Does Mondrian Calibration Fix Conditional Coverage of Conformal Affinity Intervals? A Two-Target Scaffold-Split Study, with a Shot-Noise Budget for Quantum Readouts

*Draft v1, 2026-10-25. Authors, affiliations, funding and conflict-of-interest: [to be completed by the owner]. Format and page limit of IQIM 2027: [to be checked on the official call]. Numbers are from `paper-results/two_target_10seed.json`; figures in `repos/HQCA-Hybrid-Quantum-Classical-Drug-Discovery/paper-results/figures/`. Patent note: nothing here describes the proprietary HQCA pipeline; the paper concerns only the generic, public uncertainty layer. Attorney review is required before submission.*

## Abstract
Hybrid quantum-classical pipelines for ligand-binding prediction return point estimates whose reliability is rarely quantified. We test whether Mondrian split-conformal prediction (calibration within three bins of the predicted affinity) improves coverage over a single global conformal quantile when test molecules come from unseen scaffolds. Using experimental pChEMBL values for two ChEMBL targets (COX-2, 4,392 molecules; EGFR, 10,734 molecules), a scaffold-disjoint 60/20/20 split, a random-forest/Morgan-fingerprint predictor and ten random scaffold partitions, nominal 90% intervals reach 0.898 (COX-2) and 0.900 (EGFR) marginal coverage with either method. In the worst predicted-affinity bin coverage stays below nominal for both methods on COX-2 (global 0.864, Mondrian 0.853) and for the global method on EGFR (0.869; Mondrian 0.882). The paired Mondrian-minus-global difference in worst-bin coverage is −0.011 (95% CI −0.033 to 0.010; 3/10 seeds positive) on COX-2 and +0.013 (95% CI 0.002 to 0.024; 8/10 seeds positive; Wilcoxon p = 0.037) on EGFR: small, target-dependent, and not a general fix. We also give the binomial shot-noise standard deviation of a Pauli-Z readout as a budget to compare with model error. A quantum predictor, hardware data and further targets are not evaluated here [to be measured].

**Keywords:** conformal prediction, Mondrian calibration, binding affinity, scaffold split, uncertainty quantification, quantum readout shot noise.

## 1. Introduction
Machine-learning predictions of ligand affinity are used to rank and triage compounds, and decisions depend on how far a prediction can be trusted. Point estimates alone do not say this. Conformal prediction offers prediction intervals with a finite-sample marginal coverage guarantee under exchangeability, without assuming a particular model or error distribution [Vovk et al., 2005; Lei et al., 2018; Angelopoulos & Bates, 2021]. It has been applied in computational drug discovery, including regression of activity values [Svensson et al., 2018; Cortes-Ciriano & Bender, 2019].

Two issues limit the practical value of the marginal guarantee. First, it holds on average, not for every subpopulation: distribution-free *conditional* coverage is impossible in general for non-trivial intervals [Vovk, 2012; Foygel Barber et al., 2021]. A common mitigation is Mondrian (class- or bin-conditional) calibration, which calibrates separately inside groups, here bins of the predicted value. Second, drug-discovery evaluation is usually done on new chemical scaffolds, which violates exchangeability between calibration and test molecules; coverage guarantees then no longer apply exactly [Tibshirani et al., 2019].

Hybrid quantum-classical pipelines add a third question: a quantum-circuit readout is an expectation estimated from a finite number of shots, so its statistical noise is known in closed form, and it is natural to ask how this noise compares with the model error that the conformal interval already captures.

We ask a narrow, testable question: *under a scaffold-disjoint split on real affinity data, does Mondrian calibration by predicted-value bin improve conditional coverage over global calibration?* Our contributions are (i) a paired, ten-seed comparison with confidence intervals on two public ChEMBL targets, (ii) an honest report that the answer is target-dependent and small, and (iii) a closed-form shot-noise reference for Pauli-Z readouts. All code and result files are in the project repository.

## 2. Methods
**Data.** Experimental IC50 activities with exact relation "=" and a pChEMBL value were downloaded from ChEMBL [Gaulton et al., 2017] through its public REST API for targets CHEMBL230 (cyclooxygenase-2) and CHEMBL203 (EGFR). Repeated measurements of one molecule were averaged. After RDKit parsing, COX-2 has 4,392 molecules (1,206 Bemis–Murcko scaffolds [Bemis & Murcko, 1996]) and EGFR 10,734 (3,821 scaffolds). The data are real experimental values; no synthetic data enter any reported result. ChEMBL is licensed CC BY-SA 3.0.

**Predictor.** Random forest [Breiman, 2001] with 200 trees on 1,024-bit Morgan fingerprints of radius 2 [Rogers & Hahn, 2010]. The predictor is classical; the study is about the uncertainty layer, which is agnostic to the predictor.

**Splits.** For each of ten seeds, molecules are grouped by scaffold, scaffold groups are shuffled, and 60% / 20% / 20% of molecules (by position in the shuffled order) form train / calibration / test sets, so scaffolds do not cross sets.

**Conformal methods.** With absolute residual scores on the calibration set and the usual finite-sample quantile level ⌈(n+1)(1−α)⌉/n, *global* split conformal uses one quantile for all test points. *Mondrian* conformal bins the predicted value into three bins with edges at the calibration terciles and uses a bin-specific quantile (falling back to the global quantile for bins with fewer than 30 calibration points). We use α = 0.1 and 0.2.

**Metrics.** Marginal coverage; mean interval width; coverage in each of the three predicted-value bins and the minimum over bins ("worst-bin coverage"). For each seed the paired difference Mondrian − global is computed; across seeds we report the mean, a 95% t-interval, the number of seeds with positive difference and a Wilcoxon signed-rank p-value. Four primary comparisons (two targets × two α) are reported without multiplicity correction.

**Shot noise.** For a Pauli-Z readout with true expectation ⟨Z⟩ estimated from N shots of ±1 outcomes, the standard deviation of the sample mean is sqrt((1 − ⟨Z⟩²)/N). We tabulate it as a reference; converting it into affinity units requires a model of the readout-to-affinity map that this study does not have.

## 3. Results
**Predictive error.** Mean RMSE across seeds is 0.956 pChEMBL units (COX-2) and 0.839 (EGFR).

**Marginal coverage** is at target for both methods (Table 1): 0.898/0.898 (global/Mondrian) on COX-2 and 0.900/0.900 on EGFR at α = 0.1, and 0.800/0.798 and 0.799/0.800 at α = 0.2. Mean widths at α = 0.1 are 3.09 (global) and 3.12 (Mondrian) pChEMBL units on COX-2 and 2.79 and 2.77 on EGFR; the paired width differences have 95% intervals that include zero.

**Conditional coverage (Fig. 1).** Coverage varies across predicted-value bins and is below nominal in at least one bin for each method: on COX-2 the highest-predicted bin under-covers (global 0.875, Mondrian 0.885), on EGFR the middle bin (global 0.874, Mondrian 0.894). Bar intervals overlap widely.

**Paired comparison (Table 1, Fig. 2).**

| Target | α | n | worst-bin coverage, global / Mondrian | paired difference [95% CI] | seeds positive | Wilcoxon p |
|---|---|---|---|---|---|---|
| COX-2 | 0.1 | 4,392 | 0.864 / 0.853 | −0.011 [−0.033, 0.010] | 3/10 | 0.30 |
| COX-2 | 0.2 | 4,392 | 0.742 / 0.733 | −0.009 [−0.031, 0.012] | 3/10 | 0.36 |
| EGFR | 0.1 | 10,734 | 0.869 / 0.882 | +0.013 [0.002, 0.024] | 8/10 | 0.037 |
| EGFR | 0.2 | 10,734 | 0.753 / 0.770 | +0.018 [0.004, 0.031] | 8/10 | 0.020 |

On COX-2 there is no evidence that Mondrian helps. On EGFR the improvement is about one to two coverage points and is nominally significant, but would not survive a Bonferroni correction over four comparisons (adjusted threshold 0.0125; p = 0.020 and 0.037).

**Shot noise (Fig. 3).** For ⟨Z⟩ = 0 the standard deviation is 0.1 at 100 shots, 0.032 at 1,000 and 0.01 at 10,000.

## 4. Discussion
The results do not support the hypothesis that binning by predicted value is a reliable remedy. Under scaffold shift the residual distribution of test molecules differs from that of calibration molecules in ways that predicted-value bins do not capture; both methods under-cover somewhere, consistent with the theory that distribution-free conditional validity cannot be obtained cheaply [Foygel Barber et al., 2021] and that covariate shift breaks the exchangeability guarantee [Tibshirani et al., 2019]. The target-dependence (benefit on the target with 2.4× more molecules and 3× more scaffolds) is a hypothesis for further study, not a finding: only two targets are tested. The practical message is to report conditional coverage under a scaffold split rather than rely on the marginal guarantee, and not to expect bin-wise calibration to repair it.

For quantum readouts, the shot-noise reference separates a known, reducible component (grows as 1/√N) from the model error absorbed in the conformal interval. Because the study's predictor is classical, we make no claim about quantum advantage or about how a quantum predictor would behave.

## 5. Limitations
Two targets, one predictor family (random forest on fingerprints), one split protocol, three bins, three-bin edges from calibration terciles; no weighted conformal or covariate-shift-corrected methods were tested; the exchangeability assumption is violated by design; four comparisons without multiplicity correction; bin-wise coverage estimates have wide intervals; duplicates and assay heterogeneity in ChEMBL are only handled by averaging; no hardware or simulated quantum predictor is evaluated [to be measured].

## 6. Conclusion
On two real ChEMBL targets with scaffold-disjoint splits, Mondrian calibration by predicted-value bin gave no significant benefit on one target and a small benefit (about +0.013 in worst-bin coverage) on the other, while all methods remained below nominal coverage in at least one bin. Reporting conditional coverage under scaffold shift is therefore necessary, and more targets, covariate-shift-aware methods and an evaluated quantum predictor are the next steps.

## Data and code availability
ChEMBL (https://www.ebi.ac.uk/chembl/) is public (CC BY-SA 3.0). Code: repository `HQCA-Hybrid-Quantum-Classical-Drug-Discovery`, branch `paper/mondrian-conformal-affinity` (`fetch_chembl.py`, `paper_eval_v2.py`, `make_figures.py`); public link [to be added after attorney clearance].

## References (verified 2026-10-25 against Crossref, arXiv and PMLR records; NeurIPS volume for ref. 8 not checked against the proceedings site)
1. Vovk V., Gammerman A., Shafer G. *Algorithmic Learning in a Random World.* Springer, 2005 (2nd ed. 2022, doi:10.1007/978-3-031-06649-8).
2. Lei J., G'Sell M., Rinaldo A., Tibshirani R.J., Wasserman L. Distribution-free predictive inference for regression. *J. Am. Stat. Assoc.* 113(523), 2018. doi:10.1080/01621459.2017.1307116
3. Angelopoulos A.N., Bates S. A gentle introduction to conformal prediction and distribution-free uncertainty quantification. arXiv:2107.07511, 2021.
4. Svensson F., Aniceto N., Norinder U., Cortes-Ciriano I., Spjuth O., Carlsson L., Bender A. Conformal regression for quantitative structure-activity relationship modeling - quantifying prediction uncertainty. *J. Chem. Inf. Model.* 58(5), 1132-1140, 2018. doi:10.1021/acs.jcim.8b00054 [author list beyond the first four: check on the paper]
5. Cortes-Ciriano I., Bender A. Concepts and applications of conformal prediction in computational drug discovery. arXiv:1908.03569, 2019.
6. Vovk V. Conditional validity of inductive conformal predictors. *Proc. 4th Asian Conf. on Machine Learning*, PMLR 25, 475-490, 2012. (arXiv, Sept 2012)
7. Foygel Barber R., Candes E.J., Ramdas A., Tibshirani R.J. The limits of distribution-free conditional predictive inference. *Information and Inference* 10(2), 455-482, 2021 (online 2020). doi:10.1093/imaiai/iaaa017
8. Tibshirani R.J., Foygel Barber R., Candes E.J., Ramdas A. Conformal prediction under covariate shift. *NeurIPS* 32, 2019. arXiv:1904.06019
9. Gaulton A., Hersey A., Nowotka M., et al. The ChEMBL database in 2017. *Nucleic Acids Res.* 45(D1), D945-D954, 2017. doi:10.1093/nar/gkw1074
10. Bemis G.W., Murcko M.A. The properties of known drugs. 1. Molecular frameworks. *J. Med. Chem.* 39(15), 2887-2893, 1996. doi:10.1021/jm9602928
11. Rogers D., Hahn M. Extended-connectivity fingerprints. *J. Chem. Inf. Model.* 50(5), 742-754, 2010. doi:10.1021/ci100050t
12. Breiman L. Random forests. *Machine Learning* 45(1), 5-32, 2001. doi:10.1023/A:1010933404324

## Figures
Fig. 1 `paper-results/figures/fig1_coverage_by_bin.png`; Fig. 2 `fig2_paired_difference.png`; Fig. 3 `fig3_shot_noise.png`.
