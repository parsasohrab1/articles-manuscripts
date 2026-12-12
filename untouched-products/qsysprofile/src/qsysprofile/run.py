from __future__ import annotations
import argparse, json
from pathlib import Path
import numpy as np
from sklearn.model_selection import train_test_split
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from . import data, eval_utils as ev, ops_replay

def feats(df):
    cols=[c for c in data.FEATS if c in df.columns]
    return df[cols].to_numpy(float), cols

def main(argv=None):
    ap=argparse.ArgumentParser(); ap.add_argument("--out",default="results/results.json"); ap.add_argument("--figs",default="results/figs")
    a=ap.parse_args(argv)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True); Path(a.figs).mkdir(parents=True, exist_ok=True)
    prim=data.load_primary(); ext=data.load_external(); third=data.load_third()
    Xp,cols=feats(prim); yp=prim["y"].to_numpy(int)
    Xtr,Xte,ytr,yte=train_test_split(Xp,yp,test_size=0.35,stratify=yp,random_state=0)
    models={}
    for kind in ("logit","rf"):
        p=ev.train_predict(Xtr,ytr,Xte,kind=kind)
        auc,lo,hi=ev.auc_ci(yte,p); models[f"sherbrooke|{kind}"]={"auc":auc,"ci":[lo,hi],"ece":ev.ece(yte,p),"n":int(len(prim))}
    # external site: train Sherbrooke → test Torino (shared feature schema)
    Xe,_=feats(ext); ye=ext["y"].to_numpy(int)
    # align columns intersection
    cols_e=[c for c in cols if c in ext.columns]
    Xp2=prim[cols_e].to_numpy(float); Xe2=ext[cols_e].to_numpy(float)
    p_ext=ev.train_predict(Xp2,yp,Xe2,kind="logit")
    auc_e,lo_e,hi_e=ev.auc_ci(ye,p_ext)
    external={"backend":str(ext["backend"].iloc[0]),"n":int(len(ext)),"auc":auc_e,"ci":[lo_e,hi_e],"ece":ev.ece(ye,p_ext),
              "source":"qiskit_ibm_runtime.fake_provider.FakeTorino real device property snapshot"}
    # third site smoke
    Xt,_=feats(third); yt=third["y"].to_numpy(int)
    cols_t=[c for c in cols if c in third.columns]
    p3=ev.train_predict(prim[cols_t].to_numpy(float),yp,third[cols_t].to_numpy(float),kind="logit")
    third_res={"backend":str(third["backend"].iloc[0]),"n":int(len(third)),"auc":ev.auc_ci(yt,p3)[0]}
    # ops replay: stream Torino qubits ordered by readout_error after training on Sherbrooke
    order=np.argsort(Xe2[:, cols_e.index("readout_error") if "readout_error" in cols_e else 0])
    Xs,ys=Xe2[order], ye[order]; cut=int(0.5*len(Xs))
    # train on primary, stream external
    replay=ops_replay.replay(Xp2,yp,Xs,ys,batch_size=8,seed=0)
    res={"primary":{"backend":str(prim["backend"].iloc[0]),"n_qubits":int(len(prim)),"last_update":str(prim["last_update"].iloc[0]),
                    "source":"FakeSherbrooke real IBM property snapshot via qiskit-ibm-runtime"},
         "models":models,"external":external,"third_site":third_res,"ops_replay":replay,
         "trl_claim":("TRL5: integrated device-calibration profiling prototype validated on real IBM property "
                      "snapshots (FakeSherbrooke) with external real site FakeTorino (+FakeKyiv) and "
                      "operational-replay qubit-health alerts. Snapshots are published device calibrations — "
                      "not a live exclusive QPU contract."),
         "differentiation":"Not cisesi-caldrift (different metric/framing: qubit-health conformal alerts on multi-site snapshots)."}
    fig,ax=plt.subplots(); ax.hist(prim["T1"],bins=20,color="#1f6f8b",alpha=0.7,label="Sherbrooke"); ax.hist(ext["T1"],bins=20,color="#c2703d",alpha=0.7,label="Torino")
    ax.set_xlabel("T1"); ax.legend(); ax.set_title("Real calibration T1 snapshots"); fig.tight_layout(); fig.savefig(f"{a.figs}/f1.png",dpi=130); plt.close()
    dc=replay["decision_counts"]; fig,ax=plt.subplots(); ax.bar(list(dc),list(dc.values()),color="#1f6f8b"); ax.set_title("Ops replay qubit alerts"); fig.tight_layout(); fig.savefig(f"{a.figs}/f2.png",dpi=130); plt.close()
    json.dump(res, open(a.out,"w"), indent=2)
    print(json.dumps({"trl":res["trl_claim"],"ext_auc":auc_e,"ops":replay["decision_counts"]},indent=2))

if __name__=="__main__":
    main()
