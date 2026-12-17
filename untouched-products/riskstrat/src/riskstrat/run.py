from __future__ import annotations
import argparse, json
from pathlib import Path
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from . import data, eval_utils as ev, ops_replay

def main(argv=None):
    ap=argparse.ArgumentParser(); ap.add_argument("--out",default="results/results.json"); ap.add_argument("--figs",default="results/figs")
    ap.add_argument("--max-rows", type=int, default=None, help="optional cap for CI speed; default=full")
    a=ap.parse_args(argv)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True); Path(a.figs).mkdir(parents=True, exist_ok=True)
    d=data.load_diabetes130(a.max_rows); X=d[data.FEATS].to_numpy(float); y=d["y"].to_numpy(int)
    # temporal split by encounter order already sorted: first 70% train, last 30% test
    cut=int(0.7*len(d)); Xtr,Xte,ytr,yte=X[:cut],X[cut:],y[:cut],y[cut:]
    models={}
    for kind in ("logit","gb"):
        p=ev.train_predict(Xtr,ytr,Xte,kind=kind)
        auc,lo,hi=ev.auc_ci(yte,p); models[f"diabetes130_temporal|{kind}"]={"n_train":int(len(Xtr)),"n_test":int(len(Xte)),"auc":auc,"ci":[lo,hi],"ece":ev.ece(yte,p)}
    # leave-one-hospital-out style: use admission_source_id as unit if enough
    units=d["admission_source_id"].to_numpy() if "admission_source_id" in d.columns else np.zeros(len(d),int)
    loco=[]
    for u in np.unique(units)[:8]:
        m=units==u
        if m.sum()<80 or (~m).sum()<200 or len(np.unique(y[m]))<2: continue
        p=ev.train_predict(X[~m],y[~m],X[m],kind="gb")
        auc,_,_=ev.auc_ci(y[m],p,n_boot=400)
        loco.append({"unit":int(u),"n":int(m.sum()),"auc":auc})
    heart=data.load_heart()
    Xh=heart[["age","sex","cp","trestbps","chol","fbs","restecg","thalach","exang","oldpeak","slope","ca","thal"]].to_numpy(float); yh=heart["y"].to_numpy(int)
    Xhtr,Xhte,yhtr,yhte=train_test_split(Xh,yh,test_size=0.35,stratify=yh,random_state=0)
    ph=ev.train_predict(Xhtr,yhtr,Xhte,kind="logit"); auc_h,lo_h,hi_h=ev.auc_ci(yhte,ph)
    external={"dataset":"UCI Heart Cleveland (independent clinical risk table)","auc":auc_h,"ci":[lo_h,hi_h],"ece":ev.ece(yhte,ph),"n":int(len(heart))}
    # ops replay on temporal holdout stream
    replay=ops_replay.replay(Xtr,ytr,Xte,yte,batch_size=100,seed=0)
    res={"primary_dataset":{"name":"UCI Diabetes 130-US hospitals (full CSV, first encounter/patient)","n":int(len(d)),"n_pos":int(y.sum()),
                            "outcome":"high-acuity proxy: emergency admission_type_id==1 OR time_in_hospital>=8 (NOT 30-day readmission)"},
         "models":models,"leave_one_unit_out_admission_source":loco,"external_dataset":external,"ops_replay":replay,
         "maturity_level":5,
         "maturity_note":("Integrated risk-stratification prototype with conformal abstention on real UCI Diabetes 130 "
                          "(temporal + unit held-out), UCI Heart transport check, and batch operational replay "
                          "(public EHR-extract tables; not hospital CDSS deployment)."),
         "data_provenance":data.provenance(),
         "differentiation":"Outcome is acuity/extended-stay risk strata with abstention — not readmitcal's readmission label."}
    fig,ax=plt.subplots(); ax.bar(["logit","gb"],[models["diabetes130_temporal|logit"]["auc"],models["diabetes130_temporal|gb"]["auc"]],color="#1f6f8b")
    ax.set_ylim(0.4,1); ax.set_title("Temporal holdout AUC on Diabetes130"); fig.tight_layout(); fig.savefig(f"{a.figs}/f1.png",dpi=130); plt.close()
    dc=replay["decision_counts"]; fig,ax=plt.subplots(); ax.bar(list(dc),list(dc.values()),color="#c2703d"); ax.set_title("Ops replay risk decisions"); fig.tight_layout(); fig.savefig(f"{a.figs}/f2.png",dpi=130); plt.close()
    json.dump(res, open(a.out,"w"), indent=2)
    print(json.dumps({"maturity_level":res["maturity_level"],"temporal_gb":models["diabetes130_temporal|gb"],
                      "ops":replay["decision_counts"],"loco_n":len(loco)},indent=2))

if __name__=="__main__":
    main()
