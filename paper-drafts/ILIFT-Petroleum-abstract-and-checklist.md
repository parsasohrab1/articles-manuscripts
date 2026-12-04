# IntelliLift -> Petroleum (KeAi) special issue — draft abstract and checklist
Repo: repos/ilift, branch `paper/alarm-lead-time` (research/lift_alarm, 3 tests pass). No deadline in the queue entry — check the call.
## Draft title
Instance-Level False-Alarm Control for Well-Sensor Alarms: Conformal Thresholds Evaluated on Real Petrobras 3W Events
## Draft abstract
Alarm thresholds for oil-well monitoring are usually tuned by hand. We calibrate a per-well baseline z-score alarm with a split-conformal threshold over normal operating instances so that the probability of a false alarm on a new normal instance is bounded by alpha. On real 3W instances (82 normal, 32 faults of four types; alpha = 0.1) the held-out false-alarm rate was 0.12, faults were detected at some point in 75-100% of instances, but only 25-47% were flagged before the labelled event onset, with median lead times from -62 to +23 minutes. The protocol is simple and auditable but its lead time depends strongly on the fault type. [More instances, additional wells and field data: to be measured.]
## Checklist
- [ ] Read the Petroleum (KeAi) special-issue call: scope, deadline, article type, APC
- [ ] Attorney: claim 1566 adjacency; identify IntelliLift's own claim file (not found)
- [ ] Use many more 3W instances (full dataset ~ 3 GB; this used a small subset), per-event ROC/lead-time curves, compare with isolation forest and CUSUM
- [ ] Cite 3W (Vargas et al. 2019; Petrobras) and conformal anomaly detection literature; authors/COI/code link; submission by the user
