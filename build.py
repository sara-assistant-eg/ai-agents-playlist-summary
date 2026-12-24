#!/usr/bin/env python3
"""Build index.html (site) and print.html (for PDF) from summary.md."""
import re, html, json, pathlib

ROOT = pathlib.Path(__file__).parent
md_text = (ROOT / "summary.md").read_text(encoding="utf-8")

# --- split off the title line and the source block -------------------------
lines = md_text.split("\n")

# Convert explicit anchor + heading pairs to HTML headings with ids
def heading_convert(text):
    out = []
    pending_anchor = None
    for ln in text.split("\n"):
        m = re.match(r'^<a id="([^"]+)"></a>\s*$', ln.strip())
        if m:
            pending_anchor = m.group(1)
            continue
        m2 = re.match(r'^(#{1,3})\s+(.*)$', ln)
        if m2:
            level = len(m2.group(1))
            title = m2.group(2).strip()
            hid = pending_anchor
            if not hid:
                hid = "s%d" % (len(out) + 1)
            pending_anchor = None
            out.append('<h%d id="%s">%s</h%d>' % (level, hid, title, level))
            continue
        out.append(ln)
    return "\n".join(out)

body_md = heading_convert(md_text)

# --- markdown -> html ------------------------------------------------------
import markdown
md = markdown.Markdown(extensions=["tables", "fenced_code", "sane_lists", "attr_list", "md_in_html"])
body_html = md.convert(body_md)

# callouts
body_html = body_html.replace('<p><strong>الفكرة في سطر:</strong>', '<p class="idea"><strong>الفكرة في سطر:</strong>')

# collect headings for nav
heads = re.findall(r'<h([12]) id="([^"]+)">(.*?)</h\1>', body_html)
nav = []
for level, hid, title in heads:
    clean = re.sub(r"<[^>]+>", "", title)
    nav.append({"level": int(level), "id": hid, "title": clean})

# build the in-page TOC table links already exist; add ids to h2 that came from markdown tables? fine.

SITE_CSS = r"""
:root{
  --bg:#faf7f2; --panel:#ffffff; --ink:#1c1a17; --muted:#6b6257;
  --line:#e7e0d4; --accent:#0f6b5c; --accent-soft:#e6f2ef; --warn:#8a4b00;
  --code-bg:#f3efe7; --radius:14px;
}
html[data-theme="dark"]{
  --bg:#14130f; --panel:#1c1a16; --ink:#eee8dd; --muted:#a79d8e;
  --line:#2e2a23; --accent:#5fd3b8; --accent-soft:#1d332e; --warn:#e0a45a;
  --code-bg:#221f19;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{
  margin:0;background:var(--bg);color:var(--ink);
  font-family:"IBM Plex Sans Arabic","Noto Sans Arabic","Segoe UI",Tahoma,sans-serif;
  line-height:1.95;font-size:17px;-webkit-font-smoothing:antialiased;
}
a{color:var(--accent);text-decoration:none;border-bottom:1px solid rgba(15,107,92,.25)}
a:hover{border-bottom-color:var(--accent)}
#progress{position:fixed;top:0;right:0;height:3px;background:var(--accent);width:0;z-index:50}
.wrap{display:grid;grid-template-columns:300px minmax(0,1fr);gap:0;max-width:1240px;margin:0 auto}
aside{
  position:sticky;top:0;height:100vh;overflow-y:auto;padding:28px 20px 40px;
  border-left:1px solid var(--line);background:var(--panel);
}
aside .brand{font-weight:700;font-size:1.02rem;line-height:1.5;margin-bottom:6px}
aside .sub{color:var(--muted);font-size:.82rem;margin-bottom:18px}
nav a{display:block;padding:6px 10px;border-radius:9px;color:var(--muted);font-size:.9rem;border:0;line-height:1.6}
nav a.lvl1{color:var(--ink);font-weight:600;margin-top:12px;font-size:.95rem}
nav a:hover{background:var(--accent-soft);color:var(--accent)}
nav a.active{background:var(--accent-soft);color:var(--accent);font-weight:600}
main{padding:44px 46px 90px;min-width:0}
.topbar{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin-bottom:26px}
.btn{
  display:inline-block;padding:8px 14px;border-radius:999px;border:1px solid var(--line);
  background:var(--panel);color:var(--ink);font-size:.86rem;cursor:pointer
}
.btn:hover{border-color:var(--accent);color:var(--accent)}
h1{font-size:2rem;line-height:1.5;margin:.2em 0 .4em;letter-spacing:-.2px}
h2{
  font-size:1.42rem;line-height:1.6;margin:2.2em 0 .7em;padding-top:.4em;
  border-top:1px solid var(--line)
}
h1 + h2{border-top:0;padding-top:0;margin-top:1.2em}
h3{font-size:1.12rem;margin:1.6em 0 .5em}
p{margin:.75em 0}
ul,ol{padding-right:1.4em;margin:.7em 0}
li{margin:.35em 0}
li::marker{color:var(--accent)}
strong{font-weight:700}
blockquote{
  margin:1.2em 0;padding:14px 18px;border-right:4px solid var(--accent);
  background:var(--accent-soft);border-radius:0 var(--radius) var(--radius) 0
}
p.idea{
  margin:1.1em 0;padding:12px 16px;background:var(--accent-soft);
  border-right:4px solid var(--accent);border-radius:0 10px 10px 0;font-size:1.02rem
}
table{
  width:100%;border-collapse:collapse;margin:1.2em 0;font-size:.93rem;
  background:var(--panel);border:1px solid var(--line);border-radius:var(--radius);overflow:hidden
}
th,td{padding:10px 12px;border-bottom:1px solid var(--line);text-align:right;vertical-align:top}
th{background:var(--accent-soft);font-weight:700;font-size:.9rem}
tr:last-child td{border-bottom:0}
code{
  background:var(--code-bg);padding:.12em .42em;border-radius:6px;
  font-family:"IBM Plex Mono",ui-monospace,Menlo,monospace;font-size:.86em;direction:ltr;display:inline-block
}
pre{background:var(--code-bg);padding:14px 16px;border-radius:var(--radius);overflow-x:auto;direction:ltr;text-align:left}
pre code{background:none;padding:0;display:block}
hr{border:0;border-top:1px solid var(--line);margin:2.4em 0}
.lead{
  background:var(--panel);border:1px solid var(--line);border-radius:var(--radius);
  padding:18px 20px;margin:0 0 8px
}
footer{margin-top:60px;color:var(--muted);font-size:.85rem;border-top:1px solid var(--line);padding-top:18px}
@media (max-width:920px){
  .wrap{grid-template-columns:1fr}
  aside{position:relative;height:auto;border-left:0;border-bottom:1px solid var(--line)}
  nav{max-height:260px;overflow:auto}
  main{padding:26px 18px 60px}
  body{font-size:16px}
}
@media print{
  aside,#progress,.topbar{display:none}
  .wrap{display:block;max-width:none}
  main{padding:0}
  body{font-size:11.5pt;line-height:1.75}
  h2{page-break-after:avoid}
  table,pre,blockquote{page-break-inside:avoid}
}
"""

PRINT_CSS = r"""
@page{size:A4;margin:16mm 15mm}
body{font-size:10.8pt;line-height:1.85;background:#fff;color:#111}
table{page-break-inside:auto;background:#fff}
tr{page-break-inside:avoid}
thead{display:table-header-group}
h2,h3{break-after:avoid}
p.idea,blockquote{break-inside:avoid}
main{padding:0}
"""

def nav_html():
    out = []
    for h in nav:
        cls = "lvl1" if h["level"] == 1 else "lvl2"
        out.append('<a class="%s" href="#%s">%s</a>' % (cls, h["id"], html.escape(h["title"])))
    return "\n".join(out)

def page(title, css, body, extra_head="", topbar="", aside=""):
    return f"""<!doctype html>
<html lang="ar" dir="rtl" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="تلخيص مفصّل لسلسلة AI Agents من الصفر للاحتراف: 18 فيديو، من الأساسيات والكود بـ Python و OpenAI Agents SDK لحد بناء AI Sales Agent على n8n.">
<meta property="og:title" content="{title}">
<meta property="og:type" content="article">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>{css}</style>
{extra_head}
</head>
<body>
<div id="progress"></div>
{aside}
{body}
<script>
const bar=document.getElementById('progress');
addEventListener('scroll',()=>{{
  const h=document.documentElement;
  const p=h.scrollTop/(h.scrollHeight-h.clientHeight||1);
  bar.style.width=(p*100)+'%';
}});
const links=[...document.querySelectorAll('nav a')];
const targets=links.map(a=>document.querySelector(a.getAttribute('href'))).filter(Boolean);
const io=new IntersectionObserver(es=>{{
  es.forEach(e=>{{
    if(e.isIntersecting){{
      links.forEach(l=>l.classList.remove('active'));
      const l=links.find(l=>l.getAttribute('href')==='#'+e.target.id);
      if(l){{l.classList.add('active');}}
    }}
  }});
}},{{rootMargin:'-10% 0px -80% 0px'}});
targets.forEach(t=>io.observe(t));
</script>
</body>
</html>
"""

# ---------- site ----------
aside_site = f"""<aside>
  <div class="brand">AI Agents من الصفر للاحتراف</div>
  <div class="sub">تلخيص مفصّل · 18 فيديو · ~2س 37د</div>
  <nav>{nav_html()}</nav>
</aside>"""

topbar = """<div class="topbar">
  <a class="btn" href="./ai-agents-playlist-summary.pdf" download>تحميل PDF</a>
  <a class="btn" href="./summary.md">النسخة Markdown</a>
  <a class="btn" href="https://youtube.com/playlist?list=PL9Qegr_MRNAE8b0L2yG7wG0cPB3FyDrUo" target="_blank" rel="noopener">البلاي ليست على يوتيوب</a>
  <button class="btn" id="theme">تبديل الوضع الليلي</button>
</div>"""

site_body = f'<div class="wrap">{aside_site}<main>{topbar}{body_html}</main></div>'
site_html = page("AI Agents من الصفر للاحتراف · تلخيص مفصّل", SITE_CSS, site_body,
                 extra_head="""<script>
document.addEventListener('DOMContentLoaded',()=>{
  const b=document.getElementById('theme'),r=document.documentElement;
  b.onclick=()=>{const d=r.getAttribute('data-theme')==='dark';r.setAttribute('data-theme',d?'light':'dark');b.textContent=d?'تبديل الوضع الليلي':'تبديل الوضع النهاري';};
});
</script>""")
(ROOT / "index.html").write_text(site_html, encoding="utf-8")

# ---------- print ----------
print_html = page("AI Agents من الصفر للاحتراف · تلخيص مفصّل", SITE_CSS + PRINT_CSS,
                  f'<div class="wrap"><main>{body_html}</main></div>')
(ROOT / "print.html").write_text(print_html, encoding="utf-8")

print("headings:", len(nav))
print("site bytes:", len(site_html))
