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


HOLD_KEYS = (
    "status",
    "pickup_queue",
    "note_fa",
    "portal_id",
    "portal_id_wrong_journal",
    "intended_host",
    "title_page",
    "pack_dir",
)


def ensure_meta(dest: Path, payload: dict):
    dest.mkdir(parents=True, exist_ok=True)
    path = dest / "META.json"
    merged = dict(payload)
    if path.exists():
        try:
            prev = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            prev = {}
        for key in HOLD_KEYS:
            if key in prev and key not in merged:
                merged[key] = prev[key]
    # Default hold once packs left the pickup queue.
    merged.setdefault("status", "in_submission_by_user")
    merged.setdefault("pickup_queue", False)
    merged.setdefault("note_fa", "در دست ثبت توسط کاربر — خارج از صف آماده‌برداشت")
    path.write_text(json.dumps(merged, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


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
            "intended_host": "Journal of Process Control",
            "portal_id_wrong_journal": "JGGC-D-26-01308",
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
            "portal_id": "JGGC-D-26-01307",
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
            "action": "in_submission_by_user",
            "host": "Nuclear Engineering and Technology",
            "portal": "https://www.editorialmanager.com/netjournal/",
            "author": AUTHOR,
            "affiliation": "Petro Pala Toos, Tehran, Iran",
            "email": EMAIL,
            "ms": "NPP-HMI-NET-manuscript.docx",
            "title_page": "title-page.docx",
            "pack_dir": str(ROOT / "npp-hmi-upload" / "برای-ثبت"),
            "n_runs": 316,
            "operator_study": False,
            "plant_data": False,
            "trl_claimed": 4,
            "portal_id": "NETJOURNAL-D-26-02604",
        },
    )


def write_clean_index():
    """Always rewrite the canonical in-submission index (never a ready-pickup list)."""
    out = ROOT / "گزارش مقالات رد شده" / "آدرس-برداشت-برای-ثبت.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "آدرس فایل‌های ثبت — وضعیت ۹ دسامبر ۲۰۲۶ (Asia/Tehran)",
        f"نویسنده: {AUTHOR} · {EMAIL}",
        "",
        "وضعیت کلی: هفت پک زیر از فهرست خودکار / کارهای در انتظار / «آمادهٔ برداشت» خارج شدند.",
        "وضعیت هر مورد: در دست ثبت توسط کاربر — ایجنت دیگر آن‌ها را پک ثبت‌آماده حساب نمی‌کند و ثبت پورتال تکرار نمی‌کند.",
        "",
        "1. ControlTune — تنظیم PI",
        "   مبدأ رد: ADVEI-D-26-14089",
        "   مقصدِ درست: Journal of Process Control (jprocont)",
        "   هشدار Gmail: تأیید JGGC-D-26-01308 در IJGGC (ژورنال اشتباه نسبت به مقصد پک)",
        "   وضعیت: در دست ثبت توسط کاربر — نیاز به اصلاح مسیر ثبت",
        "   پوشهٔ مرجع (نه برای برداشت خودکار): controltune-upload\\برای-ثبت",
        "",
        "2. UAVGuard — عیب پروانه پهپاد",
        "   مبدأ رد: ADVEI-D-26-14095",
        "   مقصد: Measurement",
        "   وضعیت: در دست ثبت توسط کاربر",
        "   پوشهٔ مرجع: uavguard-upload\\برای-ثبت",
        "   نکته: با MEAS-D-26-26460 (HydroGuard، قبلاً ثبت‌شده) قاطی نشود",
        "",
        "3. GridGuard — پایداری شبکه",
        "   مبدأ رد: ADVEI-D-26-14101",
        "   مقصد: Electric Power Systems Research",
        "   وضعیت: در دست ثبت توسط کاربر",
        "   پوشهٔ مرجع: gridguard-upload\\برای-ثبت",
        "",
        "4. CO2StoP — ظرفیت ذخیره CO2",
        "   مبدأ رد: ADVEI-D-26-14033",
        "   مقصد: International Journal of Greenhouse Gas Control",
        "   شناسه: JGGC-D-26-01307",
        "   وضعیت: در دست ثبت توسط کاربر / شناسه صادر شده",
        "   پوشهٔ مرجع: co2-storage-upload\\برای-ثبت",
        "",
        "5. IPIND — نانوکری‌یر",
        "   مبدأ رد/انتقال: ADVEI-D-26-14005",
        "   مقصد: Materials & Design",
        "   وضعیت: در دست ثبت توسط کاربر — ایمیل Sent Back / requires action هنوز باز است",
        "   پوشهٔ مرجع: ipind-upload\\برای-ثبت",
        "",
        "6. Gas offtake — برداشت گاز",
        "   مبدأ رد: APEN-D-26-31176",
        "   مقصد: Gas Science and Engineering",
        "   وضعیت: در دست ثبت توسط کاربر (پیشنهاد انتقال APEN را Decline all کن)",
        "   پوشهٔ مرجع: gas-apen-upload\\برای-ثبت",
        "",
        "7. NPP-HMI — تشخیص حادثه HMI",
        "   مبدأ رد/انتقال: ADVEI-D-26-14006",
        "   مقصد: Nuclear Engineering and Technology",
        "   شناسه: NETJOURNAL-D-26-02604",
        "   وضعیت: در دست ثبت توسط کاربر / شناسه صادر شده — خارج از صف آماده‌برداشت",
        "   اگر Waiting for Approval یا Sent Back باز است: Replace → Build PDF → Approve؛ اگر Being Processed است Approve روی PDF کهنه نکن",
        "   Title page جدا: title-page.docx (عنوان، نویسنده، وابستگی، مسئول، کلیدواژه، تعداد کلمات/جدول/شکل مطابق NET، Funding/COI)",
        "   پوشهٔ مرجع: npp-hmi-upload\\برای-ثبت",
        "",
        "ثبت‌شده / تکراری نکن (قطعی — پک ثبت دوباره نساز):",
        "- HVAC خارج ساعات کار → ENB-D-26-10852",
        "- بازکالیبراسیون بار → ENB-D-26-10856",
        "- HydroGuard هیدرولیک → MEAS-D-26-26460",
        "- سه مقاله امیرطاها → EGYR-D-26-05440 / 05441 / 05442",
        "",
        "برای ایجنت‌ها: این هفت مورد را دوباره در صف «آماده‌سازی پک ثبت» نگذارید مگر کاربر صریحاً بخواهد.",
    ]
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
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
