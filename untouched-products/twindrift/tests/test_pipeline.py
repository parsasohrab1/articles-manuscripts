from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from twindrift.pipeline import load_cycles
def test_multi_batch():
    df = load_cycles(ROOT / "data" / "cycles.csv")
    assert df["cell"].nunique() >= 8
    assert len(df) > 500
