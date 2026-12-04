# ReadmitCal (new product) -> MIE 2027 (Medical Informatics Europe) — draft abstract and checklist
Repo: repos/readmitcal (local; 4 tests pass). Negative result.
## Draft title
Are Readmission Risk Models Already Calibrated? A Subgroup Calibration Audit on the UCI Diabetes 130-US Hospitals Data
## Draft abstract
Calibration is rarely audited by patient subgroup in readmission models. On 69,990 first admissions of diabetic patients (30-day readmission 9.0%), logistic regression and gradient boosting reached AUROC 0.645 and 0.647 and were already well calibrated (ECE about 0.007); Platt and isotonic recalibration did not improve ECE, and group-conditional isotonic recalibration did not reduce the largest subgroup calibration gaps (race 0.027, gender 0.005, age 0.007; worse for age groups after recalibration). Discrimination, not calibration, is the limiting factor. [Confidence intervals for subgroup gaps, temporal validation, other hospitals: to be measured.]
## Checklist
- [ ] MIE 2027 call: format, deadline (not in the queue entry); check topic fit
- [ ] Add confidence intervals for subgroup gaps and a temporal split; compare with published fairness audits of this dataset
- [ ] Attorney check (health-informatics applications 3422/3425); authors/COI; data citation (Strack et al. 2014, UCI, CC BY 4.0); submission by the user
