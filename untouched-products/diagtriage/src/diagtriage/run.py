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
    a=ap.parse_args(argv)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True); Path(a.figs).mkdir(parents=True, exist_ok=True)
    acute=data.load_acute(); heart=data.load_heart()
    Xa=acute[["temp","nausea","lumbar","urine_pushing","micturition_pains","burning"]].to_numpy(float); ya=acute["y"].to_numpy(int)
    Xh=heart[["age","sex","cp","trestbps","chol","fbs","restecg","thalach","exang","oldpeak","slope","ca","thal"]].to_numpy(float); yh=heart["y"].to_numpy(int)
    models={}
    for kind in ("logit","rf"):
        p=ev.cv_proba(Xa,ya,kind=kind); auc,lo,hi=ev.auc_ci(ya,p); models[f"acute|{kind}"]={"auc":auc,"ci":[lo,hi],"ece":ev.ece(ya,p)}
    # external heart triage
    Xtr,Xte,ytr,yte=train_test_split(Xh,yh,test_size=0.35,stratify=yh,random_state=0)
    p=ev.train_predict(Xtr,ytr,Xte); auc,lo,hi=ev.auc_ci(yte,p)
    external={"dataset":"UCI Heart Cleveland full","n":int(len(heart)),"heldout_auc":auc,"ci":[lo,hi],"ece":ev.ece(yte,p)}
    # ops replay on heart age-ordered; also acute temp-ordered
    order=np.argsort(Xh[:,0]); Xs,ys=Xh[order],yh[order]; cut=int(0.55*len(Xs))
    replay=ops_replay.replay(Xs[:cut],ys[:cut],Xs[cut:],ys[cut:],batch_size=20)
    order_a=np.argsort(Xa[:,0]); Xas,yas=Xa[order_a],ya[order_a]; cut_a=int(0.55*len(Xas))
    replay_a=ops_replay.replay(Xas[:cut_a],yas[:cut_a],Xas[cut_a:],yas[cut_a:],batch_size=10)
    res={"primary_dataset":{"name":"UCI Acute Inflammations (full)","n":int(len(acute)),"n_pos":int(ya.sum())},
         "models":models,"external_dataset":external,"ops_replay_heart":replay,"ops_replay_acute":replay_a,
         "trl_claim":("TRL5: integrated diagnostic-triage prototype validated on real UCI Acute Inflammations "
                      "with external real UCI Heart Disease ranking/replay (public data; not ED deployment)"),
         "differentiation":"Not riskstrat (no diabetes 130 risk strata); not clincal (triage ranking not calibration-first)."}
    fig,ax=plt.subplots(); ax.bar(["acute logit","acute rf","heart ext"],[models["acute|logit"]["auc"],models["acute|rf"]["auc"],external["heldout_auc"]],color="#1f6f8b")
    ax.set_ylim(0.4,1); ax.set_ylabel("AUC"); ax.set_title("DiagTriage AUCs"); fig.tight_layout(); fig.savefig(f"{a.figs}/f1.png",dpi=130); plt.close()
    dc=replay["decision_counts"]; fig,ax=plt.subplots(); ax.bar(list(dc),list(dc.values()),color="#c2703d"); ax.set_title("Heart ops-replay triage decisions"); fig.tight_layout(); fig.savefig(f"{a.figs}/f2.png",dpi=130); plt.close()
    json.dump(res, open(a.out,"w"), indent=2)
    print(json.dumps({"trl":res["trl_claim"],"external_auc":auc,"ops":replay["decision_counts"]},indent=2))

if __name__=="__main__":
    main()
