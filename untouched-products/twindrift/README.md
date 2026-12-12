# TwinDrift — digital-twin drift monitoring on NASA battery ageing

**Author:** Mohammad Parsa Sohrabi <oil.ms.sohrabi@gmail.com>
**Affiliation:** Petro Pala Toos, Tehran, Iran; Parsa International Group, Istanbul, Turkey

## TRL claim (honest)

TRL5 — integrated prototype validated on real NASA PCoE Li-ion ageing cycles (primary FY08Q4 cells B0005/6/7/18) in a relevant operational-replay environment (cycle-stream twin residual monitoring with latency/drift/failure-case reporting), with external validation on independent NASA PCoE cells from other batches. Not OEM digital-twin plant deployment.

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

Host note: code under articles-manuscripts/untouched-products/twindrift/ (product-repo push 403).
