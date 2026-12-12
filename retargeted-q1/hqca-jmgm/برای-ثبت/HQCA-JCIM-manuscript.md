Distribution-Free Uncertainty Intervals for Binding-Affinity Predictions: Global versus Mondrian Conformal Calibration on EGFR
Mohammad Parsa Sohrabi · Parsa International Group, Istanbul, Türkiye · Parsa International Group, Istanbul, Turkey · oil.ms.sohrabi@gmail.com

Target journal: Journal of Chemical Information and Modeling (Scimago Q1 relevant category; hybrid subscription / no APC).
OA selection: Do NOT select ACS AuthorChoice / Open Access (APC USD 4,000–4,500). Publish under subscription track (SUB-0 → USD 0 APC).
Editor note: Cheminformatics uncertainty quantification on ChEMBL EGFR; RF stand-in for platform predictor; negative result on Mondrian stratification. Hybrid QC simulator evidence only — no wet-lab binding assay.

Abstract
Reliable use of machine-learning predictions in drug discovery requires an estimate of how far a predicted binding affinity can be trusted. We add distribution-free uncertainty intervals to the affinity predictions of a hybrid quantum–classical drug-discovery platform, treating the platform's predictor as a black box. Split conformal prediction gives intervals with a guaranteed marginal coverage, and a Mondrian variant calibrates separately within strata of the predicted value. We evaluated both on 3,884 EGFR molecules with measured activity from ChEMBL, using ten random seeds and both random and scaffold-based splits, for a nominal coverage of 0.90. Coverage was 0.896 (95% interval ± 0.009) for a random split and 0.894 (± 0.014) when whole chemical scaffolds were held out, so the marginal guarantee held under chemical-series shift. The Mondrian variant did not improve it: worst-stratum coverage was 0.870 against 0.868 for the global variant on a random split. Coverage within groups of true activity was weaker, with the worst group at 0.83 for a random split and 0.78 for the scaffold split for both variants, and the intervals were wide (about 2.8 pIC50 units, 3.3 under scaffold shift). We report this as a negative result for stratification and a caution for activity-conditional claims. The study uses one target and a random-forest stand-in for the platform's predictor; a second target and the platform's own predictor were not evaluated.
Keywords: conformal prediction; binding affinity; uncertainty quantification; ChEMBL; drug discovery
The study is summarised in the graphical abstract (Figure 1).

Figure 1. Graphical abstract: data, method and main finding.
Image specification: figures/fig1.png; graphical abstract; 1340 x 459 px; 170 x 58 mm at 200 dpi; PNG (indexed colour); 12 KB; source: manuscript abstract.
1. Introduction
A predicted binding affinity is useful in drug discovery only if the user knows how far to trust it. Chemists use predictions to rank molecules for synthesis and testing, and the cost of a wrong ranking is the loss of weeks of laboratory work. Most affinity predictors return a single number, and the error estimates that accompany them are either absent or derived from assumptions, such as Gaussian residuals, that are rarely checked. A quantum–classical drug-discovery platform adds a further reason for caution: its predictor may be a complex pipeline whose error behaviour is not known in advance.
Conformal prediction gives intervals that are valid in finite samples without assumptions about the predictor or the data distribution, provided the calibration and test molecules are exchangeable (Vovk et al., 2005; Lei et al., 2018; Angelopoulos and Bates, 2021). It can be wrapped around any model, which suits a platform whose predictor is treated as a black box. Two practical questions arise. First, does the guarantee survive the situation in which a model is used: new molecules from chemical series that were not in the training data? In drug discovery this is the rule rather than the exception. Second, an interval that is valid on average may be too narrow for some molecules and too wide for others; does calibrating separately for strata of the predicted value (a Mondrian approach) repair this?
We study both questions on a real target, the epidermal growth factor receptor (EGFR), with measured activities from ChEMBL. We compare global and Mondrian split-conformal intervals under random splits and under splits that hold out whole Bemis-Murcko scaffolds, and we also look at coverage within groups defined by the true activity. The answers are partly negative, and we report them as such.
2. Related work
Uncertainty quantification for molecular property prediction has used ensembles, Bayesian approximations and, more recently, conformal prediction. The reliability of a prediction is known to depend on its similarity to the training set: the closer a molecule is to the training data, the more accurate the prediction (Sheridan et al., 2004), and the idea of an applicability domain formalises this (Netzeva et al., 2005). Conformal prediction has been applied to drug–target interaction and affinity prediction in several recent studies, so the novelty of the method is limited; our searches found no study that reports, with ten seeds and confidence intervals, how global and Mondrian calibration compare on a ChEMBL target under both random and scaffold splits, but the search was not exhaustive.
Mondrian conformal prediction calibrates separately within categories and provides category-wise validity (Vovk et al., 2005). The choice of categories is the crux: categories defined by the predicted value are available at test time, whereas categories defined by the true activity are not, and the guarantee in the latter case is not attainable by any procedure that uses only the inputs.
3. Data
EGFR bioactivity data were taken from ChEMBL (Gaulton et al., 2012) in the form distributed with the TeachOpenCADD teaching platform (Sydow et al., 2019; CC BY 4.0): 3,884 distinct structures with pIC50 values between 1.6 and 11.4 (mean of duplicate measurements per structure) and 1,444 Bemis–Murcko scaffolds (Bemis and Murcko, 1996). The ChEMBL servers were not reachable from the working environment, so the GitHub copy of the talktorial data was used.
4. Method
Predictor. Molecules are encoded as Morgan fingerprints (radius 2, 2,048 bits; Rogers and Hahn, 2010) and a random forest of 200 trees with a minimum leaf size of 2 predicts pIC50 (Breiman, 2001). It stands in for the platform's predictor, which is not part of this study; the uncertainty layer does not depend on it.
Splits. Molecules are divided 60/20/20 into training, calibration and test parts, either at random or by scaffold. In the scaffold split, whole scaffold groups, in random order, are assigned to the parts, so that test molecules belong to chemical series that were absent from training and calibration (chemical-series shift). Ten random seeds are used for each split type.
Intervals. The nonconformity score is the absolute error on the calibration molecules. The global interval has the half-width given by the conformal quantile at level 0.90 of all calibration scores. The Mondrian interval uses a separate quantile for each tercile of the predicted value, estimated from the calibration predictions (a stratum with fewer than 30 calibration molecules falls back to the global quantile).
Metrics. We report the empirical coverage on the test molecules, the coverage within each tercile of the predicted value and the minimum of these (worst stratum), the coverage within three groups of the true activity (pIC50 below 6, between 6 and 8, and above 8; weak, medium and potent) and the minimum of these, and the mean interval width. Results are averages over seeds with 95% t-intervals.
The processing steps are shown in Figure 2.

Figure 2. Processing steps of the study.
Image specification: figures/fig2.png; flowchart; 1340 x 640 px; 170 x 81 mm at 200 dpi; PNG (indexed colour); 14 KB; source: manuscript method text.
The evaluation design is shown in Figure 3.

Figure 3. Evaluation design: what is compared and what is measured.
Image specification: figures/fig3.png; design diagram; 1340 x 600 px; 170 x 76 mm at 200 dpi; PNG (indexed colour); 16 KB; source: manuscript method text.
5. Results
The marginal guarantee held under both split types. The Mondrian variant gave no measurable gain. Coverage conditional on the true activity was lower for both variants and was lowest for scaffold splits.
Table 1. Conformal coverage for EGFR (nominal 0.90; mean ± 95% interval over 10 seeds).
Marginal coverage is shown in Figure 4.

Figure 4. Marginal coverage Error bars: 95% interval as given in the table.
Image specification: figures/fig4.png; bar chart; 1340 x 480 px; 170 x 61 mm at 200 dpi; PNG (indexed colour); 10 KB; source: manuscript Table 1.
Worst-group coverage is shown in Figure 5.

Figure 5. Worst-group coverage Error bars: 95% interval as given in the table.
Image specification: figures/fig5.png; bar chart; 1340 x 540 px; 170 x 69 mm at 200 dpi; PNG (indexed colour); 13 KB; source: manuscript Table 1.
Interval width is shown in Figure 6.

Figure 6. Interval width
Image specification: figures/fig6.png; bar chart; 1340 x 480 px; 170 x 61 mm at 200 dpi; PNG (indexed colour); 8 KB; source: manuscript Table 1.
6. Discussion and limitations
The central finding is reassuring on one point and cautionary on another. Reassuring: the marginal coverage stayed at the nominal level even when whole scaffolds were held out. That is better than one might fear, and it suggests that, for this target and predictor, the absolute-error distribution on molecules from new scaffolds is close to that on molecules from known scaffolds. A possible reason is that the scaffold split with random group order still leaves related molecules in training (different scaffolds can have similar substituents and activities), so the shift is moderate.
Cautionary: the intervals are about 2.8 pIC50 units wide, that is, about two orders of magnitude in potency, and they cover 78% to 84% of the molecules in the worst activity group. Because the intervals are valid on average over the data, they must over-cover the molecules that are easy to predict (those near the mean activity) and under-cover those at the extremes; the very potent molecules that a chemist is looking for are exactly the ones that are least well covered. Stratifying by the predicted value did not repair this, because the predictor shrinks towards the mean and the predicted value is therefore a poor proxy for the true activity. Claims of the form that a molecule predicted to be potent has a potency within the interval with 90% probability should not be made on the basis of marginal intervals.
Limits of the study. The study uses one target and a random-forest stand-in for the platform's predictor; a second target and the platform's own predictor were not evaluated. Fingerprint type and model were not varied. The scaffold split holds out scaffolds but not other forms of series shift, such as temporal splits that mimic a medicinal chemistry campaign. Duplicate measurements were averaged, which hides assay noise.
Figure 7 marks the limits of the evidence.

Figure 7. Scope of the evidence.
Image specification: figures/fig7.png; scope diagram; 1340 x 450 px; 170 x 57 mm at 200 dpi; PNG (indexed colour); 11 KB; source: manuscript limitations.
7. Conclusion
For EGFR in ChEMBL, split-conformal intervals around a black-box affinity predictor kept their nominal 0.90 coverage under random and scaffold splits (0.896 and 0.894). Mondrian calibration by predicted value gave no gain, and coverage within activity groups was weaker (worst group 0.83 and 0.78) and the intervals were wide. Marginal conformal intervals are a sound way to report reliability on average but should not be read as activity-conditional guarantees.
Implementation and reproducibility
The experiment is implemented in research/s_iqim_hqca (conformal intervals, scaffold and random splits, and the EGFR experiment), added to the drug-discovery platform repository with continuous integration. Six unit tests on synthetic data check the interval logic and the data handling. The result file holds the numbers of Table 1.
Data and code availability
The ChEMBL-derived EGFR data are public (CC BY 4.0 through TeachOpenCADD; ChEMBL itself is CC BY-SA 3.0). The code and result files are in the author's repository [visibility to be confirmed before submission] (research/s_iqim_hqca) and are available on request.
Declarations
Author contributions: the author designed the study, wrote the code, ran the experiments, analysed the results and wrote the manuscript.
The author received no specific external funding for this work.
Competing interests: The author is the founder and chief executive of Petro Pala Toos, which develops industrial AI products and has filed patent applications in related application areas. No claim of those applications is disclosed, implemented or evaluated in this paper; all methods used here are standard published components.
References
Angelopoulos, A.N. and Bates, S. (2021) A gentle introduction to conformal prediction and distribution-free uncertainty quantification. arXiv:2107.07511.
Bemis, G.W. and Murcko, M.A. (1996) The properties of known drugs. 1. Molecular frameworks. Journal of Medicinal Chemistry, 39(15), 2887–2893.
Breiman, L. (2001) Random forests. Machine Learning, 45(1), 5–32.
Gaulton, A. et al. (2012) ChEMBL: a large-scale bioactivity database for drug discovery. Nucleic Acids Research, 40, D1100–D1107.
Lei, J., G'Sell, M., Rinaldo, A., Tibshirani, R.J. and Wasserman, L. (2018) Distribution-free predictive inference for regression. Journal of the American Statistical Association, 113(523), 1094–1111.
Netzeva, T.I. et al. (2005) Current status of methods for defining the applicability domain of (quantitative) structure–activity relationships. Alternatives to Laboratory Animals, 33(2), 155–173.
Rogers, D. and Hahn, M. (2010) Extended-connectivity fingerprints. Journal of Chemical Information and Modeling, 50(5), 742–754.
Sheridan, R.P., Feuston, B.P., Maiorov, V.N. and Kearsley, S.K. (2004) Similarity to molecules in the training set is a good discriminator for prediction accuracy in QSAR. Journal of Chemical Information and Computer Sciences, 44(6), 1912–1928.
Sydow, D. et al. (2019) TeachOpenCADD: a teaching platform for computer-aided drug design using open source packages and data. Journal of Cheminformatics, 11, 29.
Vovk, V., Gammerman, A. and Shafer, G. (2005) Algorithmic Learning in a Random World. Springer.
