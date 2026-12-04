# محصولات جدید در دست توسعه — نام، توضیح کارکرد و README آماده‌ی ریپو
تاریخ: 2026-10-23. همه‌ی شش محصول فعلاً ریپوی git محلی زیر `repos/` هستند (push نشده). TRL همه 3 است (اثبات مفهوم). 
**هشدار ثبت اختراع:** ریپوها را **Private** بسازید و تا بازبینی وکیل ثبت اختراع Public نکنید؛ README و نام ریپو فقط کارکرد عمومی را شرح می‌دهند و روش‌های مشمول ادعانامه‌ها را فاش نمی‌کنند.

## خلاصه

| # | نام پیشنهادی ریپو | نام نمایشی (فارسی / English) | مقصد مقاله | مسیر محلی فعلی |
|---|---|---|---|---|
| 1 | `qshot-lab` | آزمایشگاه بودجه‌ی شات / Shot-Budget Lab | QIP 2027 | `repos/qshot-lab` |
| 2 | `stratguard-facies` | استراتگارد: تفسیر گواهی‌شده‌ی رخساره / StratGuard | Energy Geoscience | `repos/stratguard` |
| 3 | `hydrogate-streamflow` | هیدروگیت: پیش‌بینی جریان رودخانه / HydroGate | Hydrology (MDPI) | `repos/hydrogate` |
| 4 | `qgrid-part` | کیوگرید: تقسیم شبکه‌ی برق با QAOA / QGrid-Part | IQICSA 2027 | `repos/qgrid` |
| 5 | `qrng-audit` | ممیزی سلامت اعداد تصادفی کوانتومی / QRNG-Audit | QUANTICS 2027 | `repos/qrng-audit` |
| 6 | `stretchwatch-vqe` | استرچ‌واچ: کیفیت نقطه‌ی شروع VQE / StretchWatch | ICQE 2027 | `repos/stretchwatch` |

برای انتقال: در GitHub ریپوی Private با نام بالا بسازید، سپس در پوشه‌ی محلی: `git remote add origin <آدرس>` و `git push -u origin main` (این کار را شما انجام دهید؛ من push نمی‌کنم). بعد آدرس ریپو و README را برایم بفرستید تا توسعه ادامه یابد.

---

## 1) qshot-lab — آزمایشگاه بودجه‌ی شات
**کارکرد:** برای یک مشاهده‌پذیر (مجموع پائولی) و بودجه‌ی ثابت شات، سه روش تخمین را مقایسه می‌کند (تخصیص یکنواخت، تخصیص وزن‌دار، classical shadows) و خطای RMSE و اریبی را روی گروهی از حالت‌ها/هامیلتونی‌ها گزارش می‌دهد تا کاربر بداند کدام روش با شات کمتر دقیق‌تر است.
**وضعیت:** شبیه‌سازی (داده‌ی واقعی نیست)؛ وزن‌دهی و shadows حدود ۱۱–۱۲٪ RMSE کمتر از یکنواخت (۳ کیوبیت، ۱۲ جمله). تازگی کم؛ ارزش اصلی بنچمارک بازتولیدپذیر است.
**گام بعدی توسعه:** هامیلتونی‌های مولکولی (PennyLane/PySCF)، گروه‌بندی جملات، مدل نویز، رابط خط فرمان.
**README پیشنهادی:**
```
# qshot-lab
Compare measurement-shot allocation strategies (uniform, weighted, classical shadows) for Pauli-sum observables on small qubit systems.
Status: proof of concept (TRL 3), simulation only.
Quick start: pip install -r requirements.txt && pytest -q && python run_experiment.py
```

## 2) stratguard-facies — استراتگارد
**کارکرد:** تفسیر رخساره از چاه‌نگار با مجموعه‌ی پیش‌بینی گواهی‌شده (conformal) برای هر عمق، انتخاب یک رخساره فقط از داخل مجموعه با رمزگشایی چینه‌نگاری، و ارجاع عمق‌های نامطمئن به زمین‌شناس.
**وضعیت:** داده‌ی واقعی SEG 2016 (۹ چاه کانزاس). پوشش میانگین ۰٫۹۰ (بدترین چاه ۰٫۷۵)؛ بهبود دقت فقط حدود ۱ واحد. ⚠️ **بالاترین حساسیت ثبت اختراع** (ترکیب «مجموعه‌ی گواهی‌شده + رمزگشایی + ارجاع» ممکن است قابل ثبت باشد) — ریپو را Public نکنید و ابتدا ثبت اختراع انجام شود.
**گام بعدی:** مدل پایه‌ی قوی‌تر، چاه‌های بیشتر (FORCE 2020)، جست‌وجوی کامل پیشینه، تصمیم وکیل.
```
# stratguard-facies
Certified well-log facies interpretation: conformal prediction sets, set-constrained decoding, and abstention to a geologist.
Status: proof of concept (TRL 3). Private until patent review.
```

## 3) hydrogate-streamflow — هیدروگیت
**کارکرد:** پیش‌بینی ۷روزه‌ی جریان رودخانه با ویژگی‌های تأخیری و فصلی، با آزمایش «دروازه‌ی وضعیت هیدروگراف» (صعودی/فروکش/پایدار).
**وضعیت:** داده‌ی واقعی USGS (۵ رودخانه). مدل سراسری بهتر از persistence است؛ دروازه‌ی وضعیت بدتر از مدل سراسری شد (نتیجه‌ی منفی). ثبت اختراع بسیار بعید.
**گام بعدی:** دروازه‌ی نرم/ترکیب خبرگان، پیش‌بینی احتمالاتی، داده‌ی حوضه‌های ایران (نیازمند داده از شرکت‌های آب).
```
# hydrogate-streamflow
Multi-day streamflow forecasting benchmark on public USGS data, including a hydrograph-state gating experiment.
Status: proof of concept (TRL 3).
```

## 4) qgrid-part — کیوگرید
**کارکرد:** تقسیم شبکه‌ی برق به دو جزیره (MaxCut وزن‌دار) با QAOA، مقایسه با روش‌های کلاسیک (greedy، spectral) روی توپولوژی واقعی IEEE.
**وضعیت:** IEEE 14-bus، ۱۴ کیوبیت شبیه‌سازی دقیق؛ QAOA با p=۱–۳ نسبت ۰٫۸۲–۰٫۹۰ و پایین‌تر از greedy (۰٫۹۸۵). نتیجه‌ی خنثی؛ ثبت اختراع بعید.
**گام بعدی:** min-cut با قید تعادل/تولید، شبکه‌های بزرگ‌تر (MPS)، مدل نویز.
```
# qgrid-part
QAOA vs classical heuristics for power-network bisection on real IEEE test-system topologies (exact simulation).
Status: proof of concept (TRL 3).
```

## 5) qrng-audit — ممیزی اعداد تصادفی کوانتومی
**کارکرد:** پنج آزمون آماری روی هر رشته‌ی بیت، سپس آزمون یکنواختی در سطح دستگاه و کنترل نرخ هشدار کاذب (Benjamini-Hochberg)؛ گزارش سالم/ناسالم بودن منبع بیت تصادفی.
**وضعیت:** داده‌ی واقعی خروجی ۹ کامپیوتر IBM (Zenodo). منابع ایده‌آل هشدار نگرفتند؛ ۲۳ از ۲۸ ترکیب دستگاه/مدار علامت خورد. تازگی کم (پژوهش‌های قبلی مشابه)؛ ثبت اختراع بعید.
**گام بعدی:** آزمون‌های min-entropy (SP 800-90B)، استخراج‌گر، سخت‌افزار جدید IBM (نیاز به حساب IBM).
```
# qrng-audit
Calibrated statistical health audit for random bit streams from quantum devices.
Status: proof of concept (TRL 3). Data: Zenodo 10542216 (CC BY 4.0), not included.
```

## 6) stretchwatch-vqe — استرچ‌واچ
**کارکرد:** برای مولکول‌های کوچک (H2، HeH+، LiH) هامیلتونی کیوبیتی را حل دقیق می‌کند و نشان می‌دهد در چه فاصله‌ی پیوندی حالت Hartree-Fock هنوز نقطه‌ی شروع خوب برای VQE است (همپوشانی با حالت پایه و آنتروپی درهم‌تنیدگی).
**وضعیت:** هامیلتونی محاسبه‌شده (نه داده‌ی اندازه‌گیری)؛ انرژی H2 با مقدار مرجع می‌خواند. تازگی کم؛ ثبت اختراع بعید.
**گام بعدی:** مولکول‌های بزرگ‌تر، فضای فعال، نویز، ارتباط با مواد انرژی (باتری/سوخت).
```
# stretchwatch-vqe
Exact analysis of Hartree-Fock reference quality and entanglement along bond-stretching curves for VQE.
Status: proof of concept (TRL 3). Hamiltonians computed with PennyLane (STO-3G).
```

---

## چه چیزی را بعد از ساخت ریپو برای من بفرستید
۱) آدرس ریپو Private و شاخه‌ی اصلی؛ ۲) README نهایی؛ ۳) هر تغییر نام ریپو؛ ۴) تصمیم شما درباره‌ی این‌که کدام محصول واقعاً ادامه یابد و کدام فقط پروژه‌ی مقاله بماند.
