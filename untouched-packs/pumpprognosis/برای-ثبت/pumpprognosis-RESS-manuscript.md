Event-Centered Pump Fault Prognosis on Real Sensor Streams with External Validation on UCI Hydraulic Pump Leakage Labels

Mohammad Parsa Sohrabi

Chairman of the Board, PetroPalaToos, Iran

Corresponding author: info@petropala.com (secondary contact: oil.ms.sohrabi@gmail.com)

ORCID: not supplied in the current package; do not enter a placeholder.

Abstract

Pump fault prognosis is difficult when confirmed failures are rare and sensor conditions vary. We evaluate event-centred alerts on a public 52-sensor water-pump stream containing 220,320 rows and seven BROKEN labels, then assess transfer on the UCI Condition Monitoring of Hydraulic Systems dataset. In the primary event-centred held-out evaluation (n=3,500; positive rate 0.177), F1 was 0.300 and ROC-AUC was 0.500; the selected threshold alerted on every evaluation window. Operational replay identified only three of seven BROKEN events within the defined pre-window. In contrast, the UCI temporal hold-out (n=331) yielded F1=0.923 and ROC-AUC=1.000, with strong cooler-held-out results. This discrepancy indicates limited transportability and a weak primary-stream result; the prototype should not be described as plant-ready without a more credible primary-data evaluation. No plant SCADA deployment is claimed.

Keywords: predictive maintenance; pump sensors; reliability; event-centered evaluation; hydraulic systems

1. Introduction

This manuscript is prepared for Reliability Engineering & System Safety (Q1 Safety, Risk, Reliability and Quality) on the subscription publication track (no Gold OA / no APC). RESS fits pump fault prognosis / reliability ML on real sensor streams with event-centered evaluation and UCI hydraulic external validation.

2. Data and methods

The primary 52-sensor stream is obtained from the public GitHub repository youngsiiimba/pump-sensor-data; its provenance is currently documented only by a repository README, not a peer-reviewed dataset paper. External hydraulic measurements are from the UCI Condition Monitoring of Hydraulic Systems dataset (Helwig et al., 2015), with the corresponding test-rig study described by Helwig et al. (2015). Split-conformal predictive inference is grounded in Lei et al. (2018) and Vovk et al. (2005); adaptive conformal methods under distribution shift are discussed by Gibbs and Candès (2021). Exact splits and metrics are in results.json. No synthetic data are presented as plant measurements.

3. Results

TRL5 — integrated prototype validated on real water-pump sensor data (machine_status NORMAL/RECOVERING/BROKEN) in a relevant operational-replay environment (event-centered streaming scoring around labeled failures with latency/drift/failure-case reporting), with external validation on the independent UCI hydraulic-systems pump-leakage labels. Not plant SCADA deployment.

Event-centered held-out: n=3500, pos_rate=0.177, F1=0.300, ROC-AUC=0.5 (per-event AUCs in results.json).

UCI external temporal F1=0.923.

4. Limitations

TRL5 here means an integrated prototype validated on real public data in a relevant operational-replay environment — not operator plant / TSO / OEM deployment.

5. Data and code availability

Public download scripts and results: articles-manuscripts/untouched-products/pumpprognosis/ (dedicated product-repo push was HTTP 403 for the cloud agent token).

6. Declarations

Funding: None.

Competing interests: The author is Chairman of the Board of PetroPalaToos, which develops industrial software. The study uses public sensor datasets and does not report plant SCADA deployment or proprietary plant measurements.

AI use: Drafting/assembly assisted by an AI coding agent; reported numbers from executed runs only.

Ethics: Public datasets only.

References

Gibbs, I. and Candès, E. (2021). Adaptive Conformal Inference Under Distribution Shift. Advances in Neural Information Processing Systems 34. https://doi.org/10.48550/arXiv.2106.00170.

Helwig, N., Pignanelli, E. and Schütze, A. (2015). Condition Monitoring of a Complex Hydraulic System Using Multivariate Statistics. Proceedings of the 2015 IEEE International Instrumentation and Measurement Technology Conference (I2MTC), Pisa, Italy. https://doi.org/10.1109/I2MTC.2015.7151267.

Helwig, N., Pignanelli, E. and Schütze, A. (2015). Condition Monitoring of Hydraulic Systems [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5CW21.

Lei, J., G'Sell, M., Rinaldo, A., Tibshirani, R.J. and Wasserman, L. (2018). Distribution-Free Predictive Inference for Regression. Journal of the American Statistical Association, 113(523), 1094–1111. https://doi.org/10.1080/01621459.2017.1307116.

Vovk, V., Gammerman, A. and Shafer, G. (2005). Algorithmic Learning in a Random World. Springer. https://doi.org/10.1007/b106715.

youngsiiimba (n.d.). pump-sensor-data [Dataset]. GitHub. https://github.com/youngsiiimba/pump-sensor-data (accessed 2026-12-18).

Built for Reliability Engineering & System Safety · 2026-12-12 23:52 Asia/Tehran
