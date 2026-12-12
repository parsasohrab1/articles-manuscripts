"""Full UCI Wine (primary) + Banknote Authentication (external)."""
from __future__ import annotations
import io, zipfile, urllib.request
import numpy as np, pandas as pd
UA={"User-Agent":"QKernelAudit/0.1"}
WINE="https://archive.ics.uci.edu/static/public/109/wine.zip"
BANK="https://archive.ics.uci.edu/static/public/267/banknote+authentication.zip"

def _get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
        return r.read()

def load_wine():
    z=zipfile.ZipFile(io.BytesIO(_get(WINE)))
    text=z.read("wine.data").decode()
    cols=["y"]+[f"f{i}" for i in range(13)]
    df=pd.read_csv(io.StringIO(text), header=None, names=cols)
    # binary: class 1 vs rest for kernel audit stability
    df["y"]=(df["y"]==1).astype(int)
    df["cohort"]="uci_wine"
    return df

def load_banknote():
    z=zipfile.ZipFile(io.BytesIO(_get(BANK)))
    # single txt file
    name=[n for n in z.namelist() if n.endswith('.txt')][0]
    text=z.read(name).decode()
    df=pd.read_csv(io.StringIO(text), header=None, names=["f0","f1","f2","f3","y"])
    df["y"]=df["y"].astype(int)
    df["cohort"]="uci_banknote"
    return df
