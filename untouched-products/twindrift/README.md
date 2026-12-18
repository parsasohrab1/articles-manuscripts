# TwinDrift — digital-twin drift monitoring on NASA battery ageing

**Author:** Mohammad Parsa Sohrabi <oil.ms.sohrabi@gmail.com>
**Affiliation:** Chairman of the Board, PetroPalaToos, Iran; corresponding email info@petropala.com (secondary contact: oil.ms.sohrabi@gmail.com)

## TRL claim (honest)

TRL5 — integrated prototype validated on real NASA PCoE Li-ion ageing cycles (primary FY08Q4 cells B0005/6/7/18) in a relevant operational-replay environment (cycle-stream twin residual monitoring with latency/drift/failure-case reporting), with external validation on independent NASA PCoE cells from other batches. Not OEM digital-twin plant deployment. External performance is weak: 29-cell macro-coverage is 0.308 and macro-MAE is 0.529 Ah; do not present cross-batch calibration as solved.

## Evidence table

| Evidence | Present | Location / note |
|---|---|---|
| Public dataset download script | yes | scripts/download_data.py |
| Integrated prototype | yes | src/twindrift/pipeline.py |
| Unit tests | yes | tests/ |
| results.json + figures | yes | results/, figures/ |
| Leave-one-cell-out + temporal cal | yes | results.json |
| External cells/batches | yes | non-FY08Q4 NASA cells |
| Operational replay | yes | latency/drift/failure-case |
| environment.lock | yes | environment.lock |

## One-command run
```bash
python scripts/download_data.py && python run.py && pytest -q
```

Host note: code under articles-manuscripts/untouched-products/twindrift/ (product-repo push 403). The data-download script currently uses a third-party mirror; verify against NASA's official PCoE repository before final publication.
