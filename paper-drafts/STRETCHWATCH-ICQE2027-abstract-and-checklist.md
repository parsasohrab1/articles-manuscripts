# StretchWatch (new product) -> ICQE 2027, Quantum Energy conference at MIT (deadline 2027-04-01) — draft abstract and checklist
Repo: repos/stretchwatch (new local git repo, 2 tests pass). No measured data: computed Hamiltonians only.
## Draft title
Where Hartree-Fock Fails as a VQE Starting Point: Exact Overlap and Entanglement Along Stretching Curves of H2, HeH+ and LiH
## Draft abstract
The Hartree-Fock (HF) determinant is the default reference state for variational quantum eigensolvers, but its usefulness depends on geometry. We diagonalise STO-3G qubit Hamiltonians exactly in the correct electron-number sector and report HF overlap with the ground state and the mean single-qubit entanglement entropy along stretching curves. The overlap for H2 falls from 0.99 at 1.0 bohr to 0.53 at 6 bohr, and for LiH from 0.98 at 2 bohr to 0.008 at 8 bohr, with entropy rising to 1 bit for H2, whereas HeH+ stays near 1 because it dissociates without static correlation. The results give geometry thresholds below which a plain HF start suffices (overlap above 0.9: R below about 2.6 bohr for H2 and 4.3 bohr for LiH, by linear interpolation on the computed grids). [Larger basis sets and active spaces, noise: to be measured.]
## Checklist
- [ ] Read the ICQE 2027 call (MIT; format, deadline 2027-04-01) — check it fits a quantum chemistry paper with "energy" relevance (e.g. battery/fuel molecules)
- [ ] Extend: more molecules (BeH2, H2O, N2), larger bases, active spaces, noise; add energy-material motivation (Li-ion electrolytes, fuel cells)
- [ ] Cite CAFQA, arXiv 2409.05939, arXiv 1809.05523; novelty is low — frame as reproducible reference table
- [ ] Attorney: check overlap with HQCA family; authors/COI/code link; submission by the user
