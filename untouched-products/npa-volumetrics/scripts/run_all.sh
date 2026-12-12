#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python3 -m pip install -q -e . pytest pytest-cov
python3 -m npavol.run --out results/results.json --figs results/figs
python3 -m pip freeze > requirements.lock.txt
python3 -m pytest -q
echo "OK: results/results.json figures tests lock"
