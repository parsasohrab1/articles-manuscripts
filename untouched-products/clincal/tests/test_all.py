import json, numpy as np, pandas as pd, pytest
from clincal import data, eval_utils as ev, ops_replay, run

def test_eval_helpers():
    y=np.r_[np.zeros(40), np.ones(40)]; p=np.linspace(0.1,0.9,80)
    a,lo,hi=ev.auc_ci(y,p,n_boot=100); assert lo<=a<=hi
    assert ev.ece(y,y.astype(float))==0.0

def test_ops_replay_smoke():
    rng=np.random.default_rng(0)
    X=rng.normal(size=(200,5)); y=(X[:,0]>0).astype(int)
    r=ops_replay.replay(X[:100],y[:100],X[100:],y[100:],batch_size=10)
    assert r["n_stream"]>0 and "decision_counts" in r

def test_main(tmp_path, monkeypatch):
    # Use tiny cached frames by monkeypatching loaders
    def fake_heart():
        rng=np.random.default_rng(0); n=120
        df=pd.DataFrame({c:rng.normal(size=n) for c in ["age","sex","cp","trestbps","chol","fbs","restecg","thalach","exang","oldpeak","slope","ca","thal"]})
        df["num"]=(df["age"]>0).astype(int); df["y"]=df["num"]; df["cohort"]="h"; return df
    def fake_breast():
        rng=np.random.default_rng(1); n=150
        df=pd.DataFrame({f"f{i}":rng.normal(size=n) for i in range(30)})
        df["diagnosis"]=np.where(df["f0"]>0,"M","B"); df["y"]=(df["diagnosis"]=="M").astype(int); df["id"]=np.arange(n); df["cohort"]="b"; return df
    monkeypatch.setattr(data, "load_heart", fake_heart)
    monkeypatch.setattr(data, "load_breast", fake_breast)
    out, figs = tmp_path/"r.json", tmp_path/"f"
    run.main(["--out", str(out), "--figs", str(figs)])
    r=json.load(open(out)); assert "TRL5" in r["trl_claim"]
