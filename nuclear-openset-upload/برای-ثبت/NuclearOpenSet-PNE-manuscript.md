# Open-Set Identification of Nuclear Plant Accidents: How Reliably Are Unknown Accident Types Detected in Simulator Data?

**محمد پارسا سهرابی** (Mohammad Parsa Sohrabi)  
Petro Pala Toos, Tehran, Iran  
Corresponding author: oil.ms.sohrabi@gmail.com

## Abstract
Accident-type classifiers trained on simulator data will eventually face transients absent from training. On 316 public NPPAD PWR runs across 12 accident types we evaluate leave-one-type-out open-set detection with a random-forest classifier, a calibrated maximum-softmax-probability reject rule (about ten percent false rejection on known validation runs), and Mahalanobis and energy scores in a fixed PCA subspace. At 300 s after accident insertion the reject rule flags held-out types on 0.296 of runs on average (per-type range 0.00–0.99), while accepted known test runs remain 0.985 accurate; closed-set accuracy without reject is 0.935. Mahalanobis and energy scores detect 0.110 and 0.065 of held-out runs with mean AUROC 0.615. Detection is high for some types and near zero for others (e.g. SLBOC), so a reject option is auditable but not uniformly sufficient. Evidence is simulator-only; no plant or operator field study.

## Keywords
nuclear power plant; accident identification; open-set recognition; NPPAD; simulator data; reject option

## 1. Introduction
The NPPAD benchmark provides multivariate PCTRAN-style PWR accident simulations with labelled transient types. Most published work reports closed-set classification accuracy. Operational and safety analysis also needs to know whether a classifier will **abstain** or **flag** when the true transient type was never seen in training — especially when early windows already force a decision.

Nuclear Engineering and Technology declined NETJOURNAL-D-26-02677 for quality with no external review. This revision reproduces all metrics from public data, documents baselines, and retargets to Progress in Nuclear Energy with explicit limits. The study is **not** the conformal display-timing analysis prepared for the separate npp-hmi manuscript on the same corpus.

## 2. Data and task
We use 316 NPPAD Operation_csv runs (FLB=28, LLB=28, LOCA=28, LOCAC=28, LR=28, MD=28, RI=27, RW=28, SGATR=28, SGBTR=28, SLBIC=9, SLBOC=28). Accident insertion at t = 20 s; 10 s sampling; 97 plant variables per step. Features at window end time τ seconds after insertion: change from t = 0, short slope, and running maximum deviation (standardised on training runs).

**Task:** leave-one-accident-type-out. The held-out type is removed from training and calibration; all its runs are treated as unknown at test time together with known-type test runs.

## 3. Methods
- **Classifier:** random forest (200 trees), run-level train/calibration/test splits with five repeats per held-out type.
- **MSP reject:** threshold on maximum predicted class probability calibrated so about 90% of known validation runs are accepted (0.9 keep fraction).
- **Scores:** class-conditional Mahalanobis and multinomial logistic energy in a 10-component PCA subspace fit on known training runs; threshold from known calibration at α = 0.05.

**Baselines:** random forest point prediction without reject, maximum softmax probability reject (MSP) calibrated on known validation runs, class-conditional Mahalanobis distance in PCA subspace, multinomial logistic energy score in PCA subspace.

Reproduce: `python scripts/run_experiment.py` in repository folder `nuclear-openset-accidents/`.

## 4. Results
At **120 s**, mean unknown-type detection (MSP) is 0.559; at **300 s**, 0.296 with mean known false rejection 0.086. Per-type detection spans 0.00–0.99 at 300 s (Figure 1). Mahalanobis and energy scores detect 0.110 and 0.065 on average; mean Mahalanobis AUROC is 0.615 (Figure 4). Closed-set RF accuracy at 300 s is 0.935 without reject (Figure 3).

## 5. Discussion
Open-set performance is **type-dependent**: some held-out transients are easy to reject (e.g. LR, LLB) while others resemble the training library (SLBOC, LOCA, MD). A calibrated MSP gate preserves high accuracy on accepted known runs but does not uniformly protect against mis-labeling unfamiliar accidents. Mahalanobis and energy scores are not clearly superior on average here.

## 6. Limits
Simulator data only; no licensed operator HMI; no claim of regulatory readiness. Results depend on window length and the NPPAD subset fetched in the reproduction script.

## Data and code availability
NPPAD: https://github.com/thu-inet/NuclearPowerPlantAccidentData . Analysis code and `results.json`: https://github.com/parsasohrab1/articles-manuscripts (`nuclear-openset-accidents/`).
