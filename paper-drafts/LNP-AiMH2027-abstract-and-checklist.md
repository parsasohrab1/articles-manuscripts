# LNP gene-vector design (barekat-gen-therapy) -> AiMH 2027 (deadline 2027-02-28) — draft abstract and checklist
Repo: repos/lnp, branch `paper/cis-trans-stereo` (research/cis_trans, 3 tests pass). WARNING: preliminary, single-seed result.
## Draft title
Does Double-Bond Geometry Matter for Machine-Learning Predictions of Ionizable-Lipid Transfection? Transfer from AGILE to a cis/trans Library
## Draft abstract
Ionizable lipids with cis or trans unsaturation can differ in potency, but common fingerprints may ignore double-bond geometry. Using public data (1,100 lipids for training; a 200-lipid cis/trans library for testing, with constitutional overlaps removed), a random-forest regressor with a stereo-aware Morgan fingerprint reduced transfer RMSE on pure isomers from 2.24 to 1.83 and raised Spearman correlation from 0.50 to 0.58 relative to a stereo-blind fingerprint, whereas explicit Z/E counts did not help. The training set contains no isomer-only pairs, so isomer discrimination itself remains untested. [Seeds, GNN models, matched pairs: to be measured.]
## Checklist
- [ ] Read AiMH 2027 call (format, length, deadline 2027-02-28)
- [ ] Repeat with >= 10 seeds and confidence intervals; add GNN/ChemBERTa; obtain matched cis/trans pairs
- [ ] Attorney: confirm stereo featurisation is outside application 3426 and sibling gene-therapy applications; full prior-art search
- [ ] Cite LANTERN (arXiv 2507.03209), AGILE, TransMA; authors/COI/code link; submission by the user
