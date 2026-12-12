Special Issue: Foundation Models and Multi-Source Remote Sensing for Water Resources Monitoring, Assessment, and Management
Multi-Source InSAR and In Situ Fusion for Site-Held-Out Groundwater Head Forecasting: A Reproducible California Baseline for Water Resources Monitoring
Mohammad Parsa Sohrabi
Petro Pala Toos, Tehran, Iran

Target journal: Environmental Modelling & Software (Scimago Q1 relevant category; hybrid subscription / no APC).
OA selection: At acceptance / rights form: choose subscription / publish under the subscription model (NOT Gold OA / NOT Open Access). Hybrid SUB-0 → USD 0 APC. Do not select Gold OA; Iran is not on Research4Life Group A/B so automatic R4L OA waiver does not apply.
Editor note: Reframe from IEEE remote-sensing special issue to environmental modelling software: site hold-out protocol, conformal intervals, InSAR fusion ablation, negative result on head-decline alerts as subsidence warnings. Decline ASOC transfer. Do not dual with active EAAI Six-Month Groundwater MS (different title/framing).

Corresponding author: oil.ms.sohrabi@gmail.com
Abstract
Groundwater managers need forecasts at wells that a model has not seen and need calibrated uncertainty when Earth-observation and in situ records are fused. This paper presents AquiferGuard, a reproducible multi-source baseline that combines California Department of Water Resources continuous monthly groundwater elevations (quality codes 1, 2 and 10; 462 wells at 183 sites) with TRE Altamira cumulative vertical displacement from InSAR sampled at the same sites. Whole sites are held out (91/45/47 train/calibration/test). On 7960 held-out origins, ridge regression on past heads reaches a mean absolute error of 1.518 m versus 2.881 m for persistence and 1.563 m for ordinary regression. A split-conformal ninety-percent interval has half-width 2.666 m and coverage 0.858. On 5244 co-located InSAR and well origins, adding recent displacement to the ridge predictors lowers the mean absolute error from 1.744 m to 1.712 m. For declines larger than one meter, the point-forecast alert has precision 0.644 and recall 0.874. Head-decline alerts are not usable subsidence warnings on this network. No geospatial foundation model is trained; the study provides a transparent multi-source remote-sensing and in situ baseline for water resources monitoring for environmental modelling software evaluation.
Index Terms—groundwater, InSAR, multi-source data fusion, conformal prediction, water resources, remote sensing, site hold-out, California DWR, AquiferGuard.
I. Introduction
Data-driven groundwater-level forecasting is mature [1], yet two operational questions are still under-reported together: (i) how large is the forecast error at wells that contributed nothing to model fitting, and (ii) whether a stated uncertainty level still holds after a spatial hold-out. Split-conformal prediction supplies finite-sample coverage under exchangeability [2], [3], but new sites can break that assumption [4]. At the same time, InSAR displacement is widely used as a land-subsidence indicator [5], [6], while its value as a predictor of near-term head change, when fused with in situ hydrographs, is less often quantified under a strict site hold-out.
This paper releases AquiferGuard as a transparent baseline for that setting. The workflow forecasts six-month head change with ridge and ordinary regression, attaches a split-conformal interval, scores decline alerts, evaluates InSAR displacement as a subsidence label, and—critically for the multi-source modelling theme—ablates a multi-source ridge that adds TRE Altamira InSAR features to head predictors on co-located origins. No geospatial foundation model is trained. The intent is a reproducible yardstick against which heavier remote-sensing and foundation-model pipelines can be compared without leakage across co-located screens.
Contributions are: (1) a public California multi-source dataset assembly of continuous DWR heads and TRE Altamira displacement at well sites; (2) a site-held-out evaluation protocol with decline and subsidence thresholds fixed before test scoring; (3) a quantified InSAR–head fusion ablation; and (4) an explicit negative result for using head-decline alerts as subsidence warnings on this network.
II. Related Work
Neural groundwater models, including LSTM and related architectures, often improve in-sample hydrograph fit [1]. Ridge regression remains a strong, auditable baseline when predictors are few and collinear [7]. Conformal methods convert calibration residuals into intervals without strong distributional assumptions [2], [3]. Regional subsidence studies link groundwater extraction to InSAR-observed vertical motion in California’s Central Valley [5], [6]. The present study does not claim a new deep architecture; it measures what a simple multi-source linear fusion achieves under the hold-out that water agencies face when deploying a model to an unseen well pad.
III. Data
In situ heads come from the California Department of Water Resources continuous groundwater-level measurements. Only quality codes 1, 2 and 10 are retained. Elevations published in feet are converted to meters with the factor 0.3048. A well enters the study only if it provides at least 24 complete six-month forecast origins. Missing months are skipped and are never interpolated. Screens whose published coordinates lie within 200 m are grouped into one site so that co-located instruments cannot split across train and test.
The remote-sensing source is TRE Altamira cumulative vertical displacement since 13 June 2015, published by DWR through public SAR image services and sampled at trusted well coordinates; feet are converted to meters. The snapshot used here was retrieved on 2026-11-06. After filtering, the study contains 462 wells at 183 sites. County counts are listed in Table I. The network is concentrated in the Sacramento Valley and only sparsely samples the southern San Joaquin subsidence belt (Fig. 1).
TABLE I. NUMBER OF WELLS BY COUNTY


Fig. 1. Monitoring sites colored by train, calibration and test split. Whole sites are held out; co-located screens share a site identifier.
IV. Methods
A. Forecast target and head-only baselines
Let h(t) denote monthly head at a well. The forecast target is the six-month change Δh(t) = h(t+6) − h(t). The head-only ridge model uses the six most recent heads relative to h(t), the current head h(t), and seasonal sine and cosine terms of month t. Predictors are standardised; the intercept is unpenalised; the ridge penalty is 1.0. An ordinary-least-squares baseline uses the five-month head change, h(t) and the same seasonal terms. Persistence predicts Δh(t) = 0.
B. Multi-source InSAR and head fusion
When TRE Altamira displacement d(t) is finite on the same six-month look-back used for heads, fusion features concatenate the head-only vector with the recent displacement change d(t) − d(t−5) and the current cumulative displacement d(t). Fusion and head-only ridges are fit on the same site split and scored only on origins where both feature sets are finite, so the ablation isolates the SAR contribution.
C. Spatial split and conformal intervals
Site identifiers are ordered by a SHA-256 hash with seed 0 and assigned approximately 50% / 25% / 25% to training, calibration and testing (91, 45 and 47 sites; 232, 114 and 116 wells). The hold-out is spatial, not temporal: all available months may appear on each side. For a target coverage of 0.90, the conformal half-width q is the ⌈(n_cal+1)·0.90⌉-th smallest absolute residual on the calibration sites. The interval is the point forecast ± q.
D. Alerts and subsidence labels
A decline event is a fall of more than 1 m in six months. Three alert rules are scored: the conformal lower bound below the critical head, the point forecast below it, and a twelve-month linear trend extrapolated over the horizon. A subsidence event is at least 3 cm of further downward displacement in six months. In the subsidence block, displacement is an evaluation label; in the fusion block it is a predictor. Thresholds were fixed before inspecting test scores.

Fig. 2. Evaluation protocol from raw DWR and InSAR records through the site split to head, fusion and subsidence scores.
V. Results
A. Head-only accuracy and coverage
TABLE II. SIX-MONTH HEAD-CHANGE ERROR ON HELD-OUT ORIGINS

On 7960 held-out forecast origins, ridge regression reduces mean absolute error from 2.881 m (persistence) to 1.518 m. Ordinary regression reaches 1.563 m; the ridge advantage over that four-term model is only 0.044 m. The split-conformal half-width is 2.666 m and pooled coverage is 0.858 against the nominal 0.90 target (Fig. 3).

Fig. 3. (a) Mean absolute error of head-change forecasts; (b) cumulative distribution of absolute error with the conformal half-width marked.

Fig. 4. Observed head, six-month forecast and conformal interval at representative test sites ranked by site-level error (10th, 50th and 90th percentiles).
B. Multi-source fusion
TABLE III. INSAR AND HEAD FUSION ON CO-LOCATED ORIGINS

Restricting to the 5244 origins where both InSAR and head features are finite (47 test sites), fusion lowers ridge MAE from 1.744 m to 1.712 m, a gain of 0.031 m relative to head-only predictors on the identical rows (Fig. 5). Fusion conformal coverage is 0.863. The SAR contribution is therefore positive but modest under linear fusion.

Fig. 5. Multi-source ablation on co-located InSAR and well origins: persistence, head-only ridge and InSAR + head fusion ridge.
C. Decline alerts
TABLE IV. ALERTS FOR DECLINES ABOVE 1 m (EVENT RATE 0.284)

Because the conformal half-width (2.666 m) exceeds the 1 m event size, the lower-bound rule is highly sensitive (recall 0.986) but imprecise (precision 0.370). The point forecast is the more balanced operational rule (precision 0.644, recall 0.874). Site-wise coverage is uneven (Fig. 6).

Fig. 6. (a) Conformal coverage by held-out test site; (b) precision and recall of the three decline-alert rules.
D. Subsidence warning (negative result)
On 41 test sites and 2203 origins, the rate of further downward displacement of at least 3 cm in six months is only 0.005 (12 events). Displacement-change MAE is 0.005 m for a simple regression and 0.014 m for persistence. Alerting when the head forecast drops by more than 1 m yields precision 0.012 and recall 0.917. These scores do not support an operational subsidence warning from head forecasts on this network (Fig. 7).

Fig. 7. Confusion matrices for the three subsidence-warning rules (logarithmic colour scale).
VI. Discussion
Within the special-issue scope, the study addresses multi-source SAR and in situ fusion and groundwater-related indicators, not foundation-model pretraining. The linear InSAR–head fusion yields a small but measurable MAE gain at unseen sites. Coverage of the nominal 90% conformal interval falls short in the pooled point estimate and varies strongly across sites, which is expected when exchangeability fails under spatial deployment [4]. Richer remote-sensing predictors (precipitation proxies, soil moisture, GRACE) and foundation-model embeddings can be compared against the released head-only and fusion numbers without changing the hold-out.
Limitations: the hold-out is by site rather than by time or spatial block; neighbouring sites may share climatic and management signals; the geography is one state and mostly one valley; rainfall and pumping are not predictors; subsidence events are rare; and no operational trial was conducted. Thresholds and the hash seed are fixed and documented for exact regeneration.
VII. Conclusion
At unseen California monitoring sites, ridge regression reduces six-month head-change MAE from 2.881 m (persistence) to 1.518 m. Multi-source fusion with TRE Altamira InSAR further lowers MAE to 1.712 m on 5244 co-located origins. A nominal 90% split-conformal interval covers 0.858 of test observations. Head-decline alerts are not usable InSAR subsidence warnings on this network. AquiferGuard therefore supplies a complete, reproducible multi-source remote-sensing and in situ baseline for water-resources monitoring as a reproducible environmental modelling baseline.
Appendix A: Software and Data Availability
Software: AquiferGuard (Python). Public repository: https://github.com/parsasohrab1/articles-AquiferGuard (branch featuring the real-data study). Command python research/run_study.py regenerates research/results.json, including the fusion block used in Tables II–III.
Data: California DWR Continuous Groundwater Level Measurements, https://data.cnra.ca.gov/dataset/618c73fe-b28c-4399-a824-43d0278fe974/resource/16f256f8-35a4-4cab-ae02-399a2914c282/download/gwl-monthly.csv; TRE Altamira displacement services, https://gis.water.ca.gov/arcgisimg/rest/services/SAR. Processed monthly tables accompany the repository (retrieved 2026-11-06).
Appendix B: Author Contributions and Declarations
CRediT: Mohammad Parsa Sohrabi — conceptualization, software, formal analysis, writing (original draft), writing (review and editing). Affiliation: Petro Pala Toos, Tehran, Iran. Correspondence: oil.ms.sohrabi@gmail.com.
Funding: none. Competing interests: the author is affiliated with the organisation developing the AquiferGuard software. Generative AI: an assistant helped draft prose and assemble figures from repository outputs; every numerical claim was checked against research/results.json before packing this submission.
Acknowledgment
Groundwater and InSAR products are published by the California Department of Water Resources. Guest editors of the special issue are acknowledged for the call that motivated this multi-source baseline.
References
[1] A. Wunsch, T. Liesch, and S. Broda, “Groundwater level forecasting with artificial neural networks: a comparison of long short-term memory (LSTM), convolutional neural networks (CNNs), and non-linear autoregressive networks with exogenous input (NARX),” Hydrol. Earth Syst. Sci., vol. 25, pp. 1671–1687, 2021.
[2] V. Vovk, A. Gammerman, and G. Shafer, Algorithmic Learning in a Random World. New York, NY, USA: Springer, 2005.
[3] J. Lei, M. G’Sell, A. Rinaldo, R. J. Tibshirani, and L. Wasserman, “Distribution-free predictive inference for regression,” J. Amer. Statist. Assoc., vol. 113, no. 523, pp. 1094–1111, 2018.
[4] R. F. Barber, E. J. Candès, A. Ramdas, and R. J. Tibshirani, “Conformal prediction beyond exchangeability,” Ann. Statist., vol. 51, no. 2, pp. 816–845, 2023.
[5] D. L. Galloway and T. J. Burbey, “Review: Regional land subsidence accompanying groundwater extraction,” Hydrogeol. J., vol. 19, pp. 1459–1486, 2011.
[6] C. C. Faunt, M. Sneed, J. Traum, and J. T. Brandt, “Water availability and land subsidence in the Central Valley, California, USA,” Hydrogeol. J., vol. 24, pp. 675–684, 2016.
[7] A. E. Hoerl and R. W. Kennard, “Ridge regression: Biased estimation for nonorthogonal problems,” Technometrics, vol. 12, no. 1, pp. 55–67, 1970.
[8] California Department of Water Resources, “TRE ALTAMIRA InSAR displacement image services,” Available: https://gis.water.ca.gov/arcgisimg/rest/services/SAR (accessed Nov. 6, 2026).
Author Biography
Mohammad Parsa Sohrabi (oil.ms.sohrabi@gmail.com) is with Petro Pala Toos, Tehran, Iran. His research interests include applied machine learning for energy and water systems, uncertainty quantification, and reproducible multi-source remote-sensing baselines for water-resources monitoring.
