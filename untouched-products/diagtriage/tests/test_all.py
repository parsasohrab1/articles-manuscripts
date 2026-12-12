import json, numpy as np, pandas as pd
from diagtriage import eval_utils as ev, ops_replay, run, data

def test_helpers():
    y=np.r_[np.zeros(30),np.ones(30)]; p=np.linspace(0,1,60); a,lo,hi=ev.auc_ci(y,p,n_boot=50); assert lo<=a<=hi

def test_main(tmp_path, monkeypatch):
    def fake_acute():
        rng=np.random.default_rng(0); n=80
        df=pd.DataFrame({"temp":rng.normal(37,1,n),"nausea":rng.integers(0,2,n),"lumbar":rng.integers(0,2,n),
            "urine_pushing":rng.integers(0,2,n),"micturition_pains":rng.integers(0,2,n),"burning":rng.integers(0,2,n)})
        df["y_bladder"]=rng.integers(0,2,n); df["y_nephritis"]=rng.integers(0,2,n); df["y"]=(df.y_bladder|df.y_nephritis); df["acuity"]=df.y; df["cohort"]="a"; return df
    def fake_heart():
        rng=np.random.default_rng(1); n=120
        cols=["age","sex","cp","trestbps","chol","fbs","restecg","thalach","exang","oldpeak","slope","ca","thal"]
        df=pd.DataFrame({c:rng.normal(size=n) for c in cols}); df["num"]=(df.age>0).astype(int); df["y"]=df["num"]; df["acuity"]=df["num"]; df["cohort"]="h"; return df
    monkeypatch.setattr(data,"load_acute",fake_acute); monkeypatch.setattr(data,"load_heart",fake_heart)
    out,figs=tmp_path/"r.json",tmp_path/"f"; run.main(["--out",str(out),"--figs",str(figs)])
    assert "TRL5" in json.load(open(out))["trl_claim"]
