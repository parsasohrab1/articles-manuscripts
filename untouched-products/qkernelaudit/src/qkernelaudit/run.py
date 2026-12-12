from __future__ import annotations
import argparse, json
from pathlib import Path
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from . import data, kernels, eval_utils as ev, ops_replay

def audit_dataset(df, feat_cols, name):
    X=df[feat_cols].to_numpy(float); y=df["y"].to_numpy(int)
    Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=0.35,stratify=y,random_state=0)
    sc=StandardScaler().fit(Xtr); Xtr_s,Xte_s=sc.transform(Xtr),sc.transform(Xte)
    Kr_tr,Kr_te=kernels.rbf_kernel(Xtr_s),kernels.rbf_kernel(Xtr_s,Xte_s)
    Kf_tr,Kf_te=kernels.fidelity_kernel(Xtr_s),kernels.fidelity_kernel(Xtr_s,Xte_s)
    pr=kernels.kernel_ridge_proba(Kr_tr,ytr,Kr_te); pf=kernels.kernel_ridge_proba(Kf_tr,ytr,Kf_te)
    align=kernels.kernel_alignment(Kr_tr,Kf_tr)
    return {
        "dataset":name,"n":int(len(df)),
        "rbf":{"auc":ev.auc_ci(yte,pr)[0],"ece":ev.ece(yte,pr)},
        "fidelity_qinspired":{"auc":ev.auc_ci(yte,pf)[0],"ece":ev.ece(yte,pf)},
        "kernel_alignment_rbf_vs_fidelity":align,
        "delta_auc_fidelity_minus_rbf": float(ev.auc_ci(yte,pf)[0]-ev.auc_ci(yte,pr)[0]),
    }

def main(argv=None):
    ap=argparse.ArgumentParser(); ap.add_argument("--out",default="results/results.json"); ap.add_argument("--figs",default="results/figs")
    a=ap.parse_args(argv)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True); Path(a.figs).mkdir(parents=True, exist_ok=True)
    wine=data.load_wine(); bank=data.load_banknote()
    primary=audit_dataset(wine,[f"f{i}" for i in range(13)],"UCI Wine full")
    external=audit_dataset(bank,["f0","f1","f2","f3"],"UCI Banknote Authentication full")
    # ops replay on banknote ordered by f0
    X=bank[["f0","f1","f2","f3"]].to_numpy(float); y=bank["y"].to_numpy(int)
    order=np.argsort(X[:,0]); Xs,ys=X[order],y[order]; cut=int(0.55*len(Xs))
    replay=ops_replay.replay(Xs[:cut],ys[:cut],Xs[cut:],ys[cut:],batch_size=30)
    res={"primary":primary,"external":external,"ops_replay":replay,
         "trl_claim":("TRL5: integrated kernel-audit prototype (classical RBF vs amplitude-encoding fidelity kernel, "
                      "classical simulation) validated on real UCI Wine with external real UCI Banknote and "
                      "operational-replay alignment/alert stream. No QPU hardware access — simulation audit only."),
         "hardware_note":"No IBM QPU job was executed; fidelity kernel is a classical quantum-inspired baseline.",
         "differentiation":"Not qsysprofile (device calibration); not cisesi-caldrift (not IBM drift product framing)."}
    fig,ax=plt.subplots(); ax.bar(["Wine RBF","Wine Fid","Bank RBF","Bank Fid"],
           [primary["rbf"]["auc"],primary["fidelity_qinspired"]["auc"],external["rbf"]["auc"],external["fidelity_qinspired"]["auc"]],color="#1f6f8b")
    ax.set_ylim(0.4,1.05); ax.set_title("Kernel audit AUCs"); fig.tight_layout(); fig.savefig(f"{a.figs}/f1.png",dpi=130); plt.close()
    fig,ax=plt.subplots(); ax.plot(replay["kernel_alignment_drift"], color="#c2703d"); ax.set_title("Ops replay fidelity self-alignment"); fig.tight_layout(); fig.savefig(f"{a.figs}/f2.png",dpi=130); plt.close()
    json.dump(res, open(a.out,"w"), indent=2)
    print(json.dumps({"trl":res["trl_claim"],"primary_align":primary["kernel_alignment_rbf_vs_fidelity"],"ops":replay["decision_counts"]},indent=2))

if __name__=="__main__":
    main()
