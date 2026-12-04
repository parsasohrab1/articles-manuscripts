# IPIND -> ICMHI 2027 (deadline 2026-12-10) — draft abstract and checklist
Repo: repos/N---Barekat---IPIND---Intelligent-Platform-for-Integrated-Nanocarrier-Design, branch `paper/applicability-domain`

## Draft title
How Reliable Are Conformal Prediction Intervals for Lipid-Nanoparticle Activity Models Under Chemical-Series Shift?

## Draft abstract (to be revised after more experiments)
Data-driven models are increasingly used to prioritise ionizable lipids for nucleic-acid delivery, yet their uncertainty
is rarely audited under realistic distribution shift. We study split-conformal prediction intervals and a
fingerprint-based applicability-domain (AD) normalisation on a public set of 1100 ionizable lipids with measured HeLa
transfection efficiency. Using leave-one-chemical-series-out evaluation with a random-forest regressor on Morgan fingerprints,
nominal 90% intervals reached a mean empirical coverage of 0.72 (worst series 0.20); AD-normalised intervals calibrated
on randomly sampled data were vacuously wide, and calibrating on held-out series gave 0.78 mean coverage (worst 0.33).
The results show that exchangeability-based guarantees fail under series shift and that applicability-domain scores alone
do not repair them. [Additional models, seeds, and a shift-aware remedy: to be measured.]

## Checklist
- [ ] Read ICMHI call for papers (https://www.myhuiban.com/conference/3352) — page limit, template, review mode
- [ ] Patent attorney review (mandatory; see docs/paper/APPLICABILITY_DOMAIN.md "must not be disclosed")
- [ ] More seeds + second regressor + more datasets (LNP-622 etc.); fix a shift-aware method (e.g. group-weighted conformal)
- [ ] Figures: coverage per series, width vs distance, risk-coverage curve
- [ ] Data licence check for LANTERN/AGILE; cite arXiv:2507.03209
- [ ] Authors/affiliations, conflict-of-interest, code link (do not push before attorney clears)
- [ ] Final submission by the user in the conference system (not done by Claude)
