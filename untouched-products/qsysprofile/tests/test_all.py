import json, numpy as np, pandas as pd
from qsysprofile import eval_utils as ev, ops_replay, data, run

def test_helpers():
    y=np.r_[np.zeros(20),np.ones(20)]; p=np.linspace(0,1,40); a,lo,hi=ev.auc_ci(y,p,n_boot=50); assert lo<=a<=hi

def test_main(tmp_path, monkeypatch):
    def fake_frame(name="fake"):
        rng=np.random.default_rng(0); n=64
        df=pd.DataFrame({"T1":rng.uniform(50,400,n),"T2":rng.uniform(50,300,n),"readout_error":rng.uniform(0.001,0.05,n),
            "readout_length":rng.uniform(100,1000,n),"prob_meas0_prep1":rng.uniform(0,0.1,n),"prob_meas1_prep0":rng.uniform(0,0.1,n),
            "qubit":np.arange(n),"backend":name,"last_update":"2025-01-01"})
        df["y"]=((df.readout_error>df.readout_error.median())|(df.T1<df.T1.median())).astype(int); return df
    monkeypatch.setattr(data,"load_primary",lambda: fake_frame("sherbrooke"))
    monkeypatch.setattr(data,"load_external",lambda: fake_frame("torino"))
    monkeypatch.setattr(data,"load_third",lambda: fake_frame("kyiv"))
    out,figs=tmp_path/"r.json",tmp_path/"f"; run.main(["--out",str(out),"--figs",str(figs)])
    assert "TRL5" in json.load(open(out))["trl_claim"]
