# Condition-based-maintenance dashboard (Park Naft) -> IEEE ISIE 2027 (deadline 2026-12-15) — draft abstract and checklist
Repo: repos/inno---inteligent---ref---park-naft, branch `paper/rul-lower-bound-alerts` (research/rul_alert, 3 tests pass)

## Draft title
Controlling Late Maintenance Warnings with Conformal Lower Bounds on Remaining Useful Life

## Draft abstract
Maintenance alerts raised from point predictions of remaining useful life (RUL) miss many late failures because over-estimation of RUL is the
costly error. We calibrate a one-sided split-conformal lower bound on RUL using held-out engines and raise an alert when the bound falls below a
maintenance horizon. On the NASA C-MAPSS FD001 turbofan benchmark (100 test engines, gradient-boosting regressor, 5 seeds, 30-cycle horizon),
the point-prediction rule missed 27.2% of engines that needed an alert, whereas the 90% and 95% conformal bounds missed 12.0% and 8.8%, with empirical
bound coverage of 0.93 and 0.96, at the price of false-alarm rates rising from 1.3% to 13.9% and 17.9%. [Validation on refinery rotating-equipment data and other
C-MAPSS subsets: to be measured.]

## Checklist
- [ ] Identify the covering patent claim file for the dashboard (not found) and get attorney review — mandatory
- [ ] Read ISIE 2027 author instructions (IEEE two-column template, page limit, deadline 2026-12-15)
- [ ] Add FD002–FD004, a second regressor, cost-based alert threshold selection, and real plant data if the client permits
- [ ] Figures: RUL vs bound curves, miss/false-alarm trade-off; cite C-MAPSS (Saxena & Goebel 2008)
- [ ] Authors/affiliations, COI, code link (do not push before attorney clears); submission by the user
