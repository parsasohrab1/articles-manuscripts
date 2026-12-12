#!/usr/bin/env python3
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))
from twindrift.pipeline import run
if __name__ == "__main__":
    print(run(ROOT)["trl_claim"][:140])
