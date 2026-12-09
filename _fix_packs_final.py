# -*- coding: utf-8 -*-
"""Final QC: restore NPP figures, refresh META, rewrite clean address index, re-audit."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(r"C:\Users\asus\Documents\companies\petro pala toos\AI\products\clones\articles-products-dev")
MATURE = Path(r"C:\Users\asus\Documents\companies\petro pala toos\AI\products\clones\_reject-mature-5")
AUTHOR = "Mohammad Parsa Sohrabi"
EMAIL = "oil.ms.sohrabi@gmail.com"


def remake_npp_figures():
    d = json.loads((MATURE / "articles-npp-hmi-timing" / "outputs" / "results.json").read_text(encoding="utf-8"))
    parent_figs = ROOT / "npp-hmi-upload" / "figures"
    parent_figs.mkdir(parents=True, exist_ok=True)

    cs = d["closed_set"]["alpha_0.05"]["by_window"]
    windows = [int(w) for w in d["windows_s"]]
    acc = [cs[str(w)]["accuracy"][0] for w in windows]
    cov = [cs[str(w)]["coverage"][0] for w in windows]
    sc = [cs[str(w)]["singleton_correct"][0] for w in windows]
    first = d["closed_set"]["alpha_0.05"]["first_correct_singleton_s"]
    opens = d["open_set"]

    fig, ax = plt.subplots(figsize=(7.2, 4.2), dpi=160)
    ax.plot(windows, acc, "o-", label="Accuracy")
    ax.plot(windows, cov, "s-", label="Coverage")
    ax.plot(windows, sc, "^-", label="Correct singleton")
    ax.axhline(0.95, color="gray", ls="--", lw=0.8, label="0.95 ref")
    ax.set_xlabel("Window after initiating event (s)")
    ax.set_ylabel("Share of test runs")
    ax.set_title("Closed-set conformal display metrics (α = 0.05)")
    ax.legend(frameon=False)
    ax.set_ylim(0, 1.05)
    fig.tight_layout()
    fig.savefig(parent_figs / "fig1_timing.png")
    plt.close(fig)

    xs = [60, 120, 600]
    ys = [
        first["share_resolved_by_60s"],
        first["share_resolved_by_120s"],
        1.0 - first["share_never_resolved_by_600s"],
    ]
    fig, ax = plt.subplots(figsize=(7.2, 4.2), dpi=160)
    ax.plot(xs, ys, "o-", color="#1f4e79")
    ax.axvline(120, color="crimson", ls="--", lw=0.9, label="120 s")
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Share of runs resolved by time")
    ax.set_title(
        f"Cumulative correct singleton (by 120 s: {first['share_resolved_by_120s']:.3f}; "
        f"never by 600 s: {first['share_never_resolved_by_600s']:.3f})"
    )
    ax.legend(frameon=False)
    ax.set_ylim(0, 1.05)
    fig.tight_layout()
    fig.savefig(parent_figs / "fig2_first_singleton.png")
    plt.close(fig)

    labels = [r["held_out"] for r in opens["per_type"]]
    wrong = [r["unknown_singleton_wrong"] for r in opens["per_type"]]
    empty = [r["unknown_empty"] for r in opens["per_type"]]
    fig, ax = plt.subplots(figsize=(8.2, 4.4), dpi=160)
    x = range(len(labels))
    ax.bar([i - 0.2 for i in x], wrong, width=0.4, label="Wrong singleton")
    ax.bar([i + 0.2 for i in x], empty, width=0.4, label="Empty set")
    ax.set_xticks(list(x))
    ax.set_xticklabels(labels, rotation=45, ha="right")
    ax.set_ylabel("Share of held-out runs")
    ax.set_title(
        f"Open-set at 300 s (mean wrong singleton {opens['mean_unknown_singleton_wrong']:.3f}; "
        f"mean empty {opens['mean_unknown_empty']:.3f})"
    )
    ax.legend(frameon=False)
    ax.set_ylim(0, 1.05)
    fig.tight_layout()
    fig.savefig(parent_figs / "fig3_openset.png")
    plt.close(fig)
    print("wrote", list(parent_figs.glob("*.png")))


def ensure_meta(dest: Path, payload: dict):
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "META.json").write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")


def write_metas():
    ensure_meta(
        ROOT / "controltune-upload" / "برای-ثبت",
        {
            "id": "controltune",
            "reject": "ADVEI-D-26-14089",
            "host": "Journal of Process Control",
            "portal": "https://www.editorialmanager.com/jprocont/",
            "author": AUTHOR,
            "affiliation": "Petro Pala Toos, Tehran, Iran",
            "email": EMAIL,
            "ms": "ControlTune-JPC-manuscript.docx",
        },
    )
    ensure_meta(
        ROOT / "uavguard-upload" / "برای-ثبت",
        {
            "id": "uavguard",
            "reject": "ADVEI-D-26-14095",
            "host": "Measurement",
            "portal": "https://www.editorialmanager.com/meas/",
            "author": AUTHOR,
            "affiliation": "Petro Pala Toos, Tehran, Iran",
            "email": EMAIL,
            "ms": "UAVGuard-Measurement-manuscript.docx",
        },
    )
    ensure_meta(
        ROOT / "gridguard-upload" / "برای-ثبت",
        {
            "id": "gridguard",
            "reject": "ADVEI-D-26-14101",
            "host": "Electric Power Systems Research",
            "portal": "https://www.editorialmanager.com/epsr/",
            "author": AUTHOR,
            "affiliation": "Petro Pala Toos, Tehran, Iran",
            "email": EMAIL,
            "ms": "GridGuard-EPSR-manuscript.docx",
        },
    )
    ensure_meta(
        ROOT / "co2-storage-upload" / "برای-ثبت",
        {
            "id": "co2store",
            "reject": "ADVEI-D-26-14033",
            "host": "International Journal of Greenhouse Gas Control",
            "portal": "https://www.editorialmanager.com/jggc/",
            "author": AUTHOR,
            "affiliation": "Petro Pala Toos, Tehran, Iran",
            "email": EMAIL,
            "ms": "CO2StoP-IJGGC-manuscript.docx",
        },
    )
    ensure_meta(
        ROOT / "ipind-upload" / "برای-ثبت",
        {
            "id": "ipind",
            "manuscript_id": "ADVEI-D-26-14005",
            "action": "complete_open_transfer",
            "host": "Materials & Design",
            "portal": "https://www.editorialmanager.com/JMADE",
            "author": AUTHOR,
            "affiliation": "Parsa International Group, Istanbul, Turkey",
            "email": EMAIL,
            "ms": "IPIND-JMADE-manuscript.docx",
            "consistency_fix": "nanocarrier-only; no clinical calibration body",
        },
    )
    ensure_meta(
        ROOT / "gas-apen-upload" / "برای-ثبت",
        {
            "id": "gas-offtake",
            "reject": "APEN-D-26-31176",
            "host": "Gas Science and Engineering",
            "portal_start": "https://www.sciencedirect.com/journal/gas-science-and-engineering/publish/guide-for-authors",
            "author": AUTHOR,
            "affiliation": "Petro Pala Toos, Tehran, Iran",
            "email": EMAIL,
            "ms": "GasOfftake-GSE-manuscript.docx",
        },
    )
    ensure_meta(
        ROOT / "npp-hmi-upload" / "برای-ثبت",
        {
            "id": "npp-hmi",
            "manuscript_id": "ADVEI-D-26-14006",
            "action": "replace_files_before_pdf_approve",
            "host": "Nuclear Engineering and Technology",
            "portal": "https://www.editorialmanager.com/netjournal/",
            "author": AUTHOR,
            "affiliation": "Petro Pala Toos, Tehran, Iran",
            "email": EMAIL,
            "ms": "NPP-HMI-NET-manuscript.docx",
            "n_runs": 316,
            "operator_study": False,
            "plant_data": False,
            "trl_claimed": 4,
        },
    )


def write_clean_index():
    packs = [
        (
            "1",
            "ControlTune — تنظیم PI",
            "ADVEI-D-26-14089",
            "Journal of Process Control",
            "https://www.editorialmanager.com/jprocont/",
            ROOT / "controltune-upload" / "برای-ثبت",
            "Petro Pala Toos, Tehran, Iran",
            "ارسال تازه پس از رد AEI",
        ),
        (
            "2",
            "UAVGuard — عیب پروانه پهپاد",
            "ADVEI-D-26-14095",
            "Measurement",
            "https://www.editorialmanager.com/meas/",
            ROOT / "uavguard-upload" / "برای-ثبت",
            "Petro Pala Toos, Tehran, Iran",
            "ارسال تازه؛ با MEAS-D-26-26460 (HydroGuard) قاطی نکن",
        ),
        (
            "3",
            "GridGuard — پایداری شبکه",
            "ADVEI-D-26-14101",
            "Electric Power Systems Research",
            "https://www.editorialmanager.com/epsr/",
            ROOT / "gridguard-upload" / "برای-ثبت",
            "Petro Pala Toos, Tehran, Iran",
            "اگر پیش‌نویس EPSR باز است همان را کامل کن، ارسال دوم نساز",
        ),
        (
            "4",
            "CO2StoP — ظرفیت ذخیره CO2",
            "ADVEI-D-26-14033",
            "International Journal of Greenhouse Gas Control",
            "https://www.editorialmanager.com/jggc/",
            ROOT / "co2-storage-upload" / "برای-ثبت",
            "Petro Pala Toos, Tehran, Iran",
            "ارسال تازه / تکمیل پیش‌نویس IJGGC اگر باز است",
        ),
        (
            "5",
            "IPIND — نانوکری‌یر",
            "ADVEI-D-26-14005",
            "Materials & Design",
            "https://www.editorialmanager.com/JMADE",
            ROOT / "ipind-upload" / "برای-ثبت",
            "Parsa International Group, Istanbul, Turkey",
            "تکمیل انتقال باز: Sent Back to Author → Replace files → Build PDF → Approve",
        ),
        (
            "6",
            "Gas offtake — برداشت گاز",
            "APEN-D-26-31176",
            "Gas Science and Engineering",
            "https://www.sciencedirect.com/journal/gas-science-and-engineering/publish/guide-for-authors",
            ROOT / "gas-apen-upload" / "برای-ثبت",
            "Petro Pala Toos, Tehran, Iran",
            "رد قطعی APEN تأیید شد؛ از Guide for Authors شروع کن (jgse EM under development). پیشنهاد انتقال APEN را Decline all کن",
        ),
        (
            "7",
            "NPP-HMI — تشخیص حادثه HMI",
            "ADVEI-D-26-14006",
            "Nuclear Engineering and Technology",
            "https://www.editorialmanager.com/netjournal/",
            ROOT / "npp-hmi-upload" / "برای-ثبت",
            "Petro Pala Toos, Tehran, Iran",
            "PDF از ۸ دسامبر منتظر Approve است — قبل از Approve این پک را جایگزین و Rebuild کن. ۳۱۶ شبیه‌سازی؛ بدون آزمون اپراتور",
        ),
    ]
    lines = [
        "آدرس فایل‌های ثبت — هفت پک آماده (بازبینی نهایی ۹ دسامبر ۲۰۲۶)",
        "نویسنده: Mohammad Parsa Sohrabi · oil.ms.sohrabi@gmail.com",
        "ثبت پورتال با کاربر است؛ ایجنت ثبت نمی‌کند.",
        "مدارک هر پوشه: manuscript + cover-letter + abstract + highlights + keywords + declaration + figures + 00-بردار-برای-ثبت.txt + META.json",
        "",
    ]
    for num, title, reject, host, portal, folder, affil, note in packs:
        lines += [
            f"{num}. {title}",
            f"   رد/انتقال: {reject}",
            f"   مقصد: {host}",
            f"   پورتال: {portal}",
            f"   وابستگی: {affil}",
            f"   پوشه: {folder}",
            f"   نکته: {note}",
            "",
        ]
    lines += [
        "ثبت نکن / تکراری نکن:",
        "- HVAC خارج ساعات کار → قبلاً ENB-D-26-10852",
        "- بازکالیبراسیون بار → قبلاً ENB-D-26-10856",
        "- سه مقاله امیرطاها → EGYR-D-26-05440/05441/05442",
        "",
        "بازبینی نهایی این دور:",
        "- عددها با outputs ریپو برای هفت پک چک شد",
        "- IPIND: اشاره به کالیبراسیون بالینی فقط به‌صورت نفی اصلاح تناقض AEI است (بدنه نانوکری‌یر است)",
        "- شکل‌های NPP-HMI بازتولید و داخل پک جاگذاری شد",
        "- META.json برای هر هفت پک هم‌تراز شد",
        "- این فهرست یکدست شد",
    ]
    out = ROOT / "گزارش مقالات رد شده" / "آدرس-برداشت-برای-ثبت.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines), encoding="utf-8")
    print("index", out)


def main():
    remake_npp_figures()
    # rebuild NPP pack with figures present
    subprocess.check_call([sys.executable, str(ROOT / "_build_npp_hmi_pack.py")], cwd=str(ROOT))
    write_metas()
    write_clean_index()
    npp = ROOT / "npp-hmi-upload" / "برای-ثبت" / "figures"
    print("npp pack figs", sorted(p.name for p in npp.glob("*.png")))


if __name__ == "__main__":
    main()
