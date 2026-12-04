# Nuclear reactor digital twin -> Frontiers Research Topic — draft abstract and checklist
Repo: repos/nuclear, branch `paper/open-set-accident-id` (research/open_set, 3 tests pass). No deadline in the queue entry. Simulator data only.
## Draft title
A Conformal Reject Option for Early Accident-Type Identification in a Simulated PWR: How Often Is an Unseen Accident Flagged?
## Draft abstract
Accident-identification models trained on simulator data will meet unseen events. On 246 NPPAD simulations of 18 accident types, we calibrate a split-conformal reject threshold on the maximum class probability of a random forest using early-window features, and evaluate leave-one-type-out. Known types were falsely rejected at the target 10% (windows of 12-30 steps) and accepted known cases were classified correctly in 85-95%, but unseen types were detected in only 49% (12 steps) and 27% (30 steps) of cases on average, from 0% to 100% depending on the type, with AUROC between 0.75 and 0.98 at 12 steps. The reject option is simple and auditable but not sufficient on its own for unseen types resembling known ones. [Plant data, other models, true onset alignment: to be measured.]
## Checklist
- [ ] Find the Frontiers Research Topic page, deadline and article types (queue entry has none); APC applies
- [ ] Attorney: claims 1654/1782 adjacency; full prior-art search; cite open-set NPP diagnosis papers (KAERI 2024, Energy 2024, Applied Energy 2024)
- [ ] Align windows to accident onset, add more models (CNN prototypes, OpenMax) and all 1217 runs; no real plant data available
- [ ] Authors/COI/code link; data: NPPAD (MIT), cite Qi et al. 2022; submission by the user
