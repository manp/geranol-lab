#!/usr/bin/env python3
"""Build guide.html and Sherwood-410-guide-fa.pdf from guide.md.

The bidi isolation marks (U+2066/U+2069) are added at build time only, so the
Markdown source stays clean while Latin units (ppm, mmol/l) keep their position
next to Persian digits.
"""
import os, re
import markdown
from weasyprint import HTML

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'guide.md')

UNIT = re.compile(r'([۰-۹0-9]+(?:[٫.][۰-۹]+)?)\s*(ppm|mmol/l|mmol|mg/l|ml/min|ml)\b')

def isolate(text):
    return UNIT.sub(lambda m: '\u2066' + m.group(1) + '\u2069 ' + m.group(2), text)

def render(md_text, mode):
    body = markdown.markdown(md_text, extensions=['tables', 'sane_lists'])
    if mode == 'html':
        css = """
:root{--ink:#1a1a1a;--line:#d9dee5;--accent:#0d5c63;--warn:#fff6e5;--warnline:#e0a800}
*{box-sizing:border-box}
body{font-family:"Vazirmatn","IRANSans",system-ui,"Segoe UI",Tahoma,sans-serif;line-height:1.9;
color:var(--ink);background:#fbfcfd;max-width:900px;margin:0 auto;padding:2rem 1.25rem 4rem;font-size:16px}
h1{font-size:1.9rem;line-height:1.4;border-bottom:3px solid var(--accent);padding-bottom:.6rem;color:var(--accent)}
h2{font-size:1.4rem;margin-top:2.6rem;padding-top:.4rem;border-top:1px solid var(--line);color:var(--accent)}
h3{font-size:1.12rem;margin-top:1.8rem;color:#243b53}
table{border-collapse:collapse;width:100%;margin:1.1rem 0;font-size:.92rem;background:#fff}
th,td{border:1px solid var(--line);padding:.5rem .65rem;text-align:right;vertical-align:top}
th{background:#eef4f5;font-weight:600}
tr:nth-child(even) td{background:#fafcfc}
blockquote{margin:1.2rem 0;padding:.9rem 1.1rem;background:var(--warn);border-right:4px solid var(--warnline);border-radius:6px}
blockquote p{margin:.4rem 0}
code{background:#eef1f4;padding:.1rem .35rem;border-radius:4px;font-family:ui-monospace,monospace;font-size:.9em}
pre{background:#1f2933;color:#e6eef5;padding:1rem;border-radius:8px;overflow-x:auto;direction:ltr;text-align:left}
pre code{background:none;color:inherit;padding:0}
hr{border:0;border-top:1px solid var(--line);margin:2.4rem 0}
ul,ol{padding-right:1.5rem} li{margin:.35rem 0}
@media print{body{background:#fff;max-width:none;font-size:11pt}h2{page-break-after:avoid}table{page-break-inside:avoid}}
@media (max-width:600px){body{font-size:15px;padding:1rem .8rem 3rem}table{font-size:.8rem}th,td{padding:.3rem .35rem}}
"""
    else:
        css = """
@font-face{font-family:Vazir;src:url(fonts/Vazirmatn-Regular.ttf);font-weight:400}
@font-face{font-family:Vazir;src:url(fonts/Vazirmatn-Bold.ttf);font-weight:700}
@page{size:A4;margin:16mm 14mm 16mm 14mm;
 @bottom-center{content:"صفحه " counter(page);font-family:Vazir;font-size:8pt;color:#667}}
body{font-family:Vazir,sans-serif;font-size:10pt;line-height:1.85;color:#1a1a1a;direction:rtl}
h1{font-size:17pt;color:#0d5c63;border-bottom:2.5pt solid #0d5c63;padding-bottom:4pt;margin-bottom:10pt}
h2{font-size:13pt;color:#0d5c63;border-top:.6pt solid #d9dee5;padding-top:6pt;margin-top:16pt;page-break-after:avoid}
h3{font-size:11pt;color:#243b53;margin-top:11pt;page-break-after:avoid}
table{border-collapse:collapse;width:100%;margin:7pt 0;font-size:8.6pt;page-break-inside:avoid}
th,td{border:.5pt solid #cfd6dd;padding:3pt 4pt;text-align:right;vertical-align:top}
th{background:#eef4f5;font-weight:700}
blockquote{margin:8pt 0;padding:6pt 9pt;background:#fff6e5;border-right:2.5pt solid #e0a800}
blockquote p{margin:2pt 0}
code{background:#eef1f4;padding:.5pt 3pt;font-size:9pt;font-family:monospace}
pre{background:#f4f6f8;padding:7pt;border-radius:3pt;direction:ltr;text-align:left;font-size:8.5pt;page-break-inside:avoid}
pre code{background:none}
hr{border:0;border-top:.6pt solid #d9dee5;margin:12pt 0}
ul,ol{padding-right:16pt;margin:5pt 0} li{margin:2.5pt 0}
"""
    return ('<!DOCTYPE html><html lang="fa" dir="rtl"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>راهنمای کامل شعله‌سنج Sherwood Model 410</title><style>{css}</style>'
            f'</head><body>{body}</body></html>')

def main():
    md = isolate(open(SRC, encoding='utf-8').read())
    html = render(md, 'html')
    open(os.path.join(HERE, 'guide.html'), 'w', encoding='utf-8').write(html)
    tmp = '/tmp/_sherwood_build.html'
    open(tmp, 'w', encoding='utf-8').write(render(md, 'pdf'))
    out = os.path.join(HERE, 'Sherwood-410-guide-fa.pdf')
    HTML(tmp, base_url=HERE).write_pdf(out)
    print('guide.html', os.path.getsize(os.path.join(HERE, 'guide.html')), 'bytes')
    print('pdf', os.path.getsize(out), 'bytes')

if __name__ == '__main__':
    main()
