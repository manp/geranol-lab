# راهنمای تجهیزات آزمایشگاه گرانول

این پوشه نسخهٔ قابل‌نسخه‌بندی (versioned) راهنماهای تجهیزات آزمایشگاه گرانول را نگه می‌دارد.
فایل‌ها در تاریخ ۲۰۲۶-۱۲-۱۷ از workspace سرور alpha به این مخزن کپی شدند؛ نسخهٔ اصلی در workspace باقی است.

## Agilent 240FS
- `agilent240/aa240fs-alignment-card/` — کارت هم‌ترازی
- `agilent240/aa240fs-burner-alignment/` — هم‌ترازی مشعل
- `agilent240/aa240fs-flame-guide/` — راهنمای شعله
- `agilent240/aa240fs-liquid-trap-guide/` — راهنمای تلهٔ مایع
- `agilent240/aa240fs-manual/` — دفترچهٔ راهنمای انگلیسی Agilent 240/280 AA
- `agilent240/aa240fs-manual-fa/` — برگردان فارسی دفترچه (صفحه‌های تصویری)
- `agilent240/guide/` — سورس صفحهٔ راهنمای اپراتور و دارایی‌های آن
- `agilent240/Agilent-240FS-راهنمای-اپراتور.html` — صفحهٔ راهنمای اپراتور
- `agilent240/Agilent-240FS-راهنمای-جامع.html` و `Agilent-240FS-راهنمای-جامع.pdf` — راهنمای جامع

## Sherwood 410
- `sherwood-410/guide.md` — متن راهنما (منبع)
- `sherwood-410/guide.html` — نسخهٔ HTML تولیدشده
- `sherwood-410/build.py` — سازندهٔ HTML از Markdown
- `sherwood-410/fonts/` — فونت وزیرمتن مورد استفاده
- `sherwood-410/Sherwood-410-guide-fa.pdf` — نسخهٔ PDF

## عمداً نسخه‌بندی نشده است
- `/root/dsh/projects/ds-bot-deploy/workspace/agilent240/` — فضای کاری رسانه (حدود ۸۵۰ مگابایت: ویدئوها، صداها، لاگ‌ها و خروجی‌های میانی)
- `/opt/opencode/workdir/public/agilent240/` — خروجی منتشرشدهٔ سایت (حدود ۳۷۸ مگابایت، شامل `paket.zip`)؛ این پوشه در workspace/سرور میزبانی می‌ماند
- فایل‌های ویدئویی/صوتی (`*.mp4`، `*.wav`)، فایل‌های zip بستهٔ انتشار و کش‌ها/لاگ‌ها

این موارد سنگین در workspace می‌مانند تا مخزن Git سبک بماند. برای بازسازی صفحه‌های Agilent از سورس‌های `aa240fs-*` و برای Sherwood از `build.py` استفاده کنید.
