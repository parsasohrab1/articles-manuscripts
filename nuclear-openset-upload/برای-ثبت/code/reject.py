"""Open-set rejection by maximum class probability: threshold chosen so a target share of KNOWN validation samples is accepted."""
import numpy as np


def threshold(p_known_val, keep=0.9):
    return float(np.quantile(np.max(p_known_val, 1), 1 - keep))


def rates(p_known_test, p_unknown, thr):
    """(false rejection of known samples, detection of unknown samples as unknown)."""
    return float((np.max(p_known_test, 1) < thr).mean()), float((np.max(p_unknown, 1) < thr).mean())
