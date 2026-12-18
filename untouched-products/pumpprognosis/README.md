# PumpPrognosis — pump fault prognosis

**Author:** Mohammad Parsa Sohrabi <oil.ms.sohrabi@gmail.com>
**Affiliation:** Chairman of the Board, PetroPalaToos, Iran; corresponding email info@petropala.com (secondary contact: oil.ms.sohrabi@gmail.com)
**Slug:** `pumpprognosis`

## TRL claim (honest)

TRL5 — integrated prototype validated on real water-pump sensor data (machine_status NORMAL/RECOVERING/BROKEN) in a relevant operational-replay environment (temporal streaming scoring with latency/drift/failure-case reporting), with external validation on the independent UCI hydraulic-systems pump-leakage labels. Not plant SCADA deployment. Primary event-centred held-out performance remains weak (F1=0.300; ROC-AUC=0.500), and only 3 of 7 BROKEN events were caught within the replay pre-window; external UCI performance is stronger but does not erase the primary-stream limitation.

## Evidence table

| Evidence | Present | Location |
|---|---|---|
| Download script | yes | scripts/download_data.py |
| Integrated prototype + results | yes | run.py, results/, figures/ |
| Unit tests | yes | tests/ |
| Held-out / temporal / LOO splits | yes | results.json |
| External independent dataset/unit | yes | results.json external_validation |
| Operational replay (latency/drift/failures) | yes | results.json operational_replay |
| environment.lock | yes | environment.lock |


## One-command run

```bash
python scripts/download_data.py && python run.py && python -m pytest -q
```

Code under articles-manuscripts/untouched-products/<slug>/ (product-repo git push returned HTTP 403). The primary sensor stream is sourced from a public GitHub repository with limited provenance; cite it transparently and do not claim plant validation.
