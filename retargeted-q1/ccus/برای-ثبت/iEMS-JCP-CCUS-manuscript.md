# An Intelligent Energy and Carbon Management Platform for Petrochemical Plants

An Intelligent Energy and Carbon Management Platform for Petrochemical Plants

Mohammad Parsa Sohrabi
Petro Pala Toos, Tehran, Iran
Corresponding author: oil.ms.sohrabi@gmail.com

Editor note: Retargeted from Carbon Capture Science & Technology (gold OA + APC) to Journal of Cleaner Production (Scimago Q1, hybrid subscription / no APC). MUTEX with applied-energy-petro JCP pack.

Target journal: Journal of Cleaner Production (Scimago Q1 relevant category; hybrid subscription / no APC).
OA selection: At acceptance / rights form: choose subscription / publish under the subscription model (NOT Gold OA / NOT Open Access). Hybrid SUB-0 → USD 0 APC. Do not select Gold OA; Iran is not on Research4Life Group A/B so automatic R4L OA waiver does not apply.

Intelligent Energy and Carbon Management for Petrochemical Units
Mohammad Parsa Sohrabi
Petro Pala Toos, Tehran, Iran
Corresponding author: oil.ms.sohrabi@gmail.com
Abstract
Petrochemical plants face regulatory pressure to reduce emissions while limited training data hinders forecasting model development. This paper presents design of intelligent system addressing small data problem through virtual sample generation (Monte Carlo, Particle Swarm Optimization). System architecture integrates real-time data acquisition via OPC-UA, machine learning (ELM, LSTM) for 60-minute energy forecasting, comprehensive Scope 1/2/3 carbon accounting using IPCC factors. Design targets olefin and PTA units. System at TRL 3-4; results pending validation on real plant data. Work documents system architecture and design methodology rather than field-validated performance. Design target for prediction error is MAPE below 5% (requirement specification, not measured result).
Keywords
energy forecasting, carbon footprint, virtual sample generation, petrochemical, TRL 3, system design
1. Introduction
Petrochemical complexes are among the most energy-intensive industrial facilities globally. Olefin crackers producing ethylene consume 30-35 gigajoules per ton of product. Purified terephthalic acid (PTA) units for polyester feedstock require substantial thermal and electrical energy. With carbon pricing under emissions trading schemes intensifying and ESG reporting requirements becoming mandatory, facility operators need systems providing real-time energy forecasting and comprehensive carbon accounting.
The small data problem is particularly acute in petrochemical operations. Process upsets occur infrequently. Grade transitions happen only when product specifications change. Equipment campaigns run for months at steady conditions. Labeling operational states requires expensive process engineer time. This limited data availability prevents effective application of traditional supervised learning methods which require thousands of training samples.
This paper documents design of an Intelligent Energy, Carbon and Sustainability Management System addressing small data through Virtual Sample Generation. Monte Carlo simulation and Particle Swarm Optimization methods expand limited datasets while preserving physical relationships. System targets olefin and PTA units as primary energy consumers.
2. System Requirements
Requirements derived from stakeholder interviews with process engineers, operations managers, and sustainability coordinators. System must receive real-time data from energy sensors at minimum 1 Hz sampling rate. Data stored in time-series database InfluxDB or TimescaleDB. Energy dashboard displays instantaneous consumption, energy intensity, and carbon footprint per product. Automated sustainability reports generated daily, monthly, and annually.
Data collection module connects via OPC-UA protocol to DCS sensors: flow meters, temperature transmitters, pressure transmitters, power meters, steam flow meters. Process input data enables energy intensity calculation as energy per ton of product. Virtual data generation uses Monte Carlo and Particle Swarm Optimization addressing small data problem. Forecast energy consumption for next 60 minutes using Extreme Learning Machine or LSTM. What-if scenarios examine effect of operational parameter changes on energy and emissions.
3. Virtual Sample Generation Methods
Monte Carlo generates synthetic samples by adding calibrated noise to historical data. For original sample x, method creates synthetic x' = x + N(0, Σ) where Σ is empirical covariance scaled by perturbation factor. Generated samples validated against physical constraints: positive energy intensity, reactor temperature within safe envelope (380-420 Celsius for crackers), non-negative mass flows, satisfied mass balance.
Particle Swarm Optimization explores parameter space guided by objective function rewarding samples close to historical data while penalizing constraint violations. Particles represent candidate samples. Velocity updates follow v(t+1) = w*v(t) + c1*r1*(pbest - x(t)) + c2*r2*(gbest - x(t)). Objective includes similarity term (Mahalanobis distance), constraint penalty, and diversity term preventing redundancy. PSO runs 100 iterations or until convergence.
4. Energy Forecasting Models
Extreme Learning Machine uses 100 hidden neurons with randomly initialized weights. Inputs include electricity power (MW), fuel gas flow (thousand m3/h), steam flow (t/h), feed flow (t/h), reactor temperature (C), plus 5-minute and 10-minute lags. Output predicts 60-minute ahead energy consumption. Hidden weights fixed after random initialization. Output weights computed analytically via Moore-Penrose inverse. Training completes in seconds enabling rapid updates.
Long Short-Term Memory network uses two layers with 50 units each. Input sequences consist of 12 timesteps at 5-minute intervals providing 1-hour history. LSTM cells maintain internal state through forget gate, input gate, and output gate. Training uses Adam optimizer, learning rate 0.001, batch size 64, early stopping with patience 20 epochs. Prediction intervals from bootstrap ensemble of 20 models with 5th/95th percentiles defining 90% confidence.
5. Carbon Footprint Calculation
Scope 1 emissions from direct fuel combustion: E1 = Σ(Fi × EFi) where Fi is fuel consumption and EFi is emission factor. IPCC provides defaults: natural gas 56.1 kg CO2/GJ, fuel oil 77.4 kg CO2/GJ. System allows site-specific factors from stack testing. Scope 2 from purchased electricity: E2 = P × EFgrid where P is consumption (kWh) and EFgrid is grid factor. Default 0.5 kg CO2/kWh for mixed grid; operators update from local utility data.
Scope 3 covers supply chain upstream (feedstock extraction, processing, transport) and downstream (product use, disposal). Full Scope 3 requires supplier engagement and customer data often unavailable real-time. System implements simplified estimate as 15% of Scope 1+2 based on petrochemical LCA averages. Rigorous reporting requires detailed model with supplier-specific factors, transportation distances, and product use-phase consumption.
6. Optimization Module
Optimization identifies energy-saving opportunities by comparing current operating point against high-efficiency reference conditions. Energy intensity contours plotted in two-dimensional space colored by specific consumption. Low-efficiency regions marked red, high-efficiency green. Operator recommendations generated: increase reactor temperature 5C to reduce intensity 2%, decrease steam-to-feed ratio from 0.6 to 0.55 saving 3% steam. Recommendations validated through what-if simulation.
What-if scenarios test hypothetical changes before implementation. Operator selects variable (temperature, feed rate, steam flow), specifies change (+5C, -10%), system predicts resulting energy and emissions using trained models. Sensitivity analysis sweeps variable across range plotting response. Confidence intervals show uncertainty. Constraints checked: temperature below metallurgical limit, feed rate within compressor capacity, steam flow satisfies carbon deposition prevention minimum.
7. Validation Protocol Design
System at TRL 3-4. Protocol designed for TRL 7-8 advancement. Phase 1 (6 months): Historical data from operating olefin/PTA unit including normal ops, transitions, startup, shutdown, upsets. Span seasons for ambient effects. Phase 2 (3 months): Model development and backtesting. VSG applied, ELM/LSTM trained. Accuracy on hold-out test set using MAPE, RMSE, R-squared. Design target MAPE below 5%.
Phase 3 (6 months): Shadow mode. System runs parallel receiving live data, generating predictions without affecting operations. Predictions logged and compared against actual consumption. Forecast accuracy monitored daily. Model drift tracked via residual distribution. Phase 4 (12 months): Advisory mode. Recommendations presented to operators. Economic impact measured comparing periods with/without implementation. A/B testing or interrupted time series quantifies savings and ROI.
8. Results: Design Targets Pending Validation
CRITICAL: Design targets from requirements, not measured results. System at TRL 3-4 with simulated data only.
Prediction accuracy target: MAPE below 5% for 60-min forecast. Derived from operator surveys where 5% acceptable for decisions/alarms. Theoretical analysis suggests VSG methods could approach this target on synthetic data (10k samples, 1Hz, sinusoidal + Gaussian noise), but no implementation or testing has been performed. Simulated data would lack real plant complexity regardless. Actual performance unknown until Phase 2 validation on operating plant data.
Energy savings target: opportunities worth 8-12% SEC reduction. Aspirational from published case studies. Actual savings depend on plant conditions, equipment age, existing optimization level, operational constraints. Requires controlled experiments measuring baseline, implementing recommendations, measuring results while holding product quality constant. Economic value depends on energy prices and carbon credits.
9. Conclusion
This paper documents Intelligent Energy, Carbon and Sustainability Management System design for petrochemical units. Addresses small data problem through Virtual Sample Generation (Monte Carlo, PSO). Architecture integrates OPC-UA data acquisition, time-series storage, ML prediction (ELM/LSTM), carbon accounting (Scope 1/2/3), and optimization recommendations. Design targets: prediction MAPE <5%, energy savings 8-12%. System at TRL 3-4. Validation on operating plant required before deployment. Contribution is documented design methodology for small-data industrial AI.
References
[1] IEA, Energy Technology Perspectives 2020. https://www.iea.org
[2] IPCC, 2006 Guidelines for GHG Inventories Vol. 2. https://www.ipcc-nggip.iges.or.jp
[3] GHG Protocol Corporate Standard. https://ghgprotocol.org
[4] Huang et al., ELM theory, Neurocomputing 70:489-501, 2006.
[5] Hochreiter & Schmidhuber, LSTM, Neural Computation 9(8):1735-1780, 1997.
