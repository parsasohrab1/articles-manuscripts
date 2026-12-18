Digital-Twin Drift Monitoring with Conformal Residual Bands on NASA PCoE Battery Ageing Cycles: Leave-One-Cell-Out and Cross-Batch External Validation

Mohammad Parsa Sohrabi

Chairman of the Board, PetroPalaToos, Iran

Corresponding author: info@petropala.com (secondary contact: oil.ms.sohrabi@gmail.com)

ORCID: not supplied in the current package; do not enter a placeholder.

Abstract

Reliable digital-twin monitoring requires detecting residual drift while preserving prediction-interval calibration across ageing cells and batches. We evaluate a conformal residual-band prototype on NASA PCoE lithium-ion battery data, using 636 primary observations from cells B0005, B0006, B0007 and B0018, plus 2,125 observations from 29 external cells. On the held-out B0018 stream (n=132), mean absolute error was 0.093 Ah and empirical interval coverage was 0.970. External performance was markedly weaker: macro-MAE was 0.529 Ah and macro-coverage was 0.308, showing that primary-cell calibration did not transfer reliably across batches. Streaming replay also produced frequent drift alerts on several cells. These results demonstrate a research prototype for residual monitoring, while identifying cross-cell recalibration and independent validation as prerequisites to operational use. The study uses public data and does not represent OEM or plant deployment.

Keywords: digital twin; drift detection; conformal prediction; NASA battery; reliability

1. Introduction

This manuscript is prepared for Reliability Engineering & System Safety (Q1 Safety, Risk, Reliability and Quality (Scimago SJR ~2.84)) on the subscription publication track (no Gold OA / no APC). RESS Q1 reliability venue for digital-twin drift / residual monitoring on NASA battery ageing with leave-one-cell-out and cross-batch external validation.

2. Data and methods

The primary records are NASA PCoE lithium-ion battery ageing data (Saha and Goebel, 2007). Split-conformal predictive inference is grounded in Lei et al. (2018) and Vovk et al. (2005); adaptive conformal methods under distribution shift are discussed by Gibbs and Candès (2021). Datasets, splits, replay rules and exact results are documented in the companion results.json. The current download script uses a third-party mirror of the NASA data; this retrieval route should be reconciled with the official NASA archive before final publication. No synthetic data are presented as plant measurements.

3. Results

TRL5 — integrated prototype validated on real NASA PCoE Li-ion ageing cycles (primary FY08Q4 cells B0005/6/7/18) in a relevant operational-replay environment (cycle-stream twin residual monitoring with latency/drift/failure-case reporting), with external validation on independent NASA PCoE cells from other batches. Not OEM digital-twin plant deployment.

Held-out B0018: n=132, MAE=0.0932 Ah, coverage=0.970.

External cells n=29, macro-MAE=0.5293.

4. Limitations

TRL5 here means an integrated prototype validated on real public data in a relevant operational-replay environment — not operator plant / TSO / OEM deployment.

5. Data and code availability

Public download scripts and results: articles-manuscripts/untouched-products/twindrift/ (dedicated product-repo push was HTTP 403 for the cloud agent token).

6. Declarations

Funding: None.

Competing interests: The author is Chairman of the Board of PetroPalaToos, which develops industrial software. The study uses public NASA battery data and does not report company-client deployment or proprietary plant measurements.

AI use: Drafting/assembly assisted by an AI coding agent; reported numbers from executed runs only.

Ethics: Public datasets only.

References

Gibbs, I. and Candès, E. (2021). Adaptive Conformal Inference Under Distribution Shift. Advances in Neural Information Processing Systems 34. https://doi.org/10.48550/arXiv.2106.00170.

Lei, J., G'Sell, M., Rinaldo, A., Tibshirani, R.J. and Wasserman, L. (2018). Distribution-Free Predictive Inference for Regression. Journal of the American Statistical Association, 113(523), 1094–1111. https://doi.org/10.1080/01621459.2017.1307116.

Saha, B. and Goebel, K. (2007). Battery Data Set. NASA Prognostics Data Repository, NASA Ames Research Center. Dataset information: https://www.nasa.gov/ames/intelligent-systems/pcoe/datasets/.

Vovk, V., Gammerman, A. and Shafer, G. (2005). Algorithmic Learning in a Random World. Springer. https://doi.org/10.1007/b106715.

Built for Reliability Engineering & System Safety · 2026-12-12 23:52 Asia/Tehran
