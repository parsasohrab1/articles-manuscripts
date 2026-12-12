An Integrated Health Informatics Platform for Heterogeneous Clinical Data Integration and Analytics: Architecture, Interoperability Tests, and Honest Limits
Mohammad Parsa Sohrabi
Parsa International Group, Istanbul, Türkiye

Target journal: International Journal of Medical Informatics (Scimago Q1 relevant category; hybrid subscription / no APC).
OA selection: At acceptance / rights form: choose subscription / publish under the subscription model (NOT Gold OA / NOT Open Access). Hybrid SUB-0 → USD 0 APC. Do not select Gold OA; Iran is not on Research4Life Group A/B so automatic R4L OA waiver does not apply.
Editor note: Replace BMC MIDM gold-OA APC target. Emphasize interoperable clinical data integration and software tests (not clinical efficacy). Genomics/wearables remain roadmap only.

Corresponding author: oil.ms.sohrabi@gmail.com
Abstract
Hospitals accumulate electronic health records, laboratory tables, DICOM studies and HL7/FHIR event streams in disconnected stores. This paper describes BAREKAT Big Data Analytics in Health, an open software platform that integrates those modalities through an ETL warehouse (PostgreSQL), object storage (MinIO), streaming (Kafka) and analytics services (FastAPI, Spark, Streamlit). We report software-level evidence only: unit tests for metrics and related modules passed in this rebuild environment (2 passed). We do not claim clinical performance, prospective validation or TRL 5. Genomic and wearable pipelines are explicitly out of scope in the current release. The contribution is a reproducible systems description and interoperability-oriented software package suitable as a methods / software article, not a clinical efficacy trial.
Keywords: health informatics; HL7 FHIR; DICOM; clinical data integration; software platform
1. Introduction
Integrating heterogeneous clinical data remains a practical bottleneck for analytics and decision support. Rather than proposing a new predictive model, this manuscript documents a deployable integration stack and the tests that exercise its metric and explainability helpers. Clinical claims are withheld until real-site evaluation is available.
2. System architecture
The platform ingests CSV/HL7/DICOM into an ETL pipeline writing a PostgreSQL warehouse and MinIO object store; Kafka carries streaming clinical events; Spark supports batch analytics; FastAPI exposes RBAC-protected services; Streamlit provides dashboards. Docker Compose files ship development and staging topologies. Public code: https://github.com/parsasohrab1/BAREKAT-Big-Data-Analytics-in-Health
3. Methods and evidence
Evidence in this pack is limited to (i) architecture and README documentation and (ii) automated unit tests executed 2026-12-12: tests/test_metrics.py — 2 passed. Integration tests that require Docker services were not treated as passed evidence here. No patient-level benchmark dataset is redistributed.
4. Results
Software tests for metrics helpers passed (2/2). No AUROC, sensitivity or outcome improvement numbers are reported, because no clinical cohort evaluation is included.
5. Discussion and limitations
This is a TRL 4 software/methods description. Gaps: full compose-stack load test, real EHR site deployment, and clinical validation. Genomics and wearables remain roadmap items and must not be marketed as delivered features.
6. Data and code availability
Code: https://github.com/parsasohrab1/BAREKAT-Big-Data-Analytics-in-Health ; docs mirror: https://github.com/parsasohrab1/BAREKAT-Big-Data-Analytics-in-Health-docs
7. Declarations
Authorship: Mohammad Parsa Sohrabi is the sole author.
Corresponding author: Mohammad Parsa Sohrabi <oil.ms.sohrabi@gmail.com>.
Conflicts of interest: None declared.
Funding: None.
Data availability: As stated in the manuscript and reproducibility package.
AI use: Generative AI tools were used only for editorial packaging of this registration pack (cover letter / highlights formatting). Scientific claims and numbers come from the cited product evidence and are not AI-invented results.
Ethics: No identifiable patient data are released in these packs.
