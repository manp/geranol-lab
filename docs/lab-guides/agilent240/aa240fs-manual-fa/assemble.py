import re, os, sys, html as htmlmod
base = "/opt/opencode/workdir/aa240fs-manual-fa"
frags = []
for name in ["frag-A.html", "frag-B.html", "frag-C.html", "frag-D.html"]:
    p = os.path.join(base, name)
    if not os.path.exists(p):
        print("MISSING", p); sys.exit(1)
    frags.append(open(p, encoding="utf-8").read())
body = "\n".join(frags)

# --- tidy normalizations ---
body = body.replace("فصل 5", "فصل ۵").replace("فصل 6", "فصل ۶").replace('<div class="info">', '<div class="note">')
# page anchors from <!-- pNN --> comments
body = re.sub(r"<!--\s*p(\d+)\s*-->", r'<a id="p\1" class="pageanchor"></a>', body)
missing = [n for n in range(1, 65) if f'id="p{n}"' not in body]
print("missing page anchors:", missing)

# --- split into sections at chapter headings ---
parts = re.split(r'(<h2 class="chap">.*?</h2>)', body, flags=re.S)
sections = [{"id": "intro", "title": "جلد و فهرست مطالب دفترچه", "content": parts[0]}]
def clean(t): return re.sub(r"<[^>]+>", "", t).strip()
def classify(htext):
    t = clean(htext)
    if "راهنمای کاربر" in t or "فهرست مطالب" in t or "ادامه" in t:
        return None  # merge into previous/intro
    if "ایمنی" in t or "Safety" in t: return ("ch1", "فصل ۱ ـ رویه‌های ایمنی و خطرات")
    if "معرفی دستگاه" in t or "Introduction" in t: return ("ch2", "فصل ۲ ـ معرفی دستگاه")
    if "نصب" in t or "Installation" in t: return ("ch3", "فصل ۳ ـ نصب")
    if "نرم‌افزار" in t or "Software" in t: return ("ch4", "فصل ۴ ـ مروری بر نرم‌افزار")
    if "شروع کار" in t or "Getting Started" in t: return ("ch5", "فصل ۵ ـ شروع کار")
    if "نگهداری" in t or "Maintenance" in t: return ("ch6", "فصل ۶ ـ نگهداری و عیب‌یابی")
    return None
i = 1
while i < len(parts):
    heading = parts[i]; content = parts[i+1] if i+1 < len(parts) else ""; i += 2
    c = classify(heading)
    if c is None:
        demoted = heading.replace('class="chap"', 'class="subchap"').replace("<h2", "<h3").replace("</h2>", "</h3>")
        sections[-1]["content"] += demoted + content
    else:
        sections.append({"id": c[0], "title": c[1], "content": heading + content})
print("sections:", [(s["id"], s["title"]) for s in sections])

# --- assign ids to h3/h4 headings, collect TOC subsections ---
counter = [0]
toc_data = []
for s in sections:
    subs = []
    def repl(m):
        tag, attrs, inner = m.group(1), m.group(2) or "", m.group(3)
        if 'id=' in attrs: return m.group(0)
        counter[0] += 1
        sid = f"s{counter[0]}"
        if tag == "h3": subs.append((sid, clean(inner)))
        return f'<{tag}{attrs} id="{sid}">{inner}</{tag}>'
    s["content"] = re.sub(r"<(h[34])([^>]*)>(.*?)</\1>", repl, s["content"], flags=re.S)
    toc_data.append((s, subs))
print("subheading ids:", counter[0])

# --- page-render figures: click to open full size ---
for s in sections:
    s["content"] = re.sub(
        r'<img src="(img/pages/page-\d+\.png)"([^>]*)>',
        r'<a href="\1" target="_blank" rel="noopener"><img class="pagerender" src="\1"\2></a>',
        s["content"])

# --- prev/next navigation inside each section ---
for idx, s in enumerate(sections):
    nav = '<div class="chapnav">'
    if idx > 0:
        p = sections[idx-1]; nav += f'<a href="#{p["id"]}">← {htmlmod.escape(p["title"])}</a>'
    if idx < len(sections)-1:
        n = sections[idx+1]; nav += f'<a href="#{n["id"]}">{htmlmod.escape(n["title"])} →</a>'
    nav += "</div>"
    s["content"] += nav

# --- top bar + detailed TOC ---
topbar_links = "".join(f'<a href="#{s["id"]}">{htmlmod.escape(s["title"])}</a>' for s in sections)
toc_items = ""
for s, subs in toc_data:
    toc_items += f'<li><a class="tocchap" href="#{s["id"]}">{htmlmod.escape(s["title"])}</a>'
    if subs:
        toc_items += "<ul>" + "".join(f'<li><a href="#{sid}">{htmlmod.escape(t)}</a></li>' for sid, t in subs) + "</ul>"
    toc_items += "</li>"

sections_html = "\n".join(f'<section class="chapbox" id="{s["id"]}">\n{s["content"]}\n</section>' for s in sections)

CSS = """
  @font-face{font-family:'Vazirmatn';src:url('fonts/Vazirmatn-Regular.woff2') format('woff2');font-weight:400;font-display:swap}
  @font-face{font-family:'Vazirmatn';src:url('fonts/Vazirmatn-Medium.woff2') format('woff2');font-weight:500;font-display:swap}
  @font-face{font-family:'Vazirmatn';src:url('fonts/Vazirmatn-Bold.woff2') format('woff2');font-weight:700;font-display:swap}
  html{scroll-behavior:smooth}
  body{font-family:'Vazirmatn',Tahoma,Verdana,sans-serif;background:#f4f6f8;color:#17202a;margin:0;line-height:1.9}
  header{background:#12355b;color:#fff;padding:28px 16px;text-align:center}
  header h1{margin:0 0 6px;font-size:23px} header p{margin:0;opacity:.93;font-size:14px}
  #progress{position:fixed;top:0;right:0;height:4px;background:#2e7d32;width:0;z-index:1001}
  .topbar{position:sticky;top:0;z-index:1000;background:#0d2440;color:#fff;display:flex;flex-wrap:wrap;gap:4px;align-items:center;padding:7px 10px;box-shadow:0 2px 8px rgba(0,0,0,.25)}
  .topbar a{color:#fff;text-decoration:none;font-size:13px;padding:5px 10px;border-radius:16px;background:rgba(255,255,255,.12);white-space:nowrap}
  .topbar a:hover{background:rgba(255,255,255,.3)}
  .topbar .search{margin-right:auto;display:flex;gap:4px;align-items:center}
  .topbar input{border:none;border-radius:8px;padding:6px 10px;font-family:inherit;font-size:13px;min-width:150px}
  .topbar button{border:none;border-radius:8px;padding:6px 12px;font-family:inherit;font-size:13px;background:#2e7d32;color:#fff;cursor:pointer}
  nav.toc{background:#fff;border:1px solid #dde3ea;border-radius:12px;padding:14px 22px;max-width:920px;margin:18px auto 0}
  nav.toc summary{font-size:17px;font-weight:bold;color:#12355b;cursor:pointer}
  nav.toc>details>ul{margin:10px 0 4px;padding-right:20px}
  nav.toc ul ul{padding-right:18px;font-size:13.5px}
  nav.toc a{color:#12355b;text-decoration:none} nav.toc a:hover{text-decoration:underline}
  nav.toc .tocchap{font-weight:bold}
  main{max-width:920px;margin:0 auto;padding:6px 14px 44px}
  section.chapbox{background:#fff;border:1px solid #dde3ea;border-radius:12px;padding:18px;margin:18px 0;scroll-margin-top:96px}
  h2.chap{font-size:21px;color:#12355b;border-bottom:3px solid #12355b;padding-bottom:8px;margin:0 0 14px;scroll-margin-top:96px}
  h2{font-size:18px;color:#12355b;margin:20px 0 8px;scroll-margin-top:96px}
  h3,h4{scroll-margin-top:96px}
  h3{font-size:16px;color:#17456e;margin:18px 0 6px}
  h4{font-size:14.5px;color:#17456e;margin:12px 0 4px}
  h3.subchap{font-size:17px;color:#12355b;border-bottom:2px solid #b9c9da;padding-bottom:5px}
  .pageanchor{scroll-margin-top:96px}
  .warn{background:#fdecea;border:1px solid #e57373;border-radius:10px;padding:12px 16px;margin:14px 0;font-size:14px}
  .caution{background:#fff4e0;border:1px solid #e6a817;border-radius:10px;padding:12px 16px;margin:14px 0;font-size:14px}
  .note{background:#e8f3ff;border:1px solid #7fb2e5;border-radius:10px;padding:12px 16px;margin:14px 0;font-size:14px}
  figure{margin:14px 0;text-align:center}
  figure img{max-width:100%;height:auto;border:1px solid #c9d2dd;border-radius:8px;background:#fff}
  figure img.pagerender{max-height:460px;width:auto;cursor:zoom-in}
  figcaption{font-size:13px;color:#52606d;margin-top:8px}
  ul,ol{margin:6px 0;padding-right:22px}
  code,.ltr{direction:ltr;unicode-bidi:embed;font-family:Consolas,monospace;background:#eef2f7;padding:1px 6px;border-radius:5px}
  table{border-collapse:collapse;width:100%;font-size:13.5px;margin:12px 0} td,th{border:1px solid #d5dde6;padding:7px 9px;text-align:right;vertical-align:top} th{background:#e3ecf5}
  table img{max-width:60px;height:auto}
  .chapnav{display:flex;justify-content:space-between;gap:10px;border-top:2px solid #dde3ea;margin-top:22px;padding-top:12px;flex-wrap:wrap}
  .chapnav a{display:inline-block;background:#12355b;color:#fff;text-decoration:none;font-weight:bold;padding:9px 16px;border-radius:10px;font-size:13.5px}
  .chapnav a:hover{background:#1d4e7a}
  #toTop{position:fixed;left:16px;bottom:16px;z-index:1000;background:#2e7d32;color:#fff;border:none;border-radius:50%;width:48px;height:48px;font-size:20px;cursor:pointer;box-shadow:0 3px 10px rgba(0,0,0,.3);display:none}
  footer{font-size:12.5px;color:#66788a;text-align:center;padding:0 16px 30px;max-width:920px;margin:0 auto}
  @media(max-width:640px){
    body{font-size:15px;line-height:1.85}
    header{padding:20px 12px} header h1{font-size:18px} header p{font-size:12.5px}
    .topbar{flex-wrap:wrap;padding:7px 8px}
    .topbar a{flex:0 0 auto;font-size:12.5px;padding:7px 12px;min-height:34px;display:inline-flex;align-items:center}
    .topbar .search{margin-right:0;flex:1 1 100%}
    .topbar input{flex:1;min-width:0;width:auto;font-size:16px}
    section.chapbox,h2.chap,h2,h3,h4,.pageanchor{scroll-margin-top:150px}
    nav.toc{margin:12px 10px 0;padding:12px 14px}
    nav.toc summary{font-size:15px}
    main{padding:2px 8px 36px}
    section.chapbox{padding:14px;margin:14px 0}
    h2.chap{font-size:18px} h3{font-size:15px}
    table{display:block;overflow-x:auto;max-width:100%;font-size:13px;-webkit-overflow-scrolling:touch}
    td,th{overflow-wrap:break-word}
    .chapnav a{flex:1 1 100%;text-align:center;padding:12px 16px;font-size:14px}
    #toTop{left:12px;bottom:12px;width:52px;height:52px}
    figure img.pagerender{max-height:340px}
    figcaption{font-size:12px}
  }
"""

JS = """
<script>
(function(){
  var bar=document.getElementById('progress'), btn=document.getElementById('toTop');
  function onScroll(){
    var h=document.documentElement, max=h.scrollHeight-h.clientHeight;
    bar.style.width=(max>0?(h.scrollTop/max*100):0)+'%';
    btn.style.display=h.scrollTop>600?'block':'none';
  }
  if(innerWidth<640){var det=document.querySelector('nav.toc details'); if(det)det.removeAttribute('open');}
  addEventListener('scroll',onScroll,{passive:true}); onScroll();
  btn.onclick=function(){scrollTo({top:0,behavior:'smooth'})};
  var inp=document.getElementById('q'), st=document.getElementById('qstatus');
  function go(){
    var q=inp.value.trim(); if(!q) return;
    if(window.find(q,false,false,true)){st.textContent='یافت شد — برای مورد بعدی دوباره جست‌وجو کنید';}
    else{st.textContent='یافت نشد: '+q; inp.focus();}
  }
  document.getElementById('qbtn').onclick=go;
  inp.addEventListener('keydown',function(e){if(e.key==='Enter'){e.preventDefault();go();}});
})();
</script>
"""

html_doc = f"""<!doctype html>
<html lang="fa" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ترجمه فارسی دفترچه راهنمای Agilent 240/280 Series AA (مدل 240FS)</title>
<style>{CSS}</style>
</head>
<body>
<div id="progress"></div>
<header>
  <h1>دفترچه راهنمای Agilent سری 240/280 AA — ترجمه فارسی کامل (همراه تصاویر)</h1>
  <p>ترجمه فارسی دفترچه کاربر Agilent 240/280 Series AA (شامل 240FS) — فصل‌های ۱ تا ۶: ایمنی، معرفی دستگاه، نصب، نرم‌افزار، شروع کار، نگهداری و عیب‌یابی</p>
</header>
<div class="topbar">
  {topbar_links}
  <span class="search"><input id="q" type="search" placeholder="جست‌وجو در متن ترجمه…"><button id="qbtn" type="button">بگرد</button><span id="qstatus" style="font-size:12px"></span></span>
</div>
<nav class="toc">
  <details open>
  <summary>فهرست کامل فصل‌ها و بخش‌ها (برای پرش سریع کلیک کنید)</summary>
  <ul>{toc_items}</ul>
  </details>
  <div class="note" style="margin-bottom:0">این ترجمه از روی دفترچه اصلی Agilent 240/280 Series AA User's Guide (نسخه 17) تهیه شده و تصاویر هر بخش از همان دفترچه برداشته شده‌اند. اصطلاحات فنی انگلیسی در داخل متن نگه داشته شده‌اند تا با دفترچه اصلی و نرم‌افزار SpectrAA تطبیق دقیق داشته باشد. روی شکل‌های صفحه کامل کلیک کنید تا در اندازه واقعی باز شوند. در صورت هر اختلاف، متن انگلیسی دفترچه و راهنمای داخل نرم‌افزار (کلید F1) ملاک است.</div>
</nav>
<main>
{sections_html}
</main>
<button id="toTop" title="برگشت به بالای صفحه">↑</button>
<footer>
  منبع: Agilent 240/280 Series AA User's Guide, Edition 17. این صفحه ترجمه فارسی آموزشی دفترچه است؛ اولویت با متن اصلی دفترچه، SpectrAA Help (F1) و دستورالعمل ایمنی آزمایشگاه شماست.
</footer>
{JS}
</body>
</html>
"""
out = os.path.join(base, "index.html")
open(out, "w", encoding="utf-8").write(html_doc)
print("index v2 written:", len(html_doc), "chars, figures:", len(re.findall(r"<img ", html_doc)), "sections:", len(sections))
