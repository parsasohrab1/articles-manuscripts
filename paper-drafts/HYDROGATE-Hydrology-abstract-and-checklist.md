# HydroGate (new product) -> Hydrology (MDPI) special issue AI/ML in hydrology (deadline 2026-12-31) — draft abstract and checklist
Repo: repos/hydrogate (new local git repo, 3 tests pass). WARNING: the main experiment is a negative result.

## Draft title
Does Hydrograph-State Gating Help Machine-Learning Streamflow Forecasts? Evidence from Five USGS Rivers

## Draft abstract
Regime-specific models are a common remedy for the different physics of rising limbs and recessions. We test whether gating a gradient-boosting forecaster by hydrograph state (rising, recession, stable) improves 7-day-ahead log-flow
forecasts on five US rivers (USGS daily discharge, train 2000-2014, test 2015-2024). A single global model improved Nash-Sutcliffe efficiency over persistence on all gauges (e.g. 0.507 to 0.573 on the Potomac), whereas
state gating reduced skill on all five (e.g. 0.548 on the Potomac, 0.556 vs 0.619 on the Colorado) and did not improve low-flow errors. [Soft gating, probabilistic forecasts, other regions: to be measured.]

## Checklist
- [ ] MDPI Hydrology special issue page: exact topic fit, deadline, APC fee (MDPI charges an article processing charge) — check before deciding
- [ ] Decide: publish as negative result, or pivot the method (soft gating / mixture of experts / physics-based recession features) and re-measure
- [ ] Add Iranian catchment data (Iran Water Resources Management Co. / Ministry of Energy) if available; more gauges, CAMELS-US benchmark for comparison
- [ ] Patentability very low (see repo docs) — no patent filing needed; attorney sign-off still required per the portfolio rule
- [ ] Authors/affiliations, COI, data licence (USGS public), code link; submission by the user
