# StratGuard (new product, replaces OGIM) -> Energy Geoscience special issue "AI for Energy Systems and Subsurface Engineering" (deadline 2026-10-31)
Repo: repos/stratguard (new local git repo, branch main, 3 tests pass)

## Draft title
Certified Facies Interpretation from Well Logs: Conformal Prediction Sets, Depth-Coherent Decoding and Geologist-in-the-Loop Abstention

## Draft abstract
Machine-learning facies interpretation is usually reported as an average accuracy, which hides where a model fails on a new well. We combine split-conformal
prediction sets calibrated on held-out wells with a Viterbi decoder restricted to the certified sets and driven by learned stratigraphic transition probabilities, and
flag depths whose set exceeds two facies for manual interpretation. On the public Kansas Hugoton facies data (9 wells, leave-one-well-out, random-forest classifier),
nominal 90% sets reached 0.90 mean coverage (worst well 0.75) with 2.8 facies per set; constrained decoding raised exact accuracy from 0.514 to 0.525 and
adjacent-facies accuracy from 0.907 to 0.911, and the non-abstained depths reached 0.578 accuracy at 51% abstention. [Stronger classifiers, additional fields: to be measured.]

## Checklist
- [ ] DEADLINE 8 days: check the call page (https://www.keaipublishing.com/en/journals/energy-geoscience/call-for-papers/special-issue-on-advances-in-artificial-intelligence-for-energy-systems-and-subsurface-engineering/) for exact deadline, article types and template
- [ ] PATENT FIRST: method is potentially patentable; attorney decision and a prior-art search (Google Patents/Espacenet/WIPO, CPC G01V, E21B 49, G06N) BEFORE any submission
- [ ] Improve the baseline (gradient boosting, more wells, e.g. FORCE 2020 open well-log set) and test other fields
- [ ] Data/licence and citation for SEG 2016 facies data (Hall 2016)
- [ ] Figures: coverage per well, set size vs depth, confusion with abstention; authors, COI, code link (no push before filing)
- [ ] Submission by the user
