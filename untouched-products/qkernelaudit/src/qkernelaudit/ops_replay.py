from __future__ import annotations
import time, numpy as np
from collections import Counter
from . import kernels, eval_utils as ev

def replay(Xtr,ytr,Xstream,ystream,batch_size=20,seed=0):
    # Fit kernel ridge on train; stream batches; monitor alignment drift vs initial kernel
    from sklearn.preprocessing import StandardScaler
    sc=StandardScaler().fit(Xtr); Xtr_s=sc.transform(Xtr)
    Ktr=kernels.fidelity_kernel(Xtr_s)
    n=len(Xstream); cal_n=min(max(5,n//5), max(1,n-1))
    Xcal,ycal=sc.transform(Xstream[:cal_n]),ystream[:cal_n]
    Xte,yte=sc.transform(Xstream[cal_n:]),ystream[cal_n:]
    if len(Xte)==0:
        Xte,yte=Xcal,ycal
    p_cal=kernels.kernel_ridge_proba(Ktr,ytr,kernels.fidelity_kernel(Xtr_s,Xcal))
    K_ref=kernels.fidelity_kernel(Xcal)
    latencies,decisions,cover,failures,align=[],[],[],[],[]
    t0w=time.perf_counter()
    for i in range(0,len(Xte),batch_size):
        xb,yb=Xte[i:i+batch_size],yte[i:i+batch_size]
        t0=time.perf_counter()
        Kt=kernels.fidelity_kernel(Xtr_s,xb)
        p=kernels.kernel_ridge_proba(Ktr,ytr,Kt)
        sets=ev.conformal_sets(p_cal,ycal,p,0.1)
        # alignment of batch self-kernel vs ref size-matched — use first min rows of ref
        Kb=kernels.fidelity_kernel(xb)
        m=min(len(K_ref),len(Kb))
        al=kernels.kernel_alignment(K_ref[:m,:m], Kb[:m,:m]) if m>=3 else None
        align.append(al)
        latencies.append((time.perf_counter()-t0)*1000/max(1,len(xb)))
        for j in range(len(xb)):
            s=sets[j]; nlab=int(s.sum()); cover.append(bool(s[int(yb[j])]))
            if nlab==0: decisions.append("failure_empty"); failures.append({"i":i+j})
            elif nlab==2: decisions.append("abstain_audit")
            else: decisions.append("flag_positive" if int(np.argmax(s))==1 else "clear")
    return {"n_stream":int(len(Xte)),"mean_latency_ms":float(np.mean(latencies)) if latencies else None,
            "p95_latency_ms":float(np.percentile(latencies,95)) if latencies else None,
            "wall_s":float(time.perf_counter()-t0w),"empirical_coverage":float(np.mean(cover)) if cover else None,
            "decision_counts":dict(Counter(decisions)),"failure_cases_n":len(failures),
            "kernel_alignment_drift":[a for a in align if a is not None]}
