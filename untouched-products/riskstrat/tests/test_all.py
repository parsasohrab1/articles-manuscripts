import json, numpy as np, pandas as pd
from riskstrat import eval_utils as ev, ops_replay, run, data

def test_helpers():
    y=np.r_[np.zeros(40),np.ones(40)]; p=np.linspace(0.2,0.8,80); a,lo,hi=ev.auc_ci(y,p,n_boot=50); assert 0<=a<=1

def test_main(tmp_path, monkeypatch):
    def fake_d(max_rows=None):
        rng=np.random.default_rng(0); n=400
        df=pd.DataFrame({c:rng.integers(0,10,n) for c in data.FEATS})
        df["admission_type_id"]=rng.integers(1,4,n); df["admission_source_id"]=rng.integers(1,5,n)
        df["encounter_id"]=np.arange(n); df["patient_nbr"]=np.arange(n)
        df["y"]=((df.admission_type_id==1)|(df.time_in_hospital>=8)).astype(int); df["cohort"]="d"; return df
    def fake_h():
        rng=np.random.default_rng(1); n=120
        cols=["age","sex","cp","trestbps","chol","fbs","restecg","thalach","exang","oldpeak","slope","ca","thal"]
        df=pd.DataFrame({c:rng.normal(size=n) for c in cols}); df["num"]=(df.age>0).astype(int); df["y"]=df["num"]; df["cohort"]="h"; return df
    monkeypatch.setattr(data,"load_diabetes130",fake_d); monkeypatch.setattr(data,"load_heart",fake_h)
    out,figs=tmp_path/"r.json",tmp_path/"f"; run.main(["--out",str(out),"--figs",str(figs)])
    body=json.load(open(out))
    assert body["maturity_level"]==5 and "maturity_note" in body
