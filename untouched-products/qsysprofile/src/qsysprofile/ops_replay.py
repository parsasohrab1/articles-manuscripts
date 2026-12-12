"""Rolling qubit-health alert replay across a device qubit stream."""
from __future__ import annotations
import time, numpy as np
from collections import Counter
from . import eval_utils as ev

def replay(Xtr,ytr,Xstream,ystream,batch_size=8,seed=0):
    n=len(Xstream); cal_n=max(10,n//5)
    Xcal,ycal=Xstream[:cal_n],ystream[:cal_n]; Xte,yte=Xstream[cal_n:],ystream[cal_n:]
    p_cal=ev.train_predict(Xtr,ytr,Xcal,seed=seed)
    latencies,decisions,cover,failures,drift=[],[],[],[],[]
    t0w=time.perf_counter()
    for i in range(0,len(Xte),batch_size):
        xb,yb=Xte[i:i+batch_size],yte[i:i+batch_size]
        t0=time.perf_counter(); p=ev.train_predict(Xtr,ytr,xb,seed=seed)
        sets=ev.conformal_sets(p_cal,ycal,p,0.1)
        latencies.append((time.perf_counter()-t0)*1000/max(1,len(xb)))
        batch_cover=[]
        for j in range(len(xb)):
            s=sets[j]; nlab=int(s.sum()); covered=bool(s[int(yb[j])]); cover.append(covered); batch_cover.append(covered)
            if nlab==0: decisions.append("failure_empty"); failures.append({"i":i+j})
            elif nlab==2: decisions.append("abstain_recalibrate")
            else: decisions.append("alert_degraded_qubit" if int(np.argmax(s))==1 else "qubit_ok")
        drift.append({"start":int(i),"coverage":float(np.mean(batch_cover)) if batch_cover else None,
                      "mean_readout_error":float(np.mean(xb[:,2])) if xb.size else None})
    return {"n_stream":int(len(Xte)),"mean_latency_ms":float(np.mean(latencies)) if latencies else None,
            "p95_latency_ms":float(np.percentile(latencies,95)) if latencies else None,
            "wall_s":float(time.perf_counter()-t0w),"empirical_coverage":float(np.mean(cover)) if cover else None,
            "decision_counts":dict(Counter(decisions)),"failure_cases_n":len(failures),
            "drift_windows":drift}
