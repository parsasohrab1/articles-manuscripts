# Gas-turbine digital twin -> MIMAR2027 (deadline 2027-02-19) — draft abstract and checklist
Repo: repos/gas-turbine, branch `paper/pems-drift-monitoring` (research/pems_drift, 3 tests pass)

## Draft title
Keeping Emission Soft Sensors Honest Under Drift: Adaptive Conformal Intervals on Five Years of Gas-Turbine Data

## Draft abstract
Predictive emissions monitoring systems (PEMS) are trained once and then trusted for years, although turbine degradation and ambient regimes drift. Using 36,733 hourly records
from a public gas-turbine data set (2011-2015), we train a gradient-boosting NOx and CO soft sensor on the first 1.6 years and compare a frozen split-conformal interval with adaptive
conformal inference (ACI) fed by sparse reference measurements. Frozen 90% intervals lost coverage to 0.75, 0.41 and 0.32 for NOx in 2013-2015, while ACI held 0.90 in every year at the cost of
widening the median interval from 17.1 to 32.7. The width trace therefore serves as a drift indicator for recalibration scheduling. [Sparse-label regimes, other plants: to be measured.]

## Checklist
- [ ] Read MIMAR2027 call (https://ima.org.uk/29258/...): abstract/paper format, deadline; confirm with attorney which digital-twin claim files cover the repo (only 8421 read)
- [ ] Test ACI with 1-5% reference labels, other gamma values, and a physics-based baseline
- [ ] Figures: coverage vs month, width trace, alpha_t trace; cite Kaya et al. 2019 dataset and Gibbs & Candes 2021
- [ ] Prior-art: full search in Espacenet/Lens/USPTO for conformal + emissions (partial search done: none found)
- [ ] Authors/affiliations, COI, code link (no push before attorney clears); submission by the user
