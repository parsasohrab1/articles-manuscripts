# Adaptive Multi-Criteria Data Routing for Heterogeneous Oil & Gas Field Telecom: A Design Study

Adaptive Multi-Criteria Data Routing for Heterogeneous Oil & Gas Field Telecom: A Design Study

Mohammad Parsa Sohrabi
Petro Pala Toos, Tehran, Iran
Corresponding author: oil.ms.sohrabi@gmail.com

Editor note: Retargeted from JPEPT (Scimago Q2) to Geoenergy Science and Engineering (Scimago Q1, hybrid subscription / no APC). Framed as petroleum digitalisation / field systems design.

Target journal: Geoenergy Science and Engineering (Scimago Q1 relevant category; hybrid subscription / no APC).
OA selection: At acceptance / rights form: choose subscription / publish under the subscription model (NOT Gold OA / NOT Open Access). Hybrid SUB-0 → USD 0 APC. Do not select Gold OA; Iran is not on Research4Life Group A/B so automatic R4L OA waiver does not apply.

Abstract
Oil and gas field telecom often spans heterogeneous links (industrial Ethernet, cellular/5G, satellite) with unequal latency, cost and reliability. This design paper specifies an adaptive multi-criteria routing architecture: continuous link monitoring, criticality classification of streams, Fuzzy-AHP utility scoring, and dual-mode failover (event-driven for critical streams, timeout-based for non-critical). No field-measured uptime or cost-reduction results are claimed in this pack. Figures previously stated in a conference abstract (e.g. 40% cost cut, 99.97% uptime) are treated as design targets / unverified abstract text because the companion repository articles-adaptive-data-routing-og-telecom currently contains only a README. TRL3.
Keywords: oil and gas telecom; multi-criteria routing; Fuzzy AHP; failover; TRL3; design study
1. Introduction
Upstream sites need uninterrupted delivery of PLC/safety traffic while non-critical telemetry can tolerate cheaper, higher-latency paths. Equal treatment of all streams wastes cost or risks control traffic. We document a criticality-aware routing design for heterogeneous field networks.
2. Related practice
Industrial QoS and SDN-style path selection exist, but petroleum field constraints combine scarce bandwidth, satellite outage modes and safety-critical classes. This paper focuses on the decision layer, not a new radio PHY.
3. System design
(1) Network monitoring: bandwidth, latency, loss, cost, QoS per link. (2) Data classification: critical vs non-critical streams. (3) Fuzzy AHP multi-criteria utility for path scores. (4) Adaptive routing with event-driven failover for critical streams and timeout-based switching for non-critical streams. Design target for critical failover latency: <50 ms (requirement, not measured here).
4. Evaluation status
Honest status: no runnable simulator or public link-trace results are packaged in this repository snapshot. Conference abstract text that reported simulated offshore-platform uptime/cost improvements is retained only as historical abstract wording and is NOT promoted to Results. Required for TRL4: open scenario generator, baseline equal-QoS routing, and CIs over seeds.
5. Conclusion
We provide a journal-oriented design manuscript for adaptive multi-criteria field telecom routing with explicit TRL3 honesty. Suitable as a methods/design article pending simulation evidence; SPE OE 2027 abstract track remains a separate VERIFY item for the user.
Appendix — SPE-style abstract text on file (not elevated to Results)
Abstract Objectives/Scope: This paper proposes a novel adaptive data routing system for industrial telecommunication infrastructures in oil and gas fields. The objective is to address the challenge of reliable, cost-effective, and low-latency data transmission across heterogeneous networks (5G, satellite, and industrial Ethernet) in remote and harsh environments. The scope includes real-time monitoring, multi-criteria decision-making, and dynamic failover mechanisms to ensure uninterrupted operation of critical control and monitoring systems. Methods, Procedures, Process: The proposed system employs a multi-layer architecture consisting of: (1) a network monitoring module that continuously measures key parameters (bandwidth, latency, packet loss, cost, and QoS) across all available links; (2) a data classification module that categorizes each data stream based on criticality level (critical vs. non-critical); (3) a dynamic multi-criteria decision-making module using Fuzzy Analytical Hierarchy Process (Fuzzy AHP) to compute real-time utility scores and select the optimal path for each data stream independently; and (4) an adaptive routing module that performs event-driven failover within <50 ms for critical data, while using timeout-based switching for non-critical data. Results, Observations, Conclusions: Preliminary results indicate that the proposed system reduces communication costs by up to 40% by intelligently routing non-critical data through lower-cost links while ensuring critical data (e.g., PLC commands, safety alarms, pressure/temperature sensor readings) are transmitted via the most reliable and lowest-latency path. The system maintains seamless connectivity with automatic failover under 50 milliseconds for critical data streams, eliminating the need for timeout-based recovery and preventing data loss during network degradation. Field simulations in a representative offshore oil platform scenario demonstrated 99.97% uptime for critical data transmission across 5G, satellite, and Ethernet links. The criticality-aware differentiation mechanism significantly reduces false alarms and unnecessary switching events, improving overall network stability. These findings confirm that the system enhances operational resilience, reduces downtime-related costs, and provides a scalable solution for digital transformation in upstream oil and gas operations. Novel/Additive Information: This paper presents a novel integration of Fuzzy AHP-based multi-criteria de
Declarations
Author: Mohammad Parsa Sohrabi (oil.ms.sohrabi@gmail.com). Funding: None.
