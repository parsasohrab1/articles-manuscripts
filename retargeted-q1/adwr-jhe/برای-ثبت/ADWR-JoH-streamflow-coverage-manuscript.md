# Where Do Conformal Streamflow Forecast Intervals Fail? Gauge-Level and Flow-State Coverage on 120 USGS Gauges

Where Do Conformal Streamflow Forecast Intervals Fail? Gauge-Level and Flow-State Coverage on 120 USGS Gauges

Mohammad Parsa Sohrabi
Petro Pala Toos, Tehran, Iran
Corresponding author: oil.ms.sohrabi@gmail.com

Editor note: ADWR-D-26-02170 declined this applied empirical study as outside a fundamental remit. ASCE JHE is Scimago Q2 and is superseded here by Journal of Hydrology (Scimago Q1, hybrid subscription / no APC). Sibling HydroGate (hydrograph-state gating) is a different study already at Journal of Hydrology (HYDROL90703) — do not dual-submit.

Target journal: Journal of Hydrology (Scimago Q1 relevant category; hybrid subscription / no APC).
OA selection: At acceptance / rights form: choose subscription / publish under the subscription model (NOT Gold OA / NOT Open Access). Hybrid SUB-0 → USD 0 APC. Do not select Gold OA; Iran is not on Research4Life Group A/B so automatic R4L OA waiver does not apply.

Where Do Conformal Streamflow Forecast Intervals Fail? Gauge-Level and Flow-State
Coverage on 120 USGS Gauges
Manuscript Number: ADWR-D-26-02170
Hydrological uncertainty;  Flow-regime calibration
Petro Pala Toos
IRAN, ISLAMIC REPUBLIC OF
Abstract: Uncertainty bounds on streamflow forecasts are often reported as one coverage figure.
We tested whether a split-conformal 90% interval for the 7-day-ahead discharge keeps
its coverage at individual gauges and in different flow states. We used the public USGS
daily discharge of 120 gauges in 12 states (the longest-record active gauges per state,
2000 to 2026) and, for each gauge, a chronological 60/20/20 split, three forecasters
(persistence, ridge regression, gradient boosting) and three interval variants (static, per
flow state, rolling). Mean coverage over gauges was 0.894, but it ranged from 0.73 to
0.95, and 7% of the gauges were below 0.85. By flow state at the forecast origin,
coverage fell from 0.91 (low flow) to 0.84 (high flow); a per-state quantile raised the
high state to 0.87 at the cost of the low state, and a rolling window did not help. On
days whose outcome exceeded the training 90th percentile, coverage was 0.53, a
figure lowered by conditioning on the outcome. A learned model did not clearly beat
persistence at this horizon (mean error 0.172, 0.166 and 0.176 in log10 units). The
study is empirical and uses discharge only; it supports reporting coverage by flow state
next to marginal coverage.
Where Do Conformal Streamflow Forecast Intervals Fail?
Gauge-Level and Flow-State Coverage on 120 USGS Gauges
Mohammad Parsa Sohrabi · Petro Pala Toos · oil.ms.sohrabi@gmail.com
Abstract
Uncertainty bounds on streamflow forecasts are often reported as one coverage figure. We tested
whether a split-conformal 90% interval for the 7-day-ahead discharge keeps its coverage at individual
gauges and in different flow states. We used the public USGS daily discharge of 120 gauges in 12 states
(the longest-record active gauges per state, 2000 to 2026) and, for each gauge, a chronological 60/20/20
split, three forecasters (persistence, ridge regression, gradient boosting) and three interval variants
(static, per flow state, rolling). Mean coverage over gauges was 0.894, but it ranged from 0.73 to 0.95,
and 7% of the gauges were below 0.85. By flow state at the forecast origin, coverage fell from 0.91 (low
flow) to 0.84 (high flow); a per-state quantile raised the high state to 0.87 at the cost of the low state,
and a rolling window did not help. On days whose outcome exceeded the training 90th percentile,
coverage was 0.53, a figure lowered by conditioning on the outcome. A learned model did not clearly
beat persistence at this horizon (mean error 0.172, 0.166 and 0.176 in log10 units). The study is empirical
and uses discharge only; it supports reporting coverage by flow state next to marginal coverage.
Keywords: streamflow forecasting; conformal prediction; coverage; flood; USGS
1. Introduction
Flood warning and reservoir operation need not only a forecast but also a statement of how far it can be
trusted. Conformal prediction wraps any forecaster in an interval that has a finite-sample marginal
coverage guarantee if calibration and test points are exchangeable (Vovk et al., 2005; Lei et al., 2018).
Streamflow series are strongly autocorrelated, seasonal and non-stationary, and the guarantee is
marginal: it holds on average over all days, not for the days that matter most. Adaptive variants address
drift in time (Gibbs and Candès, 2021). We ask a narrow question on public data: how uneven is the
coverage of a plain split-conformal interval across gauges and across flow states, and do two simple
remedies, a quantile per flow state and a rolling calibration window, even it out?
2. Data
We used daily mean discharge (parameter 00060) from the USGS National Water Information System
(public, no key). From the active gauges of 12 states (AZ, CA, CO, GA, ME, MN, MT, NC, OH, OR,
TX, WA) with a record beginning by 2000 and at least 9,000 daily values, we took the ten with the
longest record per state, giving 120 gauges (the list is in the repository). Records run from 2000 to
November 2026. Values flagged as non-numeric (for example ice) were treated as gaps; discharge was
transformed to y = log10(Q + 1) with Q in cubic feet per second. A gauge needed at least 15 years and
at most 2% gaps; all 120 passed. These gauges are the longest-record ones, so many are large or
regulated rivers; they are not a sample of reference basins.
3. Methods
Task. At day t forecast y at day t+7 from y on days t, t−1 and t−2, the 7-day and 30-day means, the 3-
day change and the season (sine and cosine of the day of year). Forecasters. Persistence (y at day t),
ridge regression, and histogram gradient boosting, each fitted separately for every gauge. The best of
the three on the calibration part was used for the intervals.
Split. Each record was split chronologically: the first 60% for fitting, the next 20% for calibration and
model choice, the last 20% for testing (median test length 1958 days, about 2021 to 2026).
Intervals. Absolute residuals of y on the calibration part gave the usual split-conformal quantile for a
90% target. Three variants: static (one quantile); flow-state (a quantile per tercile of the training flow,
determined by the flow at the forecast origin, with the pooled quantile as fallback for a state with fewer
than 30 calibration points); rolling (the latest 365 residuals, where the residual of a day enters the pool
only 7 days later because the outcome is not yet known).
Metrics. Coverage per gauge; mean over gauges by flow state at the forecast origin; coverage on test
days whose outcome exceeded the 90th or the 99th percentile of the training target. The last two are
conditional on the outcome, which lowers coverage even for a calibrated interval (selection), so we
report them as a stress view and treat the flow-state figures, which use only information available at the
forecast time, as the actionable result. The interval half-width is reported as a multiplicative factor on Q
+ 1.
4. Results
Forecast error. The three forecasters were close: mean absolute error 0.172 (persistence), 0.166 (ridge)
and 0.176 (boosting) in log10 units; ridge was chosen at 69 gauges, persistence at 27 and boosting at 24
(Figure 3). At seven days the learned models added little over persistence.
Figure 2. Observed 7-day-ahead discharge, forecast and interval for the gauge with most high-flow test days;
high-flow days (outcome above the training 90th percentile) are marked.
Figure 3. Distribution over gauges of the test error of the three forecasters; gradient boosting is not better than
persistence on average.
Coverage by gauge. The mean coverage of the static interval over gauges was 0.894, close to the target.
Single gauges ranged from 0.73 to 0.95 and 7% of the gauges were below 0.85 (Table 1, Figures 1 and
4). Coverage was not strongly related to the variability of the flow (Figure 6).
Figure 1. Marginal coverage of the static 90% interval at each of the 120 gauges (colour; position by gauge
coordinates, no basemap).
Figure 4. Histogram of gauge-level coverage of the static interval; the dashed line is the 0.90 target.
Figure 6. Coverage of each gauge against the coefficient of variation of its daily discharge.
Coverage by flow state. With the static interval, mean coverage fell from 0.91 in the low-flow tercile to
0.89 and 0.84 in the high-flow tercile (Table 1, Figure 5). The per-state quantile raised the high-flow
tercile to 0.87 and lowered the low-flow tercile to 0.89, with narrower intervals on average (factor 2.56
against 2.76). The rolling window kept the marginal coverage and removed the worst gauges (none
below 0.85), but did not raise the high-flow state (0.85).
Interval Mean
coverage
Worst gauge Gauges <
0.85
Low flow Middle flow High flow Width factor
Static 0.894 0.73 7% 0.91 0.89 0.84 2.76
Flow-state
quantile
0.890 0.74 6% 0.89 0.89 0.87 2.56
Rolling
window
0.894 0.85 0% 0.91 0.89 0.85 2.86
Table 1. Coverage of the 90% interval for 7-day-ahead discharge over 120 gauges, and by flow state at
the forecast origin.
Figure 5. Mean coverage over gauges by flow state at the forecast origin (terciles of the training flow) for three
interval methods.
Coverage on high-outcome days. On test days whose outcome exceeded the training 90th percentile the
static interval covered 0.53 on average, and on days above the 99th percentile 0.22 (Table 2, Figure 7).
These numbers are conditional on the outcome and are lower than the coverage a forecaster could
observe at forecast time; even so, they show that the intervals are far too narrow for the largest events.
The flow-state quantile and the rolling window changed them little.
Interval Coverage, outcome
> P90
Coverage, outcome
> P99
Gauges (P90) Gauges (P99)
Static 0.53 0.22 119 90
Flow-state quantile 0.57 0.23 119 90
Rolling window 0.55 0.24 119 90
Table 2. Coverage on days whose outcome exceeded the training 90th or 99th percentile (gauges with
at least 20 and 10 such days).
Figure 7. Mean coverage over gauges on days whose outcome exceeded the training 90th and 99th percentile;
conditioning on the outcome lowers coverage even for a well calibrated interval.
5. Discussion and limitations
A single coverage figure of 0.89 hides two things: a spread over gauges from 0.73 to 0.95, and lower
coverage when the river is already high. The flow-state quantile is a cheap remedy for the second and is
better than a rolling window, but it does not close the gap; the intervals remain too narrow for the largest
events, where the cost of a wrong interval is highest. A user of conformal intervals for flood forecasting
should therefore request coverage by flow state, not only the marginal figure.
Limits. The forecasters use discharge only: no precipitation, snow or reservoir release data, so the
forecast of a storm response is weak by construction and the result says nothing about process-based or
rainfall-driven models. One horizon (7 days) was studied. Gauges are the longest-record ones per state,
many of them regulated. The test period is the last fifth of each record, so different gauges are tested in
different years. Interval methods were fitted on the same calibration data used for model choice. Results
come from one random seed for boosting. The study is empirical and offers no new hydrological process
insight.
Next steps. Add precipitation and snow-water forcing, extend to several horizons, use reference-basin
gauge sets, and test conformal methods built for dependent data and for shifts in flow regime.
6. Conclusion
On 120 USGS gauges, a split-conformal 90% interval for the 7-day discharge forecast reached 0.89
marginal coverage, but individual gauges ranged from 0.73 to 0.95, coverage fell to 0.84 when the flow
at the forecast time was high, and a per-state quantile only partly corrected this. Coverage by flow state
should be reported alongside the marginal figure.
Implementation and reproducibility
The study is the repository articles-Advances-in-Water-Resources-claude (Python package flowcover;
the data are fetched with scripts/fetch_nwis.py from the public NWIS service; 9 unit tests with 99.6%
line coverage on synthetic data; all numbers come from results/results.json, run on 2026-11-29).
Data and code availability
The discharge data are public (USGS National Water Information System, waterservices.usgs.gov). The
gauge list and code are in the author's private repository and are available on request.
Declarations
Author contributions: the author designed the study, wrote the code, ran the analysis and wrote the
manuscript.
Funding: the author received no specific external funding for this work.
Competing interests: The author is the founder and chief executive of Petro Pala Toos, which develops
industrial software products and has filed patent applications in related application areas. No claim of
those applications is disclosed or evaluated in this paper. The author declares no other competing
interests.
References
• Gibbs, I. and Candès, E. (2021) Adaptive conformal inference under distribution shift. Advances in
Neural Information Processing Systems, 34.
• Lei, J., G'Sell, M., Rinaldo, A., Tibshirani, R.J. and Wasserman, L. (2018) Distribution-free predictive
inference for regression. Journal of the American Statistical Association, 113(523), 1094–1111.
• Pedregosa, F. et al. (2011) Scikit-learn: machine learning in Python. Journal of Machine Learning
Research, 12, 2825–2830.
• Vovk, V., Gammerman, A. and Shafer, G. (2005) Algorithmic Learning in a Random World.
Springer.
• U.S. Geological Survey (2026) National Water Information System: daily values, discharge (00060).
https://waterservices.usgs.gov.
Declaration of interests
☒ The authors declare that they have no known competing financial interests or personal relationships
that could have appeared to influence the work reported in this paper.
☐ The authors declare the following financial interests/personal relationships which may be considered
as potential competing interests:
Declaration of competing interests
Research Data
Click here to download Research data
https://github.com/parsasohrab1/articles-advances-in-water-resources-
Declarations
Funding: None. Competing interests: None beyond affiliation. Author: Mohammad Parsa Sohrabi (oil.ms.sohrabi@gmail.com). Data: public USGS NWIS daily discharge. Code: articles-hydrogate-streamflow / related streamflow tooling (see product map).
