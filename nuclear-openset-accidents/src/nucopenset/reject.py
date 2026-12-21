"""Maximum-class-probability reject option calibrated on known validation runs."""
import numpy as np


def threshold(p_known_val, keep=0.9):
    """Smallest max-probability so about `keep` of known validation rows are accepted."""
    return float(np.quantile(np.max(p_known_val, axis=1), 1 - keep))


def rates(p_known_test, p_unknown, thr):
    """False rejection on known test runs; unknown detection rate (reject as unknown)."""
    known_reject = float((np.max(p_known_test, axis=1) < thr).mean())
    unknown_detect = float((np.max(p_unknown, axis=1) < thr).mean())
    return known_reject, unknown_detect


def accepted_accuracy(prob, labels, thr):
    """Accuracy on known rows that pass the reject threshold."""
    mx = prob.max(axis=1)
    keep = mx >= thr
    if not keep.any():
        return float("nan"), 0.0
    pred = prob.argmax(axis=1)
    acc = float(np.mean(pred[keep] == labels[keep]))
    return acc, float(keep.mean())