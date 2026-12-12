from __future__ import annotations
import time, numpy as np
from . import eval_utils as ev

def replay(Xtr,ytr,Xstream,ystream,batch_size=15,seed=0):
    n=len(Xstream); cal_n=max(20,n//5)
    Xcal,ycal=Xstream[:cal_n],ystream[:cal_n]
    Xte,yte=Xstream[cal_n:],ystream[cal_n:]
    p_cal=ev.train_predict(Xtr,ytr,Xcal,seed=seed)
    latencies,decisions,cover,failures=[],[],[],[]
    t0w=time.perf_counter()
    for i in range(0,len(Xte),batch_size):
        xb,yb=Xte[i:i+batch_size],yte[i:i+batch_size]
        t0=time.perf_counter()
        p=ev.train_predict(Xtr,ytr,xb,seed=seed)
        sets=ev.conformal_sets(p_cal,ycal,p,0.1)
        # triage rank = probability
        ranks=np.argsort(-p)
        latencies.append((time.perf_counter()-t0)*1000/max(1,len(xb)))
        for j in range(len(xb)):
            s=sets[j]; nlab=int(s.sum()); cover.append(bool(s[int(yb[j])]))
            if nlab==0: decisions.append("failure_empty"); failures.append({"i":i+j})
            elif nlab==2: decisions.append("abstain_review")
            else: decisions.append("triage_high" if int(np.argmax(s))==1 else "triage_low")
    from collections import Counter
    return {"n_stream":int(len(Xte)),"mean_latency_ms":float(np.mean(latencies)) if latencies else None,
            "p95_latency_ms":float(np.percentile(latencies,95)) if latencies else None,
            "wall_s":float(time.perf_counter()-t0w),"empirical_coverage":float(np.mean(cover)) if cover else None,
            "decision_counts":dict(Counter(decisions)),"failure_cases_n":len(failures),
            "top_rank_precision_at_5": float(np.mean(yte[np.argsort(-ev.train_predict(Xtr,ytr,Xte,seed=seed))[:5]])) if len(Xte)>=5 else None}
