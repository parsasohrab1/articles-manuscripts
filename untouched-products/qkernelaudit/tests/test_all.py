import json, numpy as np, pandas as pd
from qkernelaudit import kernels, eval_utils as ev, data, run

def test_kernels():
    rng=np.random.default_rng(0); X=rng.normal(size=(40,4)); y=(X[:,0]>0).astype(int)
    K=kernels.fidelity_kernel(X); assert K.shape==(40,40) and np.allclose(np.diag(K),1,atol=1e-6)
    p=kernels.kernel_ridge_proba(K,y,K); assert p.shape==(40,)
    Kt=kernels.fidelity_kernel(X, X[:10]); p2=kernels.kernel_ridge_proba(K,y,Kt); assert p2.shape==(10,)
    from qkernelaudit import ops_replay
    r=ops_replay.replay(X[:25],y[:25],X[25:],y[25:],batch_size=5); assert r["n_stream"]>0

def test_main(tmp_path, monkeypatch):
    def fw():
        rng=np.random.default_rng(0); n=100
        df=pd.DataFrame({f"f{i}":rng.normal(size=n) for i in range(13)}); df["y"]=(df.f0>0).astype(int); df["cohort"]="w"; return df
    def fb():
        rng=np.random.default_rng(1); n=120
        df=pd.DataFrame({f"f{i}":rng.normal(size=n) for i in range(4)}); df["y"]=(df.f0>0).astype(int); df["cohort"]="b"; return df
    monkeypatch.setattr(data,"load_wine",fw); monkeypatch.setattr(data,"load_banknote",fb)
    out,figs=tmp_path/"r.json",tmp_path/"f"; run.main(["--out",str(out),"--figs",str(figs)])
    assert "TRL5" in json.load(open(out))["trl_claim"]
