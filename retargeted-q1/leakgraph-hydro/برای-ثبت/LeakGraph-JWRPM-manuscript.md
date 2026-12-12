Leak Alarms on the BattLeDIM L-Town Simulated Benchmark: A Conformal Threshold Does Not Hold Its False-Alarm Target
Mohammad Parsa Sohrabi
Petro Pala Toos, Tehran, Iran

Target journal: ASCE Journal of Water Resources Planning and Management (Scimago Q1 relevant category; hybrid subscription / no APC).
OA selection: Do NOT select ASCE Open Access (optional APC USD 2,750–3,000). Publish under subscription / specialty hybrid no-OA track.
Editor note: Honest negative result on conformal FAR carry-over year-to-year on BattLeDIM L-Town (EPANET simulation, not field). Planning/management decision-support for alarm thresholds.

Corresponding author: oil.ms.sohrabi@gmail.com
Prepared for Journal of Water Resources Planning and Management (ASCE) — WRENG-8084 Sent Back corrections. BattLeDIM L-Town is EPANET simulation (doi:10.5281/zenodo.4017659), not field data. Portal state not modified by this pack.
Abstract
Leak alarms on the BattLeDIM L-Town simulated benchmark were compared for 2019. L-Town is an EPANET hydraulic simulation, not a field network. The published configuration lists 33 labeled leaks, 19 of which start in 2019. Each hour is scored by the largest sensor-wise pressure change against the previous 14 days at the same five-minute slot. A simple rule alerts above a predeclared score of 3. A second rule alerts above the split-conformal 0.90 quantile of the 2018 hours outside the labeled emergence windows, which is 5.697. On 8760 hours in 2019, of which 0.764 fall inside an emergence window, the simple rule has precision 0.800, recall 0.793 and a false-alarm rate of 0.642. The conformal rule has precision 0.835, recall 0.402 and a false-alarm rate of 0.258. Its false-alarm rate on the 2018 hours used to set the quantile is 0.100, so the 0.10 target does not hold on the evaluation year. Precision for both rules is close to the 0.764 onset rate, and alarms are frequent enough that a hit within 24 hours of a leak start is expected without a leak effect.
Keywords: leak detection; BattLeDIM; simulated benchmark; conformal prediction; water distribution networks
The study is summarised in the graphical abstract (Figure 1).
Figure 1. Graphical abstract: data, method and main finding.
Image specification: figures/fig1.png; graphical abstract; 1340 x 459 px; 170 x 58 mm at 200 dpi; PNG (indexed colour); 11 KB; source: manuscript abstract.
1. Introduction
Leak detection in water distribution networks is often evaluated on benchmark data, and a threshold on a residual score is the simplest alarm rule (Puust et al., 2010). A split-conformal threshold promises a false-alarm rate at a chosen level when the calibration hours are exchangeable with the evaluation hours (Vovk et al., 2005; Angelopoulos and Bates, 2021). Hourly pressure data are not exchangeable across seasons, demand patterns and leak states. This study tests that promise on the BattLeDIM L-Town benchmark and compares the conformal threshold with a predeclared simple one.
L-Town is a hydraulic simulation, so every result here concerns a simulated benchmark and not a field network. The study uses a residual score and two thresholds and claims no new method.
2. Data
L-Town is the EPANET model (Rossman, 2000) that generated the BattLeDIM SCADA series (Vrachimis et al., 2020, doi:10.5281/zenodo.4017659). It is a simulated benchmark and not a field dataset. The configuration file lists 33 labeled leaks, 14 starting in 2018 and 19 in 2019. Pressures come from 33 simulated sensors every five minutes, in metres. An emergence window runs from the published start of a leak to its published peak and is at least 24 hours. 2019 has 8760 hours; 6694 of them (rate 0.764) meet an emergence window, because several incipient leaks keep their published peak months after they start. Hour-level precision has to be read against that rate.
3. Method
Score. The change at a five-minute slot is the pressure minus the median of the same slot on the previous 14 days. Each sensor is divided by the median absolute deviation of its 2018 hourly means outside emergence windows. The score of an hour is the largest absolute hourly-mean change across sensors.
Rules. Two rules were fixed before the 2019 scores were used. The simple rule alerts when the score exceeds 3. The calibrated rule alerts when the score exceeds the split-conformal 0.90 quantile of the 2018 hours outside emergence windows (2401 hours), which is 5.697. We report hour-level precision, recall and the false-alarm rate on 2019 hours outside the windows and on the 2018 calibration hours, and event-level detection within 24 hours of a leak start.
The processing steps are shown in Figure 2.
Figure 2. Processing steps of the study.
Image specification: figures/fig2.png; flowchart; 1340 x 640 px; 170 x 81 mm at 200 dpi; PNG (indexed colour); 15 KB; source: manuscript method text.
The evaluation design is shown in Figure 3.
Figure 3. Evaluation design: what is compared and what is measured.
Image specification: figures/fig3.png; design diagram; 1340 x 600 px; 170 x 76 mm at 200 dpi; PNG (indexed colour); 11 KB; source: manuscript method text.
4. Results
Hour-level results are in Table 1. The conformal rule holds its 0.10 target on the 2018 hours it was fit to (0.100), but on the 2019 hours outside the windows the false-alarm rate is 0.258, so the calibration does not carry to the evaluation year. It is the stricter rule: hour-level recall falls from 0.793 to 0.402 and precision rises only from 0.800 to 0.835. Both precisions are close to the 0.764 onset rate.
Table 1. Alarm rules on the BattLeDIM L-Town simulated benchmark, 2019 (8760 hours).
Precision and recall is shown in Figure 4.
Figure 4. Precision and recall
Image specification: figures/fig4.png; bar chart; 1340 x 480 px; 170 x 61 mm at 200 dpi; PNG (indexed colour); 8 KB; source: manuscript Table 1.
False alarms: 2019 and calibration year is shown in Figure 5.
Figure 5. False alarms: 2019 and calibration year
Image specification: figures/fig5.png; bar chart; 1340 x 480 px; 170 x 61 mm at 200 dpi; PNG (indexed colour); 10 KB; source: manuscript Table 1.
Counted as events, the simple rule alerts within the first 24 hours of all 19 leaks that start in 2019, and the conformal rule does so for 18 of 19 (0.947): 8 of 9 abrupt leaks and all 10 incipient leaks; the median delay among conformal detections is 0.792 hours. At a false-alarm rate of 0.642, or even 0.258, a 24-hour window is expected to contain an alarm whether or not a leak moved the pressure, so these event counts are not evidence of detection skill.
5. Discussion and limitations
The calibrated threshold looks more disciplined than the simple one, but its guarantee does not hold on the evaluation year, and neither rule is clearly informative at hour level, since precision is close to the onset rate. The benchmark is simulated: demand, sensor noise and leak behaviour come from a model, so the result says nothing about a field network. We did not localise any pipe, did not compare other detectors and did not test other calibration windows. A rolling or seasonal calibration might narrow the gap between 0.100 and 0.258, but that was not tested.
Figure 6 marks the limits of the evidence.
Figure 6. Scope of the evidence.
Image specification: figures/fig6.png; scope diagram; 1340 x 450 px; 170 x 57 mm at 200 dpi; PNG (indexed colour); 11 KB; source: manuscript limitations.
6. Conclusion
On the BattLeDIM L-Town simulated benchmark, a split-conformal threshold calibrated on 2018 hours had a false-alarm rate of 0.258 on 2019 hours against a 0.10 target, with hour-level recall 0.402 and precision 0.835 close to the 0.764 onset rate. A calibration made in one year should not be assumed to hold in the next.
Implementation and reproducibility
The study is the repository articles-leakgraph-, branch feat/leakgraph-realdata: src/leakgraph/battledim.py, research/fetch_battledim.py and research/run_study.py, which writes every number in this paper to research/results.json. Unit tests (15) use synthetic fixtures and are not used for any reported result.
Data and code availability
The BattLeDIM data are public (Zenodo 4017659) and are retrieved by the script. Code and result files are in the author's repository [visibility to be confirmed before submission] and are available on request.
Declarations
Author contributions: the author designed the study, wrote the code, ran the experiments, analysed the results and wrote the manuscript.
The author received no specific external funding for this work.
Competing interests: The author is the founder and chief executive of Petro Pala Toos, which develops industrial AI products and has filed patent applications in related application areas. No claim of those applications is disclosed, implemented or evaluated in this paper; all methods used here are standard published components.
References
Angelopoulos, A.N. and Bates, S. (2021) A gentle introduction to conformal prediction and distribution-free uncertainty quantification. arXiv:2107.07511.
Puust, R., Kapelan, Z., Savic, D.A. and Koppel, T. (2010) A review of methods for leakage management in pipe networks. Urban Water Journal, 7(1), 25–45.
Rossman, L.A. (2000) EPANET 2 Users Manual. U.S. Environmental Protection Agency, EPA/600/R-00/057.
Vovk, V., Gammerman, A. and Shafer, G. (2005) Algorithmic Learning in a Random World. Springer.
Vrachimis, S.G. et al. (2020) BattLeDIM: Battle of the Leakage Detection and Isolation Methods. Zenodo, doi:10.5281/zenodo.4017659.


Figure 1. fig1.

Figure 2. fig1 hour rates.

Figure 3. fig2.

Figure 4. fig2 far wilson.

Figure 5. fig3.

Figure 6. fig3 precision gap.

Figure 7. fig4.

Figure 8. fig4 event vs hour.

Figure 9. fig5.

Figure 10. fig5 synthetic top1.

Figure 11. fig6.

Figure 12. fig6 synthetic shift.

Figure 13. fig7 scope.
