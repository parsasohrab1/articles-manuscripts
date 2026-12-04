# QGrid-Part (new product) -> IQICSA 2027 (deadline 2027-02-10) — draft abstract and checklist
Repo: repos/qgrid (new local git repo, 3 tests pass). WARNING: QAOA did not beat classical baselines in the measured experiment.

## Draft title
How Deep Must QAOA Be to Bisect a Real Power Grid? An Exact-Simulation Benchmark on the IEEE 14-Bus Network

## Draft abstract
Quantum approximate optimisation is often proposed for power-network partitioning, but few studies use real test-system topologies and compare against strong classical baselines. We simulate QAOA exactly on the
14-qubit weighted MaxCut instance derived from the IEEE 14-bus network (line weights from reactance) and compare with brute-force optimum, greedy local search and a spectral heuristic. QAOA reached approximation ratios of 0.817, 0.870 and 0.904 at depths p=1,2,3
against 0.985 for greedy search and 0.949 for the spectral heuristic, and a random cut gave 0.579. Depth-resolved results indicate that p>3 would be needed to match simple classical heuristics on this instance. [Larger grids, noise, balance constraints: to be measured.]

## Checklist
- [ ] Read IQICSA 2027 call (page limits, format) and the deadline
- [ ] Extend to min-cut with balance/generation constraints; larger grids via MPS/tensor-network simulation; noise models; more seeds
- [ ] Prior-art/patent search by a professional (low patentability expected); attorney sign-off per portfolio rule
- [ ] Authors/affiliations, COI, code link; submission by the user
