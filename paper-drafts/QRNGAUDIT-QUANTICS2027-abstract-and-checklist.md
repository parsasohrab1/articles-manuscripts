# QRNG-Audit (new product) -> QUANTICS 2027 (deadline 2027-03-25) — draft abstract and checklist
Repo: repos/qrng-audit (new local git repo, 3 tests pass).
## Draft title
A False-Alarm-Controlled Audit of Quantum Random Bits from Nine IBM Quantum Computers
## Draft abstract
Random bits drawn from superconducting qubits are often called quantum random numbers without a calibrated check of their statistics. We present QRNG-Audit, which combines five per-sequence tests with a per-device uniformity test and Benjamini-Hochberg control across tests, and evaluate it on raw 8192-bit outputs of QRNG circuits from nine IBM devices (Zenodo 10542216) alongside controls with known truth. Ideal controls (Python PRNG, secrets, random.org, pi digits) raised no alarm, PRNG streams with 1-9% bias were flagged, and 23 of 28 device-circuit combinations were flagged, mostly through a small excess of zeros. A 0.5% bias (about 1M bits) was not detected, which bounds the power of the protocol. [Min-entropy estimation, post-processing, newer devices: to be measured.]
## Checklist
- [ ] Read QUANTICS 2027 call: format, length, deadline 2027-03-25
- [ ] Cite and differentiate: arXiv 2401.12250 (nine IBM systems, 18 tests), arXiv 1906.04410 (qubit bias), NIST SP 800-22 / 800-90B
- [ ] Add min-entropy (SP 800-90B) estimators, extractor post-processing, power curves vs bias, newer IBM backends (needs IBM account — not done)
- [ ] Data licence CC BY 4.0 (cite Zenodo 10542216); attorney check; authors/COI/code link; submission by the user
