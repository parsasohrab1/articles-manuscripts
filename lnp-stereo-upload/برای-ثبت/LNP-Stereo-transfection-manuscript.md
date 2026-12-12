# Stereochemistry-Aware Representations for Predicting Lipid-Nanoparticle Transfection: A Preliminary Study on Cis/Trans Lipids

Stereochemistry-Aware Representations for Predicting Lipid-Nanoparticle Transfection: A Preliminary Study on Cis/Trans Lipids

Mohammad Parsa Sohrabi · Parsa International Group, Istanbul, Türkiye · oil.ms.sohrabi@gmail.com

Abstract

Ionizable lipids with cis or trans unsaturation can differ in potency, but common fingerprints may ignore double-bond geometry. Using public data (about 1,100 lipids for training; a 200-lipid cis/trans library for testing, with constitutional overlaps removed), a random-forest regressor with a stereo-aware Morgan fingerprint reduced transfer RMSE on pure isomers from 2.24 to 1.83 and raised Spearman correlation from 0.50 to 0.58 relative to a stereo-blind fingerprint in a single-seed author run, whereas explicit Z/E counts did not help. The training set contains no isomer-only pairs, so isomer discrimination itself remains untested. Multi-seed confidence intervals, GNN/ChemBERTa baselines, and matched cis/trans pairs are not measured in this pack environment and are listed as gaps. This study is distinct from the blocked IPIND nanocarrier-design platform paper.

Keywords: lipid nanoparticles; stereochemistry; Morgan fingerprint; transfection; TRL3

1. Introduction

Machine-learning models for ionisable-lipid transfection often use topology-only fingerprints. Double-bond geometry (cis/trans) can change potency, so a representation that is blind to geometry may transfer poorly to isomer libraries. We report a preliminary stereo-aware fingerprint study on public AGILE-style data.

2. Methods (as documented)

Training: public ionisable-lipid transfection set (~1,100 lipids). Test: 200-lipid cis/trans library with constitutional overlaps removed. Model: random forest on stereo-aware Morgan fingerprints vs stereo-blind Morgan and explicit Z/E counts. Product component: barekat-gen-therapy research/lnp_shift (TRL4 for a related conformal shift component; stereo numbers below are author-reported preliminary).

3. Results (preliminary, single seed)

Author-reported single-seed transfer: stereo-aware RF RMSE 1.83 vs stereo-blind 2.24; Spearman 0.58 vs 0.50. Explicit Z/E counts did not help. These figures are NOT re-run in this Cloud Agent environment (public LANTERN/AGILE files not available here).

4. Limitations and gaps

Single seed; no matched isomer-only pairs; no GNN/ChemBERTa; attorney review of stereo featurisation vs patent claims required before submission. AiMH 2027 abstract track is separate (deadline 2027-02-28).

5. Conclusion

Stereo-aware fingerprints may improve transfer to cis/trans LNP libraries in a preliminary single-seed study. The honest next step is multi-seed CIs and matched pairs before claiming a journal-grade methods result beyond proof-of-concept.

Declarations

Author: Mohammad Parsa Sohrabi (oil.ms.sohrabi@gmail.com). Funding: None. Competing interests: as in cover letter.

Appendix — source checklist excerpt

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
