from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA_RAW = ROOT / "data" / "raw"
DATA_PROC = ROOT / "data" / "processed"
RESULTS = ROOT / "results"
FIGURES = ROOT / "figures"

# Known-good NWIS sites (probed for multi-parameter DV availability)
SITES_PRIMARY = ["14211720", "01651800", "07374000"]
SITES_EXTERNAL = ["09380000"]

PARAMETERS = {
    "00010": "temp_c",
    "00300": "dissolved_oxygen_mg_l",
    "00095": "specific_conductance_uS_cm",
    "63680": "turbidity_fnu",
}

START_DATE = "2019-01-01"
END_DATE = "2024-12-31"
USGS_DV_URL = "https://waterservices.usgs.gov/nwis/dv/"

ROLLING_DAYS = 14
DRIFT_WINDOW = 30
TEMPORAL_TEST_FRAC = 0.2
ISOLATION_CONTAMINATION = 0.02
Z_DRIFT_THRESHOLD = 3.5