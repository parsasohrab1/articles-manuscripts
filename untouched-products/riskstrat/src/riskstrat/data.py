"""UCI Diabetes 130-US hospitals (full CSV) + UCI Heart as second real clinical table."""
from __future__ import annotations
import io, zipfile, urllib.request
import numpy as np, pandas as pd

UA={"User-Agent":"RiskStrat/0.1"}
D130="https://archive.ics.uci.edu/static/public/296/diabetes+130-us+hospitals+for+years+1999-2008.zip"
HEART="https://archive.ics.uci.edu/static/public/45/heart+disease.zip"

def _get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180) as r:
        return r.read()

def load_diabetes130(max_rows: int | None = None) -> pd.DataFrame:
    z=zipfile.ZipFile(io.BytesIO(_get(D130)))
    df=pd.read_csv(io.BytesIO(z.read("diabetic_data.csv")), na_values="?")
    # Outcome distinct from readmitcal's readmission framing: high-acuity inpatient risk proxy =
    # emergency admission OR time_in_hospital >= 8 (extended stay risk strata), not 30-day readmit label.
    df["y"] = ((df["admission_type_id"] == 1) | (df["time_in_hospital"] >= 8)).astype(int)
    # temporal unit: patient_nbr first encounter ordering by encounter_id
    df = df.sort_values("encounter_id").drop_duplicates("patient_nbr", keep="first")
    num_cols = ["time_in_hospital","num_lab_procedures","num_procedures","num_medications","number_outpatient","number_emergency","number_inpatient","number_diagnoses"]
    for c in num_cols:
        df[c]=pd.to_numeric(df[c], errors="coerce")
    df=df.dropna(subset=num_cols+["y"]).reset_index(drop=True)
    if max_rows:
        df=df.iloc[:max_rows].copy()
    df["cohort"]="uci_diabetes130"
    return df

def load_heart():
    z=zipfile.ZipFile(io.BytesIO(_get(HEART)))
    text=z.read("processed.cleveland.data").decode("utf-8", errors="replace")
    cols=["age","sex","cp","trestbps","chol","fbs","restecg","thalach","exang","oldpeak","slope","ca","thal","num"]
    df=pd.read_csv(io.StringIO(text), header=None, names=cols, na_values="?")
    df=df.dropna().reset_index(drop=True)
    df["y"]=(df["num"]>0).astype(int)
    df["cohort"]="uci_heart"
    return df

FEATS=["time_in_hospital","num_lab_procedures","num_procedures","num_medications","number_outpatient","number_emergency","number_inpatient","number_diagnoses"]

def provenance() -> dict:
    return {
        "diabetes130": {
            "name": "UCI Diabetes 130-US hospitals for years 1999-2008",
            "url": D130,
            "licence": "CC BY 4.0 (UCI ML Repository)",
            "accessed": "2026-12-17",
        },
        "heart": {
            "name": "UCI Heart Disease (Cleveland processed)",
            "url": HEART,
            "licence": "CC BY 4.0 (UCI ML Repository)",
            "accessed": "2026-12-17",
        },
    }
