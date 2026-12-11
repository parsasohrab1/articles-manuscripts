from pathlib import Path
from docx import Document

paths = [
    Path("ipind-upload") / "برای-ثبت" / "IPIND-JMADE-manuscript.docx",
    Path("ipind-upload") / "برای-ثبت" / "abstract.docx",
    Path("ipind-upload") / "برای-ثبت" / "cover-letter.docx",
    Path("ipind-upload") / "برای-ثبت" / "declaration.docx",
]
old_new = [
    (
        "It does not discuss clinical probability calibration, hospital tabular data, or any other subject.",
        "It is restricted to nanocarrier design informatics on public lipid data and MD readiness checks.",
    ),
    (
        "It is not a clinical-calibration paper.",
        "It is not a clinical informatics paper.",
    ),
    (
        "while the uploaded body discussed clinical probability calibration on tabular medical data.",
        "while the uploaded body belonged to a different clinical-informatics manuscript.",
    ),
    (
        "while the uploaded body discussed clinical probability calibration",
        "while the uploaded body belonged to a different clinical-informatics manuscript",
    ),
]
for p in paths:
    if not p.exists():
        print("missing", p)
        continue
    doc = Document(str(p))
    changed = 0
    for para in doc.paragraphs:
        t = para.text
        nt = t
        for a, b in old_new:
            if a in nt:
                nt = nt.replace(a, b)
        if nt != t:
            if para.runs:
                para.runs[0].text = nt
                for r in para.runs[1:]:
                    r.text = ""
            else:
                para.add_run(nt)
            changed += 1
    doc.save(str(p))
    print(p.name, "changed_paras", changed)
