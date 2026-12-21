#!/usr/bin/env python3
"""Builds the static site into ./docs.

Edit the text and settings in content.py, put images in ./assets,
then run:  python3 build.py   (needs: pip install pillow)
The finished site is in ./docs (index.html is the landing page).
"""
import os, html, shutil
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "docs")
ASSETS = os.path.join(HERE, "assets")
os.makedirs(os.path.join(OUT, "work"), exist_ok=True)
shutil.copytree(ASSETS, os.path.join(OUT, "assets"), dirs_exist_ok=True)
for f in ("style.css", "site.js"):
    shutil.copy(os.path.join(HERE, "static", f), os.path.join(OUT, f))
open(os.path.join(OUT, ".nojekyll"), "w").close()

from content import *

# ---------------------------------------------------------------- helpers
def esc(s): return html.escape(s, quote=True)

def dims(name):
    with Image.open(os.path.join(ASSETS, name)) as im:
        return im.size

def img(name, alt, root, cls="", lazy=True):
    w, h = dims(name)
    return (f'<img src="{root}assets/{name}" alt="{esc(alt)}" width="{w}" height="{h}"'
            f'{" loading=\"lazy\"" if lazy else ""}{f" class=\"{cls}\"" if cls else ""}>')

def alt_for(name):
    return name.rsplit(".", 1)[0].replace("-", " ")

NAV_BRAND = [("House of Pulsatilla", "house.html"), ("Gallery", "gallery.html"), ("Library", "library.html"), ("About", "about.html")]
NAV_PERSONAL = [("Information", "information.html"), ("Archive", "archive.html"), ("Sketches", "sketches.html"), ("Writing", "writing.html")]

FLOWER = '<img class="flower-svg" src="{root}assets/flower.png" alt="" width="64" height="61">'

def head(title, root, desc, body_class=""):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{root}assets/clothesline-closing.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300;0,9..144,400;0,9..144,500;1,9..144,300;1,9..144,400&family=EB+Garamond:ital,wght@0,400;0,500;1,400&family=Pinyon+Script&family=Karla:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}style.css">
</head>
<body class="{body_class}">
<a class="skip" href="#main">Skip to content</a>
'''

def header(root, current):
    def items(lst):
        return "\n".join(
            f'<li><a href="{root}{href}"{" aria-current=\"page\"" if label == current else ""}>{label}</a></li>'
            for label, href in lst)
    flower_cur = ' aria-current="page"' if current == "Home" else ""
    personal = current in [l for l, _ in NAV_PERSONAL]
    logo_html = "" if personal else f'<a class="logo" href="{root}index.html" aria-label="Pulsatilla, home"><img src="{root}assets/logo-pulsatilla.png" alt="Pulsatilla" width="1249" height="226"></a>'
    bag_html = '<span></span>' if personal else f'''<a class="bag" href="{SHOP}" target="_blank" rel="noopener" aria-label="Pulsatilla shop (in process)">
    <svg viewBox="0 0 24 28" width="22" height="26" fill="none" stroke="currentColor" stroke-width="1.3"><path d="M4 8h16v17H4z"/><path d="M8.5 8V6a3.5 3.5 0 0 1 7 0v2"/></svg>
    <span class="bag-note">shop, in process</span>
  </a>'''
    return f'''<header class="site-header" id="top">
  <button class="menu-btn" aria-label="Open menu" aria-expanded="false" aria-controls="menu"><span></span><span></span></button>
  <div class="brand{" brand-bare" if personal else ""}">
    {logo_html}
    <p class="dateline"><span class="city">Berlin</span><span class="bar"> | </span><time id="date"></time></p>
  </div>
  {bag_html}
</header>
<div class="scrim" hidden></div>
<nav class="menu" id="menu" aria-label="Main menu" aria-hidden="true">
  <button class="menu-close" aria-label="Close menu"><svg viewBox="0 0 24 24" width="26" height="26" stroke="currentColor" stroke-width="1.2"><path d="M4 4l16 16M20 4L4 20"/></svg></button>
  <ul class="menu-brand">
    <li class="flower"><a href="{root}index.html" aria-label="Home"{flower_cur}>{FLOWER.replace("{root}", root)}</a></li>
{items(NAV_BRAND)}
  </ul>
  <ul class="menu-personal">
{items(NAV_PERSONAL)}
  </ul>
  <ul class="menu-small">
    <li><a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram</a></li>
  </ul>
</nav>
<main id="main">
'''

def footer(root):
    return f'''</main>
<footer class="site-footer">
  <div class="foot-col">
    <h2>Contact</h2>
    <ul>
      <li><button class="copy-email" data-email="{EMAIL}">Copy email</button></li>
      <li><a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram</a></li>
    </ul>
  </div>
  <div class="foot-col">
    <h2>Links</h2>
    <ul>
      <li><a href="{SHOP}" target="_blank" rel="noopener">Pulsatilla shop</a></li>
      <li><a href="{root}archive.html">Archive</a></li>
      <li><a href="{root}library.html">Library</a></li>
    </ul>
  </div>
  <p class="foot-meta"><time id="clock"></time><br>Berlin<br>Paula Dreger © 2026</p>
</footer>
<script src="{root}site.js"></script>
</body>
</html>
'''

def footer_min(root):
    return f'''</main>
<script src="{root}site.js"></script>
</body>
</html>
'''

def write(path, content):
    with open(os.path.join(OUT, path), "w", encoding="utf-8") as f:
        f.write(content)

def entry_images(p, root):
    cells = []
    for n in p["landing"]:
        w, h = dims(n)
        cells.append(f'<a class="cell" style="flex-grow:{w / h:.3f}" href="{root}work/{p["slug"]}.html" tabindex="-1" aria-hidden="true">{img(n, alt_for(n), root)}</a>')
    return '<div class="strip">' + "".join(cells) + '</div>'

def entry(p, root, link_root=None):
    link = f'{root}work/{p["slug"]}.html'
    return f'''<article class="entry reveal">
  <div class="entry-meta"><strong>{esc(p["date"])}</strong><br>{esc(p["type"])}</div>
  <div class="entry-title"><a href="{link}"><strong>{esc(p["title"])}</strong></a><br>{esc(" · ".join(p["tags"]))}</div>
  <p class="entry-text">{esc(p["short"])}</p>
</article>
{entry_images(p, root)}
'''

# ---------------------------------------------------------------- pages
def page_home():
    root = ""
    hero = "clothesline-closing.jpg"
    parts = [head("Pulsatilla — handmade slow fashion", root,
                  "Pulsatilla is a handmade slow fashion label by Paula Dreger in Berlin. Clothes made from what already exists.", "home"),
             header(root, "Home")]
    parts.append(f'''<section class="hero">
  <a class="hero-link" href="newsletter.html" aria-label="Open the newsletter page">
    <img src="assets/{hero}" alt="Paula standing among hand-dyed cloth drying on a line" width="{dims(hero)[0]}" height="{dims(hero)[1]}">
  </a>
</section>
''')
    parts.append(footer_min(root))
    write("index.html", "".join(parts))

def page_newsletter():
    root = ""
    hero = "newsletter-bg.jpg"
    live = ' action="' + esc(NEWSLETTER_ACTION) + '"' if NEWSLETTER_ACTION else ""
    parts = [head("Flowering letters — Pulsatilla", root,
                  "Flowering letters from Pulsatilla, filled with art, love and inspiration.", "home nl"),
             header(root, "Home")]
    parts.append(f'''<section class="hero nl-hero">
  <img class="nl-bg" src="assets/{hero}" alt="" width="1922" height="1082">
  <div class="nl-stage">
    <img class="nl-folder" src="assets/nl-folder.jpg" alt="A pink folder holding a letter: Receive love letters, reminding you of the arts, the arts in colours, simple interactions, a word, a piece of clothing. Your life is art and you are the artist." width="1136" height="1562">
    <div class="nl-env">
      <img src="assets/nl-envelope.jpg" alt="A pink envelope sealed with a flower" width="1143" height="828">
      <form class="nl-form" method="post"{live} data-live="{1 if NEWSLETTER_ACTION else 0}" data-email="{esc(EMAIL)}" novalidate>
        <label class="sr" for="nl-email">Email address</label>
        <input id="nl-email" name="email" type="email" placeholder="Your email" autocomplete="email" required>
        <button type="submit">Join</button>
      </form>
      <p class="nl-status" role="status" aria-live="polite"></p>
    </div>
  </div>
</section>
''')

    parts.append(footer_min(root))
    write("newsletter.html", "".join(parts))

def page_house():
    root = ""
    parts = [head("House of Pulsatilla — Paula Dreger", root,
                  "The story of Pulsatilla: where it began, how a piece is made, and the places and people behind it.", "house"),
             header(root, "House of Pulsatilla")]
    parts.append(f'<section class="statement reveal"><p>{esc(STATEMENT)}</p></section>')
    parts.append('<section class="work" aria-label="Selected work">')
    for p in PROJECTS:
        parts.append(entry(p, root))
    parts.append('</section>')
    li = "".join(f"<li>{esc(t)}</li>" for t in STEPS)
    parts.append(f'<section class="steps reveal"><h2>How a Pulsatilla piece comes to be</h2><ol>{li}</ol></section>')
    parts.append('<aside class="quote-slot reveal" aria-label="Quote placeholder"><p>Your quote goes here.</p></aside>')
    parts.append(footer(root))
    write("house.html", "".join(parts))

def page_archive():
    root = ""
    rows = "\n".join(
        f'<li><a class="arow" href="work/{p["slug"]}.html"><span class="a-title">{esc(p["title"])}</span><span class="a-tags">{esc(" · ".join(p["tags"]))}</span><span class="a-type">{esc(p["type"])}</span><span class="a-date">{esc(p["date"])}</span></a></li>'
        for p in PROJECTS)
    out = [head("Archive — Paula Dreger", root, "Everything Paula Dreger has made, in one list.", "list"), header(root, "Archive")]
    out.append(f'''<section class="page-head"><h1>Archive</h1><p>Everything I've made so far, in one list. Open any row for the story, the process and the pictures.</p></section>
<ul class="archive-list">
{rows}
</ul>''')
    out.append(footer(root))
    write("archive.html", "".join(out))

def page_project(i, p):
    root = "../"
    nxt = PROJECTS[(i + 1) % len(PROJECTS)]
    imgs = []
    for n in p["images"]:
        w, h = dims(n)
        cls = "wide" if w / h > 1.15 else ("tall" if w / h < 0.85 else "mid")
        imgs.append(f'<figure class="pimg {cls}">{img(n, alt_for(n), root)}</figure>')
    steps = ""
    if p.get("steps"):
        li = "".join(f"<li>{esc(s)}</li>" for s in p["steps"])
        steps = f'<section class="steps"><h2>How a piece comes to be</h2><ol>{li}</ol></section>'
    shop = f'<p class="shop-note"><a href="{SHOP}" target="_blank" rel="noopener">Pulsatilla shop, in process</a></p>' if p.get("shop") else ""
    body = "".join(f"<p>{esc(t)}</p>" for t in p["body"])
    out = [head(f'{p["title"]} — Paula Dreger', root, p["short"], "project"), header(root, "House of Pulsatilla")]
    out.append(f'''<section class="project-head">
  <h1>{esc(p["title"])}</h1>
  <dl class="facts">
    <div><dt>Date</dt><dd>{esc(p["date"])}</dd></div>
    <div><dt>Type</dt><dd>{esc(p["type"])}</dd></div>
    <div><dt>Made with</dt><dd>{esc(", ".join(p["tags"]))}</dd></div>
  </dl>
  <div class="project-text">{body}{shop}</div>
</section>
<section class="pimgs">{"".join(imgs)}</section>
{steps}
<nav class="next" aria-label="Next project"><a href="{nxt["slug"]}.html"><span>Next</span><strong>{esc(nxt["title"])}</strong></a><a class="back" href="../archive.html">All work</a></nav>''')
    out.append(footer(root))
    write(f'work/{p["slug"]}.html', "".join(out))

def page_gallery():
    root = ""
    items = "".join(f'<figure><button class="lb-open" type="button" aria-label="View larger">{img(n, alt_for(n), root)}</button></figure>' for n in GALLERY)
    out = [head("Gallery — Paula Dreger", root, "Images from Paula Dreger's life and work.", "gallery"), header(root, "Gallery")]
    out.append(f'<section class="masonry reveal">{items}</section>')
    out.append(footer(root))
    write("gallery.html", "".join(out))

def page_sketches():
    root = ""
    items = "".join(f'<figure><button class="lb-open" type="button" aria-label="View larger">{img(n, alt_for(n), root)}</button></figure>' for n in SKETCHES)
    out = [head("Sketches — Paula Dreger", root, "Sketchbook pages, watercolours and skirt ideas.", "sketches"), header(root, "Sketches")]
    out.append(f'''<section class="page-head"><h1>Sketches</h1><p>Sketchbook pages, watercolours, colour tests and the early ideas for each skirt.</p></section>
<section class="masonry masonry-2 reveal">{items}</section>''')
    out.append(footer(root))
    write("sketches.html", "".join(out))

ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]

def page_writing():
    root = ""
    items, tpls, plain = [], [], []
    for n, (date, title, line, paras) in enumerate(WRITING):
        items.append(f'<li><button class="toc-item" data-open="{n}"><span class="toc-no">{ROMAN[n]}.</span><span class="toc-main"><span class="toc-title">{esc(title)}</span><span class="toc-line">{esc(line)}</span></span><span class="toc-date">{esc(date)}</span></button></li>')
        ps = "".join(f"<p>{esc(t)}</p>" for t in paras)
        tpls.append(f'<template id="t-a{n}-l"><div class="art-l"><p class="art-date">{esc(date)}</p><h2>{esc(title)}</h2><p class="art-line">{esc(line)}</p><button class="art-back" data-open="index">&larr; Table of contents</button></div></template>'
                    f'<template id="t-a{n}-r"><div class="art-r">{ps}</div></template>')
        plain.append(f'<article><h2>{esc(title)}</h2><p><em>{esc(date)}</em></p>{ps}</article>')
    out = [head("Personal writings — Paula Dreger", root, "Journal entries and essays by Paula Dreger.", "writing"), header(root, "Writing")]
    out.append(f'''<section class="w-hero"><h1 class="script">Personal writings</h1></section>
<section class="book-wrap" aria-label="Journal">
  <div class="book" id="book" data-state="index">
    <div class="pg pg-l" id="pgL"></div>
    <div class="pg pg-r" id="pgR"><ol class="toc">{"".join(items)}</ol></div>
    <div class="leaves" id="leaves" aria-hidden="true"></div>
    <div class="binding" aria-hidden="true"></div>
  </div>
</section>
{"".join(tpls)}
<noscript><section class="w-plain">{"".join(plain)}</section></noscript>''')
    out.append(footer(root))
    write("writing.html", "".join(out))

def page_library():
    root = ""
    chips = "".join(f'<button class="chip{" on" if c == "All" else ""}" data-f="{c}">{c}</button>' for c in ["All", "Watch", "Read", "Listen", "Visit", "Use"])
    rows = "".join(f'<article class="lrow" data-k="{k}"><p class="l-kind">{k}</p><h2>{esc(t)}</h2><p>{esc(d)}</p></article>' for k, t, d in LIBRARY)
    out = [head("Library — Paula Dreger", root, "Sources, inspiration, places and tools. A shared library.", "library"), header(root, "Library")]
    out.append(f'''<section class="page-head center"><h1>Put me on</h1><p>Sources and inspiration I can't keep all in one place. Things to read, places to visit, tools to use. Films and music will arrive here too.</p></section>
<div class="chips" role="group" aria-label="Filter library">{chips}</div>
<section class="library-list">{rows}</section>''')
    out.append(footer(root))
    write("library.html", "".join(out))

def page_about():
    root = ""
    ps = "".join(f"<p>{esc(t)}</p>" for t in ABOUT_PARAS[:3])
    out = [head("About Pulsatilla — Paula Dreger", root, "What Pulsatilla is, and why it exists.", "about"), header(root, "About")]
    out.append(f'''<section class="about-hero">
  {img("pink-skirts-walking.jpg", "Two friends walking along a beach in Pulsatilla skirts", root, lazy=False)}
</section>
<section class="about-text">
  <h1>What Pulsatilla is</h1>
  {ps}
  <p class="about-line">{esc(ABOUT_PARAS[3])}</p>
  <p><a class="text-link" href="{SHOP}" target="_blank" rel="noopener">Visit the shop, in process</a></p>
</section>''')
    out.append(footer(root))
    write("about.html", "".join(out))

def page_info():
    root = ""
    ps = "".join(f"<p>{esc(t)}</p>" for t in INFO_PARAS)
    out = [head("Information — Paula Dreger", root, "About Paula Dreger and where to find her.", "page-info"), header(root, "Information")]
    out.append(f'''<section class="info">
  <figure class="info-portrait">
    <img class="portrait" src="assets/portrait.png" alt="Portrait of Paula Dreger" width="640" height="426">
    <figcaption><time id="infotime"></time> · Berlin</figcaption>
  </figure>
  <div class="info-text">{ps}
    <dl class="info-contact">
      <div><dt>Contact</dt><dd><button class="copy-email" data-email="{EMAIL}">Copy email</button><br><a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram</a></dd></div>
      <div><dt>Links</dt><dd><a href="{SHOP}" target="_blank" rel="noopener">Pulsatilla shop</a><br><a href="archive.html">Archive</a></dd></div>
    </dl>
  </div>
</section>''')
    out.append(footer(root))
    write("information.html", "".join(out))

page_home(); page_newsletter(); page_house(); page_archive(); page_gallery(); page_sketches(); page_writing(); page_library(); page_about(); page_info()
for i, p in enumerate(PROJECTS):
    page_project(i, p)
print("built", len(PROJECTS) + 10, "pages")
