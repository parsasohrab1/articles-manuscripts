"""Streaming calibration-monitoring replay on a real external clinical table."""
from __future__ import annotations
import time
import numpy as np
from . import eval_utils as ev

def replay(Xtr, ytr, Xstream, ystream, batch_size=20, seed=0):
    # Fit on train; calibrate on first stream window; score rest
    n = len(Xstream)
    cal_n = max(30, n // 5)
    Xcal, ycal = Xstream[:cal_n], ystream[:cal_n]
    Xte, yte = Xstream[cal_n:], ystream[cal_n:]
    p_cal = ev.calibrate_proba(Xtr, ytr, Xcal, seed=seed)
    # use raw logit for conformal scores from cal window via uncalibrated then isotonic on train
    p_cal_raw = ev.train_predict(Xtr, ytr, Xcal, seed=seed)
    latencies, decisions, cover, failures = [], [], [], []
    t_wall0 = time.perf_counter()
    for i in range(0, len(Xte), batch_size):
        xb, yb = Xte[i:i+batch_size], yte[i:i+batch_size]
        t0 = time.perf_counter()
        p = ev.calibrate_proba(Xtr, ytr, xb, seed=seed)
        sets = ev.conformal_sets(p_cal_raw, ycal, p, 0.1)
        latencies.append((time.perf_counter()-t0)*1000/max(1,len(xb)))
        for j in range(len(xb)):
            s = sets[j]; nlab=int(s.sum()); covered=bool(s[int(yb[j])]); cover.append(covered)
            if nlab==0:
                decisions.append("failure_empty"); failures.append({"i":i+j,"p":float(p[j])})
            elif nlab==2:
                decisions.append("abstain")
            else:
                decisions.append("alert_positive" if int(np.argmax(s))==1 else "clear")
    from collections import Counter
    c = Counter(decisions)
    return {
        "n_stream": int(len(Xte)),
        "mean_latency_ms": float(np.mean(latencies)) if latencies else None,
        "p95_latency_ms": float(np.percentile(latencies,95)) if latencies else None,
        "wall_s": float(time.perf_counter()-t_wall0),
        "empirical_coverage": float(np.mean(cover)) if cover else None,
        "decision_counts": dict(c),
        "failure_cases_n": len(failures),
        "failure_cases_sample": failures[:10],
        "ece_stream": ev.ece(yte, ev.calibrate_proba(Xtr, ytr, Xte, seed=seed)),
    }
