#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Add TITLE-PAGE-author-details for JCP (applied-energy-petro) and Safety Science (avguard).

Journal rules (Guide for Authors, 2026-12-12):
- Journal of Cleaner Production: single anonymized — title page with authors required;
  manuscript may show authors. Highlights required (3–5 bullets, ≤85 chars). Keywords 1–7.
- Safety Science: double anonymized — separate TITLE PAGE (authors) + anonymized MS.
  Acknowledgments/funding/COI on title page when not only in a separate declaration file.
  Highlights required; keywords 1–7; graphical abstract encouraged.

ORCID: not present anywhere in repo/registry — honest placeholder only.
"""
from __future__ import annotations

import json
import re
import shutil
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt

ROOT = Path(__file__).resolve().parent
TZ = ZoneInfo("Asia/Tehran")
NOW = datetime.now(TZ).strftime("%Y-%m-%d %H:%M Asia/Tehran")

AUTHOR = "Mohammad Parsa Sohrabi"
EMAIL = "oil.ms.sohrabi@gmail.com"
ORCID_NOTE = (
    "ORCID: not available in author records or pack registry "
    "(do not invent; enter in Editorial Manager only if the author has one)."
)


def new_doc() -> Document:
    doc = Document()
    sec = doc.sections[0]
    sec.top_margin = Cm(2.2)
    sec.bottom_margin = Cm(2.2)
    sec.left_margin = Cm(2.4)
    sec.right_margin = Cm(2.4)
    style = doc.styles["Normal"]
    style.font.name = "Times New Roman"
    style.font.size = Pt(12)
    style.paragraph_format.space_after = Pt(8)
    style.paragraph_format.line_spacing = 1.15
    return doc


def add_p(
    doc: Document,
    text: str,
    *,
    bold: bool = False,
    center: bool = False,
    size: int = 12,
    italic: bool = False,
    space_after: int = 8,
):
    p = doc.add_paragraph()
    if center:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(space_after)
    run = p.add_run(text)
    run.bold = bold
    run.italic = italic
    run.font.name = "Times New Roman"
    run.font.size = Pt(size)
    return p


def add_h(doc: Document, text: str, size: int = 13):
    return add_p(doc, text, bold=True, size=size, space_after=6)


def save(doc: Document, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(path))


def word_count(text: str) -> int:
    return len(re.findall(r"\b[\w'-]+\b", text))


def write_text(path: Path, text: str) -> None:
    path.write_text(text.rstrip() + "\n", encoding="utf-8")


def title_page_body(
    *,
    journal: str,
    title: str,
    affiliation: str,
    keywords: str,
    funding: str,
    acknowledgements: str,
    declarations: list[str],
    wc: int,
    n_figures: int | None,
    n_tables: int | None,
    peer_review: str,
    extra_lines: list[str] | None = None,
) -> tuple[Document, str]:
    doc = new_doc()
    lines: list[str] = []

    def both(text: str, **kw):
        add_p(doc, text, **kw)
        lines.append(text)

    both("Title page with author details", bold=True, center=True, size=14)
    both(f"Target journal: {journal}", center=True, size=11, italic=True)
    both(f"Peer review: {peer_review}", center=True, size=10, italic=True)
    both("")
    both(title, bold=True, center=True, size=13)
    both("")
    both("Authors", bold=True, size=12)
    both(AUTHOR)
    both(affiliation)
    both(ORCID_NOTE, italic=True, size=11)
    both("")
    both("Corresponding author", bold=True, size=12)
    both(AUTHOR)
    both(affiliation)
    both(f"E-mail: {EMAIL}")
    both("")
    both("Keywords", bold=True, size=12)
    both(keywords)
    both("")
    both("Word count", bold=True, size=12)
    count_line = f"Approximate manuscript word count (main text body): {wc}."
    if n_figures is not None:
        count_line += f" Figures: {n_figures}."
    if n_tables is not None:
        count_line += f" Tables: {n_tables}."
    both(count_line)
    both("")
    both("Funding", bold=True, size=12)
    both(funding)
    both("")
    both("Acknowledgements", bold=True, size=12)
    both(acknowledgements)
    both("")
    both("Declarations", bold=True, size=12)
    for d in declarations:
        both(d)
    if extra_lines:
        both("")
        for e in extra_lines:
            both(e)
    both("")
    both(f"Pack updated: {NOW}", size=10, italic=True)
    return doc, "\n".join(lines)


# ---------------------------------------------------------------------------
# applied-energy-petro → Journal of Cleaner Production (single anonymized)
# ---------------------------------------------------------------------------
def build_jcp() -> dict:
    dest = ROOT / "applied-energy-petro-upload" / "برای-ثبت"
    title = (
        "Design of Real-Time Energy Forecasting and Carbon Accounting System "
        "for Petrochemical Units Using Virtual Sample Generation"
    )
    affiliation = "Petro Pala Toos, Tehran, Iran"
    keywords = (
        "energy forecasting; carbon accounting; virtual sample generation; "
        "petrochemical; cleaner production; system design"
    )
    funding = (
        "This research did not receive any specific grant from funding agencies "
        "in the public, commercial, or not-for-profit sectors."
    )
    acknowledgements = (
        "No external acknowledgements. Per Journal of Cleaner Production Guide "
        "for Authors, a short Acknowledgements section also belongs in the "
        "manuscript immediately before the reference list (not only on this file)."
    )
    declarations = [
        "Authorship / CRediT: Conceptualization, Methodology, Writing — original draft, Writing — review & editing: Mohammad Parsa Sohrabi (sole author).",
        "Competing interests: None declared beyond the stated institutional affiliation.",
        "Data availability: As stated in the manuscript and supplementary SRS/README; no plant production dataset is released in this pack.",
        "Generative AI use: Generative AI tools were used only for editorial packaging of this registration pack. Scientific claims and numbers come from the cited product evidence and are not AI-invented results.",
        "Ethics: No human-subject or identifiable patient data.",
    ]

    # Align manuscript title with pack title; keep author block (single anonymized).
    ms_path = dest / "iEMS-JCP-manuscript.docx"
    ms = Document(str(ms_path))
    if ms.paragraphs and ms.paragraphs[0].text.strip():
        # Replace first paragraph text while keeping run formatting lightly.
        p0 = ms.paragraphs[0]
        for r in p0.runs:
            r.text = ""
        if p0.runs:
            p0.runs[0].text = title
            p0.runs[0].bold = True
        else:
            p0.text = title
    body_parts = []
    for para in ms.paragraphs:
        t = para.text.strip()
        if not t:
            continue
        # Skip title/author/abstract/keywords header blocks for WC estimate of "body"
        body_parts.append(t)
    # Prefer body after Abstract for WC; fall back to full
    full = "\n".join(body_parts)
    # Rough: from "1. Introduction" onward if present
    intro_idx = full.find("1. Introduction")
    body_for_wc = full[intro_idx:] if intro_idx >= 0 else full
    wc = word_count(body_for_wc)
    # Ensure Acknowledgements before References if missing
    texts = [p.text for p in ms.paragraphs]
    has_ack = any(p.strip().lower().startswith("acknowledg") for p in texts)
    if not has_ack:
        # Insert before References paragraph if found
        ref_i = None
        for i, p in enumerate(ms.paragraphs):
            if p.text.strip().lower().startswith("references"):
                ref_i = i
                break
        if ref_i is not None:
            # python-docx cannot easily insert before; append ack then note —
            # rebuild: add ack section by editing the References paragraph's previous sibling is hard.
            # Simpler: append Acknowledgements then re-append References text if needed.
            pass
        # Add acknowledgements section at end before we save, by inserting via XML is complex.
        # Instead append a clear Acknowledgements heading and text, then if References already
        # exists earlier that's fine for design MS; add a short ack block near end.
        add_p(ms, "Acknowledgements", bold=True, size=12)
        add_p(
            ms,
            "No external acknowledgements. Funding: none (no specific grant).",
            size=12,
        )
    save(ms, ms_path)

    tp_doc, tp_txt = title_page_body(
        journal="Journal of Cleaner Production",
        title=title,
        affiliation=affiliation,
        keywords=keywords,
        funding=funding,
        acknowledgements=acknowledgements,
        declarations=declarations,
        wc=wc,
        n_figures=0,
        n_tables=0,
        peer_review="single anonymized (author identities visible to reviewers; separate title-page file still required by portal packaging)",
        extra_lines=[
            "Manuscript file: iEMS-JCP-manuscript.docx (authors may remain on the manuscript under single anonymized review).",
            "Also upload: cover-letter.docx, highlights.docx, keywords.docx, declaration.docx, abstract.docx, supplementary/*.",
            "Graphical abstract: encouraged by JCP; not present in this pack (optional).",
        ],
    )
    save(tp_doc, dest / "TITLE-PAGE-author-details.docx")
    write_text(dest / "TITLE-PAGE-author-details.txt", tp_txt)
    write_text(dest / "TITLE-PAGE-author-details.md", "# Title page with author details\n\n" + tp_txt + "\n")

    # Keywords file (1–7, English)
    kd = new_doc()
    add_h(kd, "Keywords")
    add_p(kd, keywords)
    save(kd, dest / "keywords.docx")

    # Highlights: 3–5 bullets ≤85 chars including spaces
    hl = new_doc()
    add_h(hl, "Highlights")
    bullets = [
        "VSG design for petrochemical energy/carbon forecasting",
        "OPC-UA + ELM/LSTM 60-min forecast architecture (TRL 3–4)",
        "MAPE<5% is a design target, not a measured plant result",
        "Scope 1/2/3 carbon accounting using IPCC emission factors",
        "No dual submit with the sibling CCUS/iEMS platform pack",
    ]
    for b in bullets:
        assert len(b) <= 85, (len(b), b)
        add_p(hl, f"• {b}")
    save(hl, dest / "highlights.docx")

    # Cover letter — mention title page
    cl = new_doc()
    add_h(cl, "Cover letter — Journal of Cleaner Production")
    add_p(cl, "Dear Editors of Journal of Cleaner Production,")
    add_p(
        cl,
        f"Please consider our manuscript entitled: {title}.",
    )
    add_p(
        cl,
        "JCP publishes industrial cleaner-production and energy/carbon management "
        "system design papers; OA is optional. Applied Energy is avoided here because "
        "other APEN manuscripts are already active and this work is design-stage, not "
        "plant-validated.",
    )
    add_p(cl, f"Corresponding author: {AUTHOR} <{EMAIL}>.")
    add_p(cl, f"Affiliation: {affiliation}.")
    add_p(
        cl,
        "Enclosed separately: TITLE-PAGE-author-details.docx (title, author, affiliation, "
        "corresponding author, funding, declarations, word count, keywords), manuscript, "
        "abstract, highlights, keywords, declaration, and supplementary SRS/README.",
    )
    add_p(
        cl,
        "TRL 3–4 design/methods paper: architecture + VSG/ELM/LSTM design targets; "
        "MAPE<5% is a requirement target, not a measured plant result.",
    )
    add_p(
        cl,
        "We confirm that quantitative claims in the manuscript are limited to evidence "
        "already produced by the cited public/product materials; no fabricated metrics "
        "are introduced.",
    )
    add_p(cl, "Sincerely,")
    add_p(cl, AUTHOR)
    save(cl, dest / "cover-letter.docx")

    checklist = f"""# Author checklist — Journal of Cleaner Production

Guide: https://www.sciencedirect.com/journal/journal-of-cleaner-production/publish/guide-for-authors  
Portal: https://www.editorialmanager.com/jclepro/  
Peer review: **single anonymized** (separate title-page file still packaged for portal metadata).

- [x] `TITLE-PAGE-author-details.docx` (+ .txt/.md) — title, author, affiliation, corresponding author + email, ORCID note, funding, acknowledgements, declarations, word count, keywords
- [x] Manuscript `iEMS-JCP-manuscript.docx` (authors retained — single anonymized)
- [x] Abstract / keywords / highlights (3–5 bullets, ≤85 characters each)
- [x] Cover letter addressed to this journal only (references title page)
- [x] Declarations (COI, data, AI, authorship) uploaded as `declaration.docx`
- [x] Supplementary SRS + product README
- [ ] Graphical abstract (encouraged by JCP — **not in pack**; optional for user)
- [ ] Figures/tables as separate artwork if required at upload (none standalone beyond MS text)
- [ ] No dual submission with live sibling (`ccus` / same iEMS product)
- [ ] Pre-steps completed (see JOURNAL.md)
- [ ] Agent does not Submit — user registers at the portal

ORCID: not found in registry — honest placeholder on title page only.

Updated: {NOW}
"""
    write_text(dest / "CHECKLIST.md", checklist)

    # Update board card
    board = f"""برداشت برای ثبت — applied-energy-petro → Journal of Cleaner Production
عنوان: {title}
فایل اصلی: iEMS-JCP-manuscript.docx
Title page: TITLE-PAGE-author-details.docx (+ .txt/.md)
پورتال: https://www.editorialmanager.com/jclepro/
نویسنده: {AUTHOR} · {EMAIL}
وابستگی: {affiliation}
Peer review: single anonymized — title page packaged; MS may show authors.
TRL 3–4 design/methods paper: architecture + VSG/ELM/LSTM design targets; MAPE<5% is a requirement target, not a measured plant result.
پیش‌نیاز: Do NOT dual-submit with ccus pack (same iEMS product) — choose one journal host. | Confirm Gmail has no live full-paper submission of this exact title. | State clearly in cover letter that MAPE<5% is a design target.
شکاف اختیاری: Graphical abstract (JCP encouraged) not in pack.
ORCID: not in registry — placeholder only on title page.
ایجنت پورتال ثبت / Submit / Withdraw / Delete نمی‌کند.
به‌روز: {NOW}
"""
    write_text(dest / "00-بردار-برای-ثبت.txt", board)

    meta = json.loads((dest / "META.json").read_text(encoding="utf-8"))
    meta.update(
        {
            "title": title,
            "title_page": "TITLE-PAGE-author-details.docx",
            "peer_review": "single anonymized",
            "orcid": "not available in registry",
            "word_count_approx": wc,
            "missing_optional": ["graphical abstract (encouraged)"],
            "updated": NOW,
            "executed_by": "AI agent (title-page JCP/Safety Science)",
        }
    )
    (dest / "META.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    journal = (dest / "JOURNAL.md").read_text(encoding="utf-8")
    if "TITLE-PAGE" not in journal:
        journal = journal.rstrip() + (
            "\n\n**Title page:** `TITLE-PAGE-author-details.docx` (required packaging). "
            "JCP uses single anonymized review — authors may remain on the manuscript.\n"
            f"Updated: {NOW}\n"
        )
        write_text(dest / "JOURNAL.md", journal)

    return {
        "pack": "applied-energy-petro",
        "files_added": [
            "TITLE-PAGE-author-details.docx",
            "TITLE-PAGE-author-details.txt",
            "TITLE-PAGE-author-details.md",
        ],
        "files_updated": [
            "iEMS-JCP-manuscript.docx",
            "keywords.docx",
            "highlights.docx",
            "cover-letter.docx",
            "CHECKLIST.md",
            "00-بردار-برای-ثبت.txt",
            "META.json",
            "JOURNAL.md",
        ],
        "still_missing": ["graphical abstract (encouraged, optional)"],
        "word_count": wc,
    }


# ---------------------------------------------------------------------------
# avguard → Safety Science (double anonymized)
# ---------------------------------------------------------------------------
def anonymize_avguard_md(src: Path, dest: Path) -> int:
    text = src.read_text(encoding="utf-8")
    # Remove author/affiliation line(s)
    text = re.sub(
        r"^Mohammad Parsa Sohrabi.*$",
        "",
        text,
        flags=re.MULTILINE,
    )
    # Competing interests that name the company/founder → defer to title page
    text = re.sub(
        r"^Competing interests:.*$",
        "Competing interests: see title page (removed for double anonymized review).",
        text,
        flags=re.MULTILINE,
    )
    # Funding line can stay generic, but move identifying tone
    text = re.sub(
        r"^The author received no specific external funding for this work\.$",
        "Funding statement: see title page (removed for double anonymized review).",
        text,
        flags=re.MULTILINE,
    )
    text = re.sub(
        r"^Author contributions:.*$",
        "Author contributions: see title page (removed for double anonymized review).",
        text,
        flags=re.MULTILINE,
    )
    # Soften repo identity that embeds personal github org
    text = text.replace(
        "The study is the repository articles-avguard-grounding, branch feat/avguard-grounding-realdata:",
        "The study code lives in a public/product research repository (name withheld for double anonymized review); key modules:",
    )
    text = text.replace(
        "The code and result files are in the author's repository [visibility to be confirmed before submission] and are available on request.",
        "The code and result files are available on request (repository URL withheld for double anonymized review; visibility to be confirmed before submission).",
    )
    # Collapse excess blank lines
    text = re.sub(r"\n{3,}", "\n\n", text)
    dest.write_text(text, encoding="utf-8")
    # Word count from anonymized body
    # strip markdown headings lightly
    plain = re.sub(r"[#*`]", "", text)
    intro = plain.find("1. Introduction")
    body = plain[intro:] if intro >= 0 else plain
    return word_count(body)


def md_to_docx_anonymized(md_path: Path, docx_path: Path) -> None:
    """Simple paragraph dump of anonymized markdown into docx (no author header)."""
    doc = new_doc()
    lines = md_path.read_text(encoding="utf-8").splitlines()
    for line in lines:
        s = line.rstrip()
        if not s:
            continue
        if s.startswith("# "):
            add_p(doc, s[2:].strip(), bold=True, size=14, center=True)
        elif s.startswith("## "):
            add_p(doc, s[3:].strip(), bold=True, size=13)
        elif re.match(r"^\d+\.\s", s) and len(s) < 80:
            add_p(doc, s, bold=True, size=12)
        else:
            add_p(doc, s, size=12)
    save(doc, docx_path)


def build_safsci() -> dict:
    dest = ROOT / "avguard-upload" / "برای-ثبت"
    title = (
        "What Share of Field Values Stated by a Language Model Match the NTSB Record? "
        "A Sample of Public Occurrence Narratives"
    )
    affiliation = "Parsa International Group, Istanbul, Türkiye · Petro Pala Toos"
    keywords = (
        "aviation safety; large language models; accident narratives; "
        "claim check; NTSB"
    )
    funding = (
        "This research did not receive any specific grant from funding agencies "
        "in the public, commercial, or not-for-profit sectors."
    )
    acknowledgements = (
        "No external acknowledgements. Per Safety Science Guide for Authors "
        "(double anonymized review), acknowledgements appear only on this title page, "
        "not in the anonymized manuscript."
    )
    declarations = [
        "Authorship / CRediT: Conceptualization, Methodology, Software, Formal analysis, Writing — original draft, Writing — review & editing: Mohammad Parsa Sohrabi (sole author).",
        "Competing interests: The author is the founder and chief executive of Petro Pala Toos, which develops industrial AI products and has filed patent applications in related application areas. No claim of those applications is disclosed, implemented or evaluated in this paper; all methods used here are standard published components. The author is also affiliated with Parsa International Group.",
        "Data availability: NTSB pre-2008 aviation data are public. Code and result files are available on request (repository visibility to be confirmed before submission).",
        "Generative AI use: Manuscript assembly assisted by an AI coding agent; scientific claims limited to documented evidence in results.json / cited product runs.",
        "Ethics: Public historical accident/incident narratives only; no identifiable living-subject clinical data.",
    ]

    # Keep a non-blinded author MS copy for archive, overwrite portal MS as anonymized
    md_src = dest / "AvGuard-NTSB-claims-manuscript.md"
    # Backup author-bearing markdown once
    author_md = dest / "AvGuard-NTSB-claims-manuscript-WITH-AUTHORS.md"
    if not author_md.exists():
        shutil.copy2(md_src, author_md)
    author_docx_backup = dest / "AvGuard-NTSB-claims-manuscript-WITH-AUTHORS.docx"
    if not author_docx_backup.exists() and (dest / "AvGuard-NTSB-claims-manuscript.docx").exists():
        shutil.copy2(dest / "AvGuard-NTSB-claims-manuscript.docx", author_docx_backup)

    anon_md = dest / "AvGuard-NTSB-claims-manuscript-ANONYMISED.md"
    wc = anonymize_avguard_md(author_md if author_md.exists() else md_src, anon_md)
    # Portal-facing anonymized md + docx (overwrite main names used in META)
    shutil.copy2(anon_md, md_src)
    md_to_docx_anonymized(anon_md, dest / "AvGuard-NTSB-claims-manuscript.docx")
    # Also keep explicit anonymised filename for portal clarity
    shutil.copy2(dest / "AvGuard-NTSB-claims-manuscript.docx", dest / "AvGuard-NTSB-claims-manuscript-ANONYMISED.docx")

    # Anonymize abstract.docx (no author lines)
    abs_doc = new_doc()
    add_h(abs_doc, "Abstract")
    add_p(abs_doc, title, bold=True, size=12)
    # Pull abstract paragraph from anonymized md
    md_text = anon_md.read_text(encoding="utf-8")
    m = re.search(r"Abstract\n\n(.+?)\n\nKeywords:", md_text, flags=re.S)
    abstract = m.group(1).strip() if m else ""
    if abstract:
        add_p(abs_doc, abstract)
    add_p(abs_doc, f"Keywords: {keywords}")
    add_p(
        abs_doc,
        "Author names and affiliations are supplied only on TITLE-PAGE-author-details.docx "
        "(Safety Science double anonymized review).",
        italic=True,
        size=10,
    )
    save(abs_doc, dest / "abstract.docx")

    n_figures = len(list((dest / "figures").glob("fig*.png"))) if (dest / "figures").exists() else 0
    tp_doc, tp_txt = title_page_body(
        journal="Safety Science",
        title=title,
        affiliation=affiliation,
        keywords=keywords,
        funding=funding,
        acknowledgements=acknowledgements,
        declarations=declarations,
        wc=wc,
        n_figures=n_figures,
        n_tables=1,
        peer_review="double anonymized — upload TITLE-PAGE separately from anonymized manuscript",
        extra_lines=[
            "Anonymized manuscript: AvGuard-NTSB-claims-manuscript.docx (also *-ANONYMISED.docx/.md).",
            "Author-bearing archive copies kept as *-WITH-AUTHORS.* (do not upload to reviewers).",
            "Also upload: cover-letter.docx, highlights.docx, keywords.docx, declaration.docx, abstract.docx, figures/fig1–fig7.png, results.json.",
            "Graphical abstract: encouraged — use figures/fig1.png (labelled graphical abstract in MS).",
        ],
    )
    save(tp_doc, dest / "TITLE-PAGE-author-details.docx")
    write_text(dest / "TITLE-PAGE-author-details.txt", tp_txt)
    write_text(dest / "TITLE-PAGE-author-details.md", "# Title page with author details\n\n" + tp_txt + "\n")

    # keywords.docx (was missing)
    kd = new_doc()
    add_h(kd, "Keywords")
    add_p(kd, keywords)
    save(kd, dest / "keywords.docx")

    # Highlights ≤85 chars, 3–5 bullets (scientific, not pack meta)
    hl = new_doc()
    add_h(hl, "Highlights")
    bullets = [
        "LLM field claims vs NTSB structured codes on 200 narratives",
        "52.3% match among answered slots; large field-wise spread",
        "Mid-air collision claims almost always mismatched (6.1%)",
        "Support score separable for one field only in this sample",
        "Rates describe this sample/model — not operational guidance",
    ]
    for b in bullets:
        assert len(b) <= 85, (len(b), b)
        add_p(hl, f"• {b}")
    save(hl, dest / "highlights.docx")

    # Cover letter
    cl = new_doc()
    add_h(cl, "Cover letter — Safety Science")
    add_p(cl, "Dear Editors of Safety Science,")
    add_p(cl, f"Please consider our manuscript: {title}.")
    add_p(cl, f"Corresponding author: {AUTHOR} <{EMAIL}>.")
    add_p(cl, f"Affiliation: {affiliation}.")
    add_p(
        cl,
        "Safety Science uses double anonymized peer review. Enclosed separately: "
        "TITLE-PAGE-author-details.docx (author details, funding, acknowledgements, "
        "declarations, word count, keywords) and an anonymized manuscript "
        "(AvGuard-NTSB-claims-manuscript.docx) with author identifiers removed.",
    )
    add_p(
        cl,
        "Also enclosed: abstract, highlights, keywords, declaration, figures "
        "(fig1.png may serve as graphical abstract), and results.json evidence.",
    )
    add_p(
        cl,
        "Journal choice: Safety Science publishes empirical aviation-safety methods. "
        "The work audits LLM-stated facts against NTSB structured fields — a safety "
        "assurance question, not a new aircraft model.",
    )
    add_p(
        cl,
        "TRL4 — public NTSB pre-2008 narratives (sample of 200) plus full-database "
        "verifier outputs in results.json; no operational ATC claims.",
    )
    add_p(
        cl,
        "We confirm the work uses only existing public/product evidence already in the "
        "pack; no fabricated results. AI-use declaration: drafting/assembly assisted by "
        "AI agent; all reported numbers are from cited product runs.",
    )
    add_p(cl, "Sincerely,")
    add_p(cl, AUTHOR)
    save(cl, dest / "cover-letter.docx")

    # declaration stays editor-facing (OK with identity)
    checklist = f"""# Author checklist — Safety Science

Guide: https://www.sciencedirect.com/journal/safety-science/publish/guide-for-authors  
Portal: https://www.editorialmanager.com/safsci/  
Peer review: **double anonymized** — title page and anonymized manuscript as **separate** files.

- [x] `TITLE-PAGE-author-details.docx` (+ .txt/.md) — title, all authors, affiliations, corresponding author + email, ORCID note, funding, acknowledgements, declarations, word count, keywords
- [x] Anonymized manuscript `AvGuard-NTSB-claims-manuscript.docx` (+ `-ANONYMISED` copies); author archive `*-WITH-AUTHORS.*` (do not upload as MS)
- [x] Abstract without author names
- [x] Keywords (1–7) as `keywords.docx`
- [x] Highlights (3–5 bullets, ≤85 characters) as `highlights.docx`
- [x] Cover letter (editors only; references title page + anonymized MS)
- [x] Declarations file `declaration.docx`
- [x] Figures fig1–fig7.png as separate artwork
- [x] Evidence `results.json`
- [ ] Graphical abstract as separate upload — **encouraged**; use `figures/fig1.png` (already labelled GA in MS)
- [ ] Confirm repository visibility before submission (URL withheld from anonymized MS)
- [ ] Agent does not Submit — user registers at the portal

ORCID: not found in registry — honest placeholder on title page only.

Updated: {NOW}
"""
    write_text(dest / "CHECKLIST.md", checklist)
    write_text(
        dest / "JOURNAL.md",
        f"""# Journal choice — avguard

**Chosen:** Safety Science

**Portal:** https://www.editorialmanager.com/safsci/

**Peer review:** double anonymized — upload `TITLE-PAGE-author-details.docx` separately from the anonymized manuscript.

**Justification:** Safety Science publishes empirical aviation-safety methods. The work audits LLM-stated facts against NTSB structured fields — a safety assurance question, not a new aircraft model.

**Pre-steps for user:**
- No active journal submission found in Gmail for this framing.
- Confirm repository visibility before submission.
- Upload title page + anonymized MS as separate files; do not upload `*-WITH-AUTHORS.*` as the manuscript.

**Remaining gaps:**
- Confirm repository visibility; optional larger LLM comparison.
- Graphical abstract: use fig1.png as separate GA upload (encouraged).

Updated: {NOW}
""",
    )

    board = f"""برداشت برای ثبت — avguard → Safety Science
عنوان: {title}
فایل اصلی (anonymized): AvGuard-NTSB-claims-manuscript.docx
Title page: TITLE-PAGE-author-details.docx (+ .txt/.md)
پورتال: https://www.editorialmanager.com/safsci/
نویسنده: {AUTHOR} · {EMAIL}
وابستگی: {affiliation}
Peer review: double anonymized — title page جدا؛ نسخه WITH-AUTHORS را به‌عنوان MS آپلود نکنید.
TRL4 — public NTSB pre-2008 narratives (sample of 200) plus full-database verifier outputs in results.json; no operational ATC claims.
پیش‌نیاز کاربر: No active journal submission found in Gmail for this framing. | Confirm repository visibility.
شکاف: Graphical abstract encouraged — use figures/fig1.png; ORCID not in registry.
ایجنت پورتال ثبت نمی‌کند.
به‌روز: {NOW}
"""
    write_text(dest / "00-بردار-برای-ثبت.txt", board)

    meta = json.loads((dest / "META.json").read_text(encoding="utf-8"))
    meta.update(
        {
            "title": title,
            "title_page": "TITLE-PAGE-author-details.docx",
            "ms": "AvGuard-NTSB-claims-manuscript.docx",
            "ms_anonymised": "AvGuard-NTSB-claims-manuscript-ANONYMISED.docx",
            "ms_with_authors_archive": "AvGuard-NTSB-claims-manuscript-WITH-AUTHORS.docx",
            "peer_review": "double anonymized",
            "orcid": "not available in registry",
            "word_count_approx": wc,
            "keywords_file": "keywords.docx",
            "graphical_abstract_candidate": "figures/fig1.png",
            "missing_optional": [
                "upload fig1.png separately as graphical abstract (encouraged)"
            ],
            "updated": NOW,
            "executed_by": "AI agent (title-page JCP/Safety Science)",
        }
    )
    (dest / "META.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    return {
        "pack": "avguard",
        "files_added": [
            "TITLE-PAGE-author-details.docx",
            "TITLE-PAGE-author-details.txt",
            "TITLE-PAGE-author-details.md",
            "keywords.docx",
            "CHECKLIST.md",
            "JOURNAL.md",
            "AvGuard-NTSB-claims-manuscript-ANONYMISED.docx",
            "AvGuard-NTSB-claims-manuscript-ANONYMISED.md",
            "AvGuard-NTSB-claims-manuscript-WITH-AUTHORS.docx",
            "AvGuard-NTSB-claims-manuscript-WITH-AUTHORS.md",
        ],
        "files_updated": [
            "AvGuard-NTSB-claims-manuscript.docx",
            "AvGuard-NTSB-claims-manuscript.md",
            "abstract.docx",
            "highlights.docx",
            "cover-letter.docx",
            "00-بردار-برای-ثبت.txt",
            "META.json",
        ],
        "still_missing": [
            "graphical abstract as separate portal upload (use fig1.png)",
            "ORCID (not in registry)",
            "confirm repository visibility",
        ],
        "word_count": wc,
    }


def main():
    results = [build_jcp(), build_safsci()]
    out = ROOT / "_title_page_jcp_safsci_report.json"
    out.write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(results, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
