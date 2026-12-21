import numpy as np
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from nucopenset import reject  # noqa: E402


def test_threshold_keep_frac():
    rng = np.random.default_rng(0)
    p = rng.random((200, 5))
    thr = reject.threshold(p, keep=0.9)
    assert 0 <= thr <= 1
    assert abs((np.max(p, 1) >= thr).mean() - 0.9) < 0.05


def test_rates_bounds():
    p_k = np.array([[0.2, 0.8], [0.9, 0.1]])
    p_u = np.array([[0.3, 0.7], [0.1, 0.9]])
    kr, ud = reject.rates(p_k, p_u, thr=0.5)
    assert 0 <= kr <= 1
    assert 0 <= ud <= 1