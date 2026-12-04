# Data the owner must provide (updated 2026-10-25)

Rule: public data without login/CAPTCHA is downloaded by Claude. Items below need an account, a request form, or are the owner's own data. Put files in `...\articles peoducts dev\INBOX-data\` unchanged; Claude places them in the right repo. Links are from memory, check them and the licence first. Never send passwords, tokens or API keys.

| Priority | Product | What | Where | Status |
|---|---|---|---|---|
| 1 | qshot-lab, QGrid-Part, QRNG-Audit | Real IBM hardware run (Pauli-term counts, fresh random bits) | Owner's IBM Quantum account; Claude writes the script, owner runs it and returns the output file | open |
| 3 | FIDPS | Drilling / formation-damage data | Equinor Volve (registration) or own data | open |
| 3 | Terminals | Reservoir-level / terminal inventory data | internal | open |
| 4 | ApexAsset | NASA IMS bearing or NASA battery data | NASA Prognostics Data Repository (Claude tries first) | open |
| 4 | ICS | SWaT/WADI (optional; HAI is public) | iTrust SUTD request form | optional |
| 5 | HydroGate | NLDAS precipitation (optional) | NASA Earthdata (free account) | optional |
| 5 | All | Patent claim files (HQCA, 3429, 3426, 9468, 9469, 9471, 1654, 1782, 1566, 3869) | owner's patent archive | open |

Done / dropped:
- ExplainGuard: BiomedCLIP weights received and used. RSNA localisation dropped for this paper (labels alone are useless without RSNA images; Kaggle download failed).
- HQCA: EGFR data downloaded by Claude from ChEMBL.
