# HQCA -> IQIM 2027 (deadline 2026-10-30) — draft, results and checklist (updated 2026-10-25)
Repo: repos/HQCA-Hybrid-Quantum-Classical-Drug-Discovery, branch `paper/mondrian-conformal-affinity` (local, not pushed)

## Venue check
IQIM 2027 = International Conference on Intelligent Engineering, Quantum Computing & Innovation Management, Taichung, Taiwan, 2027-10-04; deadline 2026-10-30 (source: myhuiban.com/conference/5915, third-party aggregator). Official site, page limit, template and submission system are NOT visible (login needed) — **owner must read the official call**. Scope lists quantum ML explicitly; drug discovery is not listed, so fit is moderate. (The URL myhuiban.com/conference/5789 in the earlier checklist was a different conference, NQComp 2027, deadline already passed — ignore it.)

## Draft title
Does Mondrian Calibration Fix Conditional Coverage of Conformal Affinity Intervals? A Two-Target Scaffold-Split Study, with a Shot-Noise Budget for Quantum Readouts

## Draft abstract
Hybrid quantum-classical pipelines for ligand-binding prediction return point estimates whose reliability is rarely quantified. We test whether Mondrian split-conformal prediction (calibration within three bins of the predicted affinity) improves coverage over a single global conformal quantile when test molecules come from unseen scaffolds. Using experimental pChEMBL values for two ChEMBL targets (COX-2, 4,392 molecules; EGFR, 10,734 molecules), a scaffold-disjoint 60/20/20 split, a random-forest/Morgan-fingerprint predictor and ten random scaffold partitions, nominal 90% intervals reach 0.898 (COX-2) and 0.900 (EGFR) marginal coverage with either method. In the worst predicted-affinity bin coverage stays below nominal (global 0.864 / Mondrian 0.853 on COX-2; 0.869 / 0.882 on EGFR). The paired Mondrian-minus-global difference in worst-bin coverage is −0.011 (95% CI −0.033 to 0.010; 3/10 seeds positive) on COX-2 and +0.013 (95% CI 0.002 to 0.024; 8/10 seeds positive; Wilcoxon p = 0.037) on EGFR, i.e. small, target-dependent and not a general fix. We also give the binomial shot-noise standard deviation of a Pauli-Z readout as a budget against model error. [Evaluation of a quantum predictor, hardware data and further targets: to be measured.]

## Measured results (paper-results/two_target_10seed.json; RF 200 trees, Morgan r=2 1024 bits; 10 seeds; 95% t-intervals)
| Target | alpha | n | cov global / Mondrian | worst-bin cov global / Mondrian | d worst-bin (M−G) [95% CI] | seeds + | Wilcoxon p |
|---|---|---|---|---|---|---|---|
| COX-2 | 0.1 | 4392 | 0.898 / 0.898 | 0.864 / 0.853 | −0.011 [−0.033, 0.010] | 3/10 | 0.30 |
| COX-2 | 0.2 | 4392 | 0.800 / 0.798 | 0.742 / 0.733 | −0.009 [−0.031, 0.012] | 3/10 | 0.36 |
| EGFR | 0.1 | 10734 | 0.900 / 0.900 | 0.869 / 0.882 | +0.013 [0.002, 0.024] | 8/10 | 0.037 |
| EGFR | 0.2 | 10734 | 0.799 / 0.800 | 0.753 / 0.770 | +0.018 [0.004, 0.031] | 8/10 | 0.020 |

Interpretation (honest): marginal coverage is fine for both methods; conditional (worst-bin) coverage is below nominal for both because scaffold shift breaks exchangeability. Mondrian helps only on the larger target and by about 1–2 points; four tests across two alphas are not multiplicity-corrected. Earlier 5-seed COX-2 descriptor-feature numbers (0.860 -> 0.872) are superseded and should not be quoted.

## Checklist
- [x] Second real dataset (ChEMBL CHEMBL203 EGFR, downloaded by `fetch_chembl.py`) and 10 seeds with CIs and paired test
- [ ] Obtain the HQCA claim file (still missing) and get patent attorney review — mandatory; until then do not describe the HQCA quantum pipeline beyond the README already public
- [ ] Owner reads the official IQIM call: page limit, template, submission system; confirm 2026-10-30
- [ ] Quantum-predictor comparison (simulator) — not done; claims in the paper must stay classical-predictor only
- [ ] Figures: coverage by bin (global vs Mondrian, both targets), width, shot-noise vs model error
- [ ] Full manuscript text (Introduction, Methods, Results, Limitations, References) — not yet written
- [ ] Cite ChEMBL (CC BY-SA 3.0), authors/affiliations, COI, code link (no push before attorney clears)
- [ ] Final submission by the user
