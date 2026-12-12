"""UCI Acute Inflammations (primary) + UCI Heart (external triage ranking)."""
from __future__ import annotations
import io, zipfile, urllib.request
import numpy as np, pandas as pd

UA={"User-Agent":"DiagTriage/0.1"}
ACUTE_URL="https://archive.ics.uci.edu/static/public/184/acute+inflammations.zip"
HEART_URL="https://archive.ics.uci.edu/static/public/45/heart+disease.zip"

def _get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
        return r.read()

def load_acute():
    z=zipfile.ZipFile(io.BytesIO(_get(ACUTE_URL)))
    # diagnosis.data is UTF-16 / comma decimal
    raw=z.read("diagnosis.data")
    try:
        text=raw.decode("utf-16")
    except Exception:
        text=raw.decode("utf-8", errors="replace")
    rows=[]
    for line in text.strip().splitlines():
        parts=[p.strip() for p in line.split("\t")]
        if len(parts)<8: continue
        # temp uses comma decimal
        temp=float(parts[0].replace(",", "."))
        bools=[1 if p.lower().startswith("yes") else 0 for p in parts[1:6]]
        # two decision labels: inflammation of urinary bladder, nephritis
        y_blad=1 if parts[6].lower().startswith("yes") else 0
        y_neph=1 if parts[7].lower().startswith("yes") else 0
        rows.append([temp, *bools, y_blad, y_neph])
    df=pd.DataFrame(rows, columns=["temp","nausea","lumbar","urine_pushing","micturition_pains","burning","y_bladder","y_nephritis"])
    # triage label: any disease vs none; ranking score uses nephritis as higher acuity
    df["y"]=(df["y_bladder"]|df["y_nephritis"]).astype(int)
    df["acuity"]=df["y_bladder"]+2*df["y_nephritis"]
    df["cohort"]="uci_acute"
    return df

def load_heart():
    z=zipfile.ZipFile(io.BytesIO(_get(HEART_URL)))
    text=z.read("processed.cleveland.data").decode("utf-8", errors="replace")
    cols=["age","sex","cp","trestbps","chol","fbs","restecg","thalach","exang","oldpeak","slope","ca","thal","num"]
    df=pd.read_csv(io.StringIO(text), header=None, names=cols, na_values="?")
    df=df.dropna().reset_index(drop=True)
    df["y"]=(df["num"]>0).astype(int)
    df["acuity"]=df["num"].clip(0,3)
    df["cohort"]="uci_heart"
    return df
