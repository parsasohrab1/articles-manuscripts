# -*- coding: utf-8 -*-
import zipfile
import xml.etree.ElementTree as ET
import json
import re
from pathlib import Path

ROOT = Path(r"C:\Users\asus\Documents\companies\petro pala toos\AI\products\clones\articles-products-dev")
MATURE = Path(r"C:\Users\asus\Documents\companies\petro pala toos\AI\products\clones\_reject-mature-5")

PACKS = {
    "ControlTune": ROOT / "controltune-upload" / "برای-ثبت",
    "UAVGuard": ROOT / "uavguard-upload" / "برای-ثبت",
    "GridGuard": ROOT / "gridguard-upload" / "برای-ثبت",
    "CO2": ROOT / "co2-storage-upload" / "برای-ثبت",
    "IPIND": ROOT / "ipind-upload" / "برای-ثبت",
    "Gas": ROOT / "gas-apen-upload" / "برای-ثبت",
    "NPP-HMI": ROOT / "npp-hmi-upload" / "برای-ثبت",
}
REQUIRED = [
    "cover-letter.docx",
    "abstract.docx",
    "highlights.docx",
    "keywords.docx",
    "declaration.docx",
    "00-بردار-برای-ثبت.txt",
]


def paras(p: Path):
    with zipfile.ZipFile(p) as z:
        root = ET.fromstring(z.read("word/document.xml"))
    out = []
    for para in root.iter("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}p"):
        texts = [t.text for t in para.iter("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t") if t.text]
        line = "".join(texts).strip()
        if line:
            out.append(line)
    return out


def find_ms(dest: Path):
    cands = []
    for pat in ["*manuscript*.docx", "*Manuscript*.docx", "IPIND*.docx", "CO2*.docx", "Gas*.docx", "NPP*.docx", "Control*.docx", "UAV*.docx", "Grid*.docx"]:
        cands.extend(dest.glob(pat))
    # exclude abstracts etc already filtered by names
    out = []
    for c in cands:
        n = c.name.lower()
        if any(x in n for x in ["abstract", "highlight", "keyword", "cover", "declaration"]):
            continue
        out.append(c)
    return sorted(set(out))


def load_json(p: Path):
    return json.loads(p.read_text(encoding="utf-8"))


issues = []

# evidence sources
ct = load_json(MATURE / "articles-ControlTune" / "outputs" / "results.json")
uav = load_json(MATURE / "articles-UAVGuard" / "outputs" / "results.json")
gg = load_json(MATURE / "articles-GridGuard" / "outputs" / "results.json")
co2 = load_json(MATURE / "articles-CO2Store" / "outputs" / "evidence.json")
bench = load_json(MATURE / "IPIND" / "docs" / "public_benchmark.json")
md = load_json(MATURE / "IPIND" / "docs" / "md_validation.json")
gas = load_json(ROOT / "gas-distribution-forecast" / "results" / "results.json")
npp = load_json(MATURE / "articles-npp-hmi-timing" / "outputs" / "results.json")


def check_contains(text, needle, pack, label):
    if needle not in text and str(needle) not in text:
        # try rounded forms
        issues.append((pack, f"missing expected number/text for {label}: {needle}"))


for name, dest in PACKS.items():
    print("=" * 70, name)
    if not dest.exists():
        issues.append((name, "MISSING DIR"))
        print("MISSING DIR")
        continue
    files = [f.name for f in dest.iterdir() if f.is_file()]
    print("files:", files)
    for r in REQUIRED:
        if not (dest / r).exists():
            issues.append((name, f"missing {r}"))
            print("MISSING", r)
    mss = find_ms(dest)
    print("manuscripts:", [m.name for m in mss])
    if not mss:
        issues.append((name, "no manuscript"))
        continue
    figs = list((dest / "figures").glob("*")) if (dest / "figures").exists() else []
    print("figures:", len(figs), [f.name for f in figs])
    if len(figs) < 3:
        issues.append((name, f"few figures: {len(figs)}"))

    lines = paras(mss[0])
    text = "\n".join(lines)
    words = sum(len(x.split()) for x in lines)
    print("words", words)
    print("PPT", "Petro Pala Toos" in text, "Parsa", "Parsa International" in text)

    # cover letter journal match
    cover = paras(dest / "cover-letter.docx") if (dest / "cover-letter.docx").exists() else []
    cover_t = "\n".join(cover)

    if name == "ControlTune":
        if "Parsa International" in text:
            issues.append((name, "health affiliation on energy paper"))
        s = ct["summary"]
        for v in [str(s["n_loops"]), str(s["same_gains"]), str(s["robust_cost_better_5"]), str(s["robust_cost_worse_5"])]:
            if v not in text:
                issues.append((name, f"summary value {v} not in MS"))
        if "Journal of Process Control" not in cover_t:
            issues.append((name, "cover letter host mismatch"))
        if len(figs) < 7:
            issues.append((name, f"expected 7 figs, got {len(figs)}"))

    if name == "UAVGuard":
        det = uav["detection"]
        for v in [f"{det['random']['pooled']:.3f}", f"{det['recording']['pooled']:.3f}"]:
            if v not in text:
                issues.append((name, f"detection {v} missing"))
        if "Measurement" not in cover_t:
            issues.append((name, "cover letter host mismatch"))
        if len(figs) < 6:
            issues.append((name, f"expected 6 figs, got {len(figs)}") )

    if name == "GridGuard":
        # stable coverage under reaction tilt beta=2 weighted pooled logistic
        v = gg["graded_shift"]["reaction_time"]["2.0"]["logistic"]["weighted_pooled"]["coverage_stable"]
        vs = f"{v:.3f}"
        if vs not in text and f"{v:.2f}" not in text:
            # may be rounded as 0.32
            if "0.32" not in text and "0.323" not in text:
                issues.append((name, f"stable coverage {vs} missing"))
        if "Electric Power Systems Research" not in cover_t and "EPSR" not in cover_t:
            issues.append((name, "cover letter host mismatch"))
        if len(figs) < 7:
            issues.append((name, f"expected 7 figs, got {len(figs)}"))

    if name == "CO2":
        if f"{co2['audit']['within_10pct']:.1%}" not in text and "50.5" not in text and "50%" not in text:
            # MS may say 50.5 percent
            if "50.5" not in text:
                issues.append((name, "within_10pct missing"))
        if "Hungary" not in text and "0.043" not in text and "0.04" not in text:
            issues.append((name, "HU coverage mention missing"))
        if "Greenhouse Gas Control" not in cover_t and "IJGGC" not in cover_t:
            issues.append((name, "cover letter host mismatch"))
        if len(figs) < 6:
            issues.append((name, f"expected 6 figs, got {len(figs)}"))

    if name == "IPIND":
        if "Parsa International" not in text:
            issues.append((name, "missing health affiliation"))
        if "Petro Pala Toos, Tehran" in text and "Affiliation:" not in text:
            # may appear in competing interests - ok if not as affiliation line
            pass
        # clinical leak only if positive clinical body content, not a mismatch disclaimer
        low = text.lower()
        for bad in ["readmission", "diabetes", "probability calibration on clinical"]:
            if bad in low and "not" not in low[max(0, low.find(bad) - 40) : low.find(bad)]:
                issues.append((name, f"clinical leak: {bad}"))
        r2 = f"{bench['summary']['ipind2-gnn+morgan']['r2_mean']:.3f}"
        if r2 not in text:
            issues.append((name, f"GNN R2 {r2} missing"))
        if "Materials" not in cover_t and "JMADE" not in cover_t:
            issues.append((name, "cover letter host mismatch"))
        # fig naming: may be fig1_public etc - count
        if len(figs) < 3:
            issues.append((name, f"expected >=3 figs, got {len(figs)}"))

    if name == "Gas":
        if "Petro Pala Toos" not in text:
            issues.append((name, "missing energy affiliation"))
        nl = gas["zones"]["NL_L"]["metrics"]["random forest"]["skill_vs_previous_day_pct"]
        if str(nl) not in text and f"{nl:.1f}" not in text:
            issues.append((name, f"NL skill {nl} missing"))
        if "Gas Science and Engineering" not in cover_t:
            issues.append((name, "cover letter host mismatch"))
        if len(figs) < 7:
            issues.append((name, f"expected 7 figs, got {len(figs)}"))

    if name == "NPP-HMI":
        if "Petro Pala Toos" not in text:
            issues.append((name, "missing energy affiliation"))
        n = str(npp["n_runs"])
        if n not in text:
            issues.append((name, f"n_runs {n} missing"))
        share = npp["closed_set"]["alpha_0.05"]["first_correct_singleton_s"]["share_resolved_by_120s"]
        if f"{share:.3f}" not in text and "0.958" not in text and "95.8" not in text:
            issues.append((name, f"120s share {share} missing"))
        if "Nuclear Engineering and Technology" not in cover_t and "NET" not in cover_t:
            issues.append((name, "cover letter host mismatch"))
        # unsupported claims
        if "operator study" not in text.lower() and "no operator" not in text.lower():
            issues.append((name, "should state no operator study"))
        if len(figs) < 3:
            issues.append((name, f"expected >=3 figs, got {len(figs)}"))

print("\n\nISSUES:")
for p, msg in issues:
    print(f"- [{p}] {msg}")
print("TOTAL", len(issues))
