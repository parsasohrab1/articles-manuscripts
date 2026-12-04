# FIDPS -> IAI2027 (deadline 2026-12-31) — draft abstract and checklist
Repo: repos/fidps, branch `paper/log-zonation` (research/log_zonation, 3 tests pass). WARNING: neutral/negative result; no FIDPS-specific data.

## Draft title
What Do Unsupervised Zonation Methods Recover from Well Logs? A Boundary-Level Evaluation Against Facies on Eight Real Wells

## Draft abstract
Unsupervised zonation of logging data is a common preprocessing step in industrial AI workflows for drilling and formation evaluation, yet its agreement with geological labels is rarely quantified. We evaluate penalised binary segmentation
of standardised multi-log data against facies boundaries on eight wells from a public Kansas data set (tolerance 1.5 ft). At comparable numbers of predicted boundaries (about 20), segmentation reached F1 = 0.55 (precision 0.85, recall 0.41) versus 0.62 for a
gradient-threshold baseline, and stricter penalties cut recall to 0.14 while precision stayed near 0.9. The results indicate that log-derived zones are far coarser than facies and that cheap baselines are competitive. [Application to formation-damage data: to be measured.]

## Checklist
- [ ] IAI2027 (EasyChair https://easychair.org/cfp/iai2027): format, page limit, deadline; confirm that a negative-result paper suits the venue — or choose a stronger FIDPS-linked contribution
- [ ] Attorney: read full claims of 7533, 9411, 9412 and confirm that zonation is outside them; full prior-art search
- [ ] Add real drilling/formation-damage data (none available to Claude) and more public wells (FORCE 2020)
- [ ] Authors/affiliations, COI, data licence (SEG 2016), code link; submission by the user
