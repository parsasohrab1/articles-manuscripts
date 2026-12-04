# Which Measurement Strategy Wins Under a Fixed Shot Budget? A Reproducible Benchmark on Molecular Hamiltonians of 4 and 12 Qubits

*Draft v1, 2026-10-25 — QIP 2027 poster route (https://qipconference.org/2027/call/: title, authors, abstract and a technical-manuscript PDF; poster server https://hotcrp.science.uva.nl/qip2027_posteronly/; deadline 2026-12-04 23:59 AoE; no page limit stated; the presenter must be the first HotCRP author). Authors, affiliations and conflict of interest: [to be completed by the owner]. All numbers come from `repos/articles-qshot-lab/results/experiments_v2.json` (figure: `results/rmse_vs_shots.png`). Patent note: no claim file exists for this product; attorney review is required before submission.*

## Abstract
The energy of a variational-quantum-eigensolver state is a sum of Pauli-string expectation values whose estimation cost is set by the shot budget. Many allocation strategies exist, but their relative merit is often shown on random Hamiltonians. We benchmark nine strategies at fixed total shots on computed STO-3G Hamiltonians of H2 (two bond lengths), HeH+ and LiH (two bond lengths; 631 Pauli terms, 12 qubits), using exact ground states and exact sampling statistics, with bootstrap 95% confidence intervals from 100–200 repeats. Strategies: per-term uniform, |c|-weighted, pilot-based adaptive and oracle-variance allocation, the same four on qubit-wise-commuting (QWC) groups, and classical shadows. Grouping reduces the RMSE to 0.41–0.53 of the per-term uniform RMSE on HeH+ and 0.22–0.30 on LiH (confidence intervals separated), but not distinguishably on H2 (0.77–0.98, mostly overlapping). Adaptive allocation on groups improves over uniform allocation on groups only for LiH at larger budgets (RMSE ratio 0.53–0.73, three of six cases) and for one H2 case, and is worse in one H2 case. |c|-weighting is worse than uniform on H2 and HeH+ (ratio above 1 in all nine cases) but better on LiH in five of six cases, and classical shadows are 1.9–3.1 times worse than per-term uniform on all 4-qubit systems (not run for LiH). The best realistic strategy therefore depends on the Hamiltonian, and a gap to the oracle variance allocation remains. All results are simulated sampling from computed ground states: no noise and no hardware data are included [hardware runs: to be measured].

## 1. Introduction
Variational algorithms estimate an energy E = Σ c_i ⟨P_i⟩ over many Pauli strings [Peruzzo et al., 2014]. With a fixed number of shots, the question is how to spend them. Early work allocated shots proportionally to coefficient magnitudes [Wecker et al., 2015]; later work groups commuting terms so that one measurement setting serves many terms [Verteletskyi et al., 2020], estimates variances adaptively [Kübler et al., 2020; related work on shot allocation in Wang et al., 2021], or abandons term-wise measurement for randomised classical shadows [Huang et al., 2020], derandomised [Huang et al., 2021] or locally biased [Hadfield et al., 2022] variants. Each is typically evaluated on its own problem set, which makes it hard to choose between them for a new Hamiltonian.

We contribute a small, fully reproducible benchmark that compares these families on the same real-chemistry Hamiltonians with the same shot budget and confidence intervals, and report where the common heuristics do not help. We do not propose a new estimator.

## 2. Methods
**Hamiltonians and states.** H2 (R = 1.4 and 3.0 bohr), HeH+ (R = 1.5 bohr) and LiH (R = 3.0 and 4.5 bohr) in the STO-3G basis, Jordan–Wigner mapping, built with PennyLane's quantum-chemistry module (4, 4, 4, 12, 12 qubits; 15, 15, 27, 631, 631 non-trivial terms plus identity). The state is the exact ground state in the correct particle-number sector, obtained by Lanczos iteration on H plus a number-penalty term. These are computed physics, not measured data.

**Sampling model.** For per-term strategies, the number of +1 outcomes of term i with s_i shots is Binomial(s_i, (1+⟨P_i⟩)/2); for groups, the outcome counts of s_g shots in the group's basis are Multinomial(s_g, p_g) over the 2^n bitstrings, and each term's eigenvalue is read from the bitstring. This is statistically identical to sampling shots. There is no gate or readout noise. Per-term strategies take at least one shot per term.

**Strategies.** *Per-term:* uniform; weighted (s_i ∝ |c_i|); adaptive (20% uniform pilot, then s_i ∝ |c_i|·σ̂_i from a Beta-posterior variance, counts pooled); oracle (s_i ∝ |c_i|·σ_i with the true σ_i, an unrealistic reference). *Grouped:* a greedy QWC partition (largest |c| first, giving 5, 5, 9, 177 and 169 groups); g_uniform (equal shots per group); g_weighted (s_g ∝ Σ|c|); g_adaptive (20% pilot, σ̂_g from pilot samples with a floor, remaining shots ∝ σ̂_g, counts pooled); g_oracle (s_g ∝ true σ_g). The variance-optimal split is s_g ∝ σ_g. *Classical shadows:* random Pauli bases per snapshot, unbiased estimator [Huang et al., 2020]; run only for the 4-qubit systems because the cost per snapshot grows with 2^n.

**Metrics.** RMSE of the energy estimate against the exact value over 200 (4-qubit) or 100 (12-qubit) independent repeats at budgets of 500, 2,000, 8,000 (4 qubits) and 5,000, 20,000, 80,000 shots (LiH); 95% CIs by bootstrap over repeats (1,000 resamples). We call two methods "separated" when their CIs do not overlap; this is conservative and no multiple-comparison correction is applied.

## 3. Results
Table 1 gives the RMSE of each strategy relative to per-term uniform (values below 1 are better); absolute RMSE of per-term uniform in the last column (hartree).

| System | shots | weighted | adaptive | oracle | shadows | g_uniform | g_weighted | g_adaptive | g_oracle | uniform RMSE (Ha) |
|---|---|---|---|---|---|---|---|---|---|---|
| H2 R1.4 | 500 | 1.33 | 1.18 | 0.76 | 2.78 | 0.89 | 1.23 | 0.95 | 0.71 | 0.0219 |
| H2 R1.4 | 2000 | 1.40 | 1.04 | 0.77 | 3.11 | 0.98 | 1.31 | 1.18 | 0.77 | 0.0103 |
| H2 R1.4 | 8000 | 1.26 | 0.92 | 0.72 | 2.89 | 0.92 | 1.19 | 0.83 | 0.66 | 0.0055 |
| H2 R3.0 | 500 | 1.15 | 1.08 | 0.72 | 2.44 | 0.86 | 0.90 | 0.75 | 0.64 | 0.0215 |
| H2 R3.0 | 2000 | 1.15 | 0.95 | 0.72 | 2.46 | 0.77 | 0.91 | 0.72 | 0.64 | 0.0107 |
| H2 R3.0 | 8000 | 1.08 | 0.94 | 0.67 | 2.69 | 0.92 | 0.79 | 0.74 | 0.68 | 0.0052 |
| HeH+ R1.5 | 500 | 1.52 | 1.20 | 0.83 | 1.94 | 0.48 | 0.70 | 0.46 | 0.33 | 0.0454 |
| HeH+ R1.5 | 2000 | 1.27 | 0.94 | 0.74 | 1.93 | 0.41 | 0.63 | 0.46 | 0.28 | 0.0261 |
| HeH+ R1.5 | 8000 | 1.43 | 0.96 | 0.90 | 2.05 | 0.53 | 0.68 | 0.56 | 0.32 | 0.0112 |
| LiH R3.0 | 5000 | 1.01 | 0.92 | 0.63 | n/a | 0.30 | 0.35 | 0.30 | 0.13 | 0.1028 |
| LiH R3.0 | 20000 | 0.92 | 0.72 | 0.51 | n/a | 0.29 | 0.31 | 0.22 | 0.13 | 0.0553 |
| LiH R3.0 | 80000 | 0.83 | 0.61 | 0.56 | n/a | 0.28 | 0.36 | 0.20 | 0.12 | 0.0255 |
| LiH R4.5 | 5000 | 0.75 | 0.65 | 0.55 | n/a | 0.22 | 0.22 | 0.24 | 0.09 | 0.1531 |
| LiH R4.5 | 20000 | 0.80 | 0.64 | 0.52 | n/a | 0.24 | 0.24 | 0.13 | 0.13 | 0.0714 |
| LiH R4.5 | 80000 | 0.70 | 0.51 | 0.57 | n/a | 0.23 | 0.27 | 0.13 | 0.10 | 0.0361 |

**Grouping.** g_uniform separates from per-term uniform in 10 of 15 cases: every HeH+ and LiH case (ratios 0.41–0.53 and 0.22–0.30) and one H2 case; the other five H2 cases overlap. The gain scales with the number of terms per group (631 terms into about 170 groups for LiH). **Weighting.** |c|-weighting has an RMSE above uniform in all nine H2 and HeH+ cases (ratio 1.08–1.52) and better on LiH (0.70–1.01). On groups, g_weighted is separated above g_uniform on H2 R1.4 and HeH+ and not distinguishable on LiH. **Adaptivity.** g_adaptive is separated below g_uniform in three LiH cases (ratio g_adaptive/g_uniform 0.73 for R3.0 at 80,000 shots, 0.53 and 0.57 for R4.5 at 20,000 and 80,000) and one H2 case (0.80), above it in one H2 case (about 1.2) and indistinguishable in the other ten. **Gap to the oracle.** g_adaptive stays above g_oracle in 10 of 15 cases with separated intervals. **Shadows** are 1.9–3.1 times worse than per-term uniform on all nine 4-qubit cases and were not run for LiH.

## 4. Discussion
For these molecules, grouping of qubit-wise-commuting terms is the dominant lever; allocation heuristics give secondary, system-dependent gains, and the ranking changes between H2, HeH+ and LiH. Coefficient-proportional allocation, a common default, is harmful on small systems. Classical shadows lose on these Hamiltonians, consistent with their design for many observables of low locality at once rather than a single energy. A remaining gap to the oracle suggests that better variance estimation from pilot data could still help, but we did not test other pilot fractions or estimators.

## 5. Limitations
Five Hamiltonians of two sizes with a minimal basis; exact ground states rather than VQE states; no noise, no readout error and no hardware data [to be measured]; a greedy QWC partition only (no general commutation, no overlap-aware or fermionic grouping); no comparison with derandomised or locally biased shadows, which are designed for exactly this task; one random seed per cell; separation by non-overlapping CIs without multiplicity correction; shadows not evaluated on LiH. The results should not be read as a ranking of the methods in general.

## 6. Conclusion
On computed 4- and 12-qubit molecular Hamiltonians, qubit-wise-commuting grouping reduced energy-estimation RMSE by about half to three quarters compared with per-term allocation at equal shots, adaptive allocation helped only in some cases, |c|-weighting and classical shadows did not help on small systems. A hardware-run benchmark and stronger shadow baselines are the next steps.

## Data and code availability
Hamiltonians are generated by `python run_experiments_v2.py` (PennyLane); no external data. Repository: `articles-qshot-lab`, branch `develop` (public link after attorney clearance).

## References (verified against Crossref records, 2026-10-25)
1. Peruzzo A., McClean J., Shadbolt P., et al. A variational eigenvalue solver on a photonic quantum processor. *Nat. Commun.* 5, 4213, 2014.
2. Wecker D., Hastings M.B., Troyer M. Progress towards practical quantum variational algorithms. *Phys. Rev. A* 92, 042303, 2015.
3. Verteletskyi V., Yen T.-C., Izmaylov A.F. Measurement optimization in the variational quantum eigensolver using a minimum clique cover. *J. Chem. Phys.* 152(12), 2020.
4. Kübler J.M., Arrasmith A., Cincio L., Coles P.J. An adaptive optimizer for measurement-frugal variational algorithms. *Quantum* 4, 263, 2020.
5. Wang G., Koh D.E., Johnson P.D., Cao Y. Minimizing estimation runtime on noisy quantum computers. *PRX Quantum* 2, 010346, 2021.
6. Huang H.-Y., Kueng R., Preskill J. Predicting many properties of a quantum system from very few measurements. *Nat. Phys.* 16, 1050–1057, 2020.
7. Huang H.-Y., Kueng R., Preskill J. Efficient estimation of Pauli observables by derandomization. *Phys. Rev. Lett.* 127, 030503, 2021.
8. Hadfield C., Bravyi S., Raymond R., Mezzacapo A. Measurements of quantum Hamiltonians with locally-biased classical shadows. *Commun. Math. Phys.* 391, 951–967, 2022.

## Figure
Fig. 1 `repos/articles-qshot-lab/results/rmse_vs_shots.png` — RMSE vs shots, five systems, bootstrap 95% CI bars.
