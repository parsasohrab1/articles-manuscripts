# articles-npa-volumetrics

Integrated prototype: MRI-derived brain volumetrics for dementia **screening alerts** on real public OASIS tables.

**Product-repo note:** `parsasohrab1/articles-npa-volumetrics` is private and this agent’s git token cannot clone/push it. Upgraded code lives here under `articles-manuscripts/untouched-products/npa-volumetrics/` for sync back to the product repo on the author’s laptop.

## Differentiation (avoid dual submission)

| Sibling pack | Claim | This paper |
|---|---|---|
| **neuropredict** (JMS) | Multimodal CDSS; pattern-inspired / synthetic-style cohorts | Real OASIS-1 + OASIS-2 **volumetric tables only**; conformal screening alerts |
| **readmitcal** | Diabetes readmission calibration | Neuroimaging volumetrics — unrelated outcome |
| **cisesi-caldrift** | Quantum/device calibration drift | Not quantum |

## TRL evidence table

| Criterion | Evidence | Status |
|---|---|---|
| Real primary data (full public table) | OASIS-1 cross-sectional clinical CSV via Hugging Face mirror | Pass |
| External / second real cohort | OASIS-2 longitudinal **first visit** (public mirror; accept OASIS terms) | Pass |
| Integrated prototype | ingest → preprocess → train → infer → conformal alert/abstain | Pass |
| Held-out protocol | Repeated stratified 5-fold CV (subject-level rows) on OASIS-1 | Pass |
| Operational replay | Rolling batch stream of OASIS-2 with latency, coverage drift, failure cases | Pass |
| Tests + one-command run | `pytest`; `./scripts/run_all.sh` | Pass |
| `results.json` + figures + lock | `results/`, `requirements.lock.txt` | Pass |
| **TRL claim** | **TRL5: integrated prototype validated on real OASIS-1 with OASIS-2 external validation and operational-replay screening (public data; not hospital deployment)** | Stated |

Scope honesty: this is a **relevant operational-replay environment on public imaging-derived tables**, not a live hospital PACS/CDSS deployment.

## Data (not redistributed)

- OASIS-1: Marcus et al., 2007, *J Cogn Neurosci* 19:1498 — https://sites.wustl.edu/oasisbrains/
- OASIS-2: Marcus et al., 2010 longitudinal OASIS — accept the same OASIS data-use terms before download.

```bash
# downloads happen inside the run; mirrors:
# OASIS-1 HF: pzarzycki/mri-oasis-1-ixi-pre
# OASIS-2 demographics CSV mirror used by fetch_oasis2()
```

## One-command reproducible run

```bash
./scripts/run_all.sh
```

Writes `results/results.json`, `results/figs/f1..f8.png`, refreshes `requirements.lock.txt`, runs unit tests.

## Manual steps

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]" || pip install -e . pytest pytest-cov
python -m npavol.run
pytest
```
