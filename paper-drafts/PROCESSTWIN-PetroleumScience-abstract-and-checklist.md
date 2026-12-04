# Petrochemical process twin (multi-grade PE) -> Petroleum Science (KeAi) — draft abstract and checklist
Repo: repos/process-twin, branch `paper/mi-soft-sensor` (research/mi_soft_sensor, 2 tests pass). No deadline in the queue entry. WARNING: negative result for data-driven models.
## Draft title
Can Data-Driven Soft Sensors Beat the Last Lab Value? Melt-Index Prediction on a Real Multi-Grade Polyethylene Line
## Draft abstract
Melt index in polyethylene plants is measured in the laboratory once a day, so soft sensors are used between assays. On the public SRMG industrial data (331 daily samples, three reactors, four grade codes; train samples 1-249, test 250-331), we compare ridge, PLS, random forest, gradient boosting and Gaussian-process models with naive baselines and add split-conformal intervals. Linear models failed to extrapolate (test R2 below -12), tree ensembles reached R2 = 0.30-0.36 and 95-99% interval coverage, but a baseline that simply carries forward the last lab value of the same grade was better (RMSE 0.262 vs 0.276 on log melt index). The result cautions against deploying data-driven soft sensors on short multi-grade records without such baselines. [Rolling-origin evaluation, just-in-time learning: to be measured.]
## Checklist
- [ ] Read the Petroleum Science (KeAi) special-issue call for scope, deadline and fees
- [ ] Identify the claim file for the AryaSasol/process-twin product; attorney review; full prior-art search
- [ ] Add rolling-origin and grade-specific models, JIT learning; compare with published SRMG results (Liu, Gao & Chen 2013)
- [ ] Data terms: academic use only, cite Liu, Gao & Chen 2013; authors/COI/code link; submission by the user
