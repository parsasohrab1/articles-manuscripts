# qshot-lab (new product) -> QIP 2027 poster (deadline 2026-12-04) — draft abstract and checklist
Repo: repos/qshot-lab (new local git repo, branch main, not pushed). Tests: 3 pass.

## Draft title
Choosing a Measurement Estimator Under a Fixed Shot Budget: a Reproducible Benchmark of Per-Term, Weighted and Classical-Shadow Estimation

## Draft abstract (revised 2026-10-23 after testing on real molecular Hamiltonians)
Estimating Pauli-sum observables dominates the cost of variational quantum algorithms. We compare uniform, |c|-weighted and adaptive (pilot + Neyman) shot allocation and classical shadows at fixed total shots. On random 3-qubit Hamiltonians (simulated inputs) adaptive allocation reduced RMSE by 13% relative to uniform at 2000 shots (0.158 vs 0.181) and shadows by 5%. On computed STO-3G Hamiltonians of H2 and HeH+, however, shadows were 2-3 times worse than uniform at every budget, |c|-weighted allocation was worse than uniform, and adaptive allocation ranged from 9% better to 20% worse than uniform, while the oracle allocation using true variances was best. The ranking therefore depends on the Hamiltonian structure, which random benchmarks hide. [Commuting-term grouping, hardware data, more molecules: to be measured.]

## Checklist
- [ ] Real data: replace random Hamiltonians by molecular ones (PySCF/OpenFermion, public) and, if possible, public hardware-run data — searched Zenodo for classical-shadow experimental datasets: nothing usable found
- [ ] Read QIP 2027 poster instructions (page/poster format, abstract length, deadline 2026-12-04)
- [ ] Patent attorney check (docs/PATENT_NOTE.md) — product defined as new, no claim file exists
- [ ] More draws/qubits, confidence intervals, a figure of RMSE vs shots
- [ ] Authors/affiliations, COI, code link (do not push before attorney clears); submission by the user
