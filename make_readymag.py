#!/usr/bin/env python3
"""Creates the Readymag kit in ./readymag from the built site (run build.py first).

Readymag cannot import a website, but its Embed widget runs custom HTML/CSS/JS.
This script writes two stand-alone embed files (journal, newsletter).
Every image in them points at one placeholder address, which you replace once
with the real address of your hosted /assets folder (see readymag/README.md).
"""
import os, re, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.join(HERE, "docs"); OUT = os.path.join(HERE, "readymag")
PLACE = "https://YOUR-USERNAME.github.io/YOUR-REPO/assets/"
os.makedirs(OUT, exist_ok=True)
css = open(os.path.join(DOCS, "style.css"), encoding="utf-8").read().replace("url(assets/", f"url({PLACE}")
js = open(os.path.join(DOCS, "site.js"), encoding="utf-8").read()
fonts = re.search(r'<link href="(https://fonts.googleapis.com[^"]+)"', open(os.path.join(DOCS, "index.html"), encoding="utf-8").read()).group(1)

def page(title, body_class, body):
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{fonts}" rel="stylesheet">
<style>
{css}
</style></head>
<body class="{body_class}"><main>
{body}
</main>
<script>
{js}
</script></body></html>
'''

w = open(os.path.join(DOCS, "writing.html"), encoding="utf-8").read()
journal = w[w.index('<section class="w-hero">'):w.index('<noscript>')]
open(os.path.join(OUT, "embed-journal.html"), "w", encoding="utf-8").write(page("Personal writings", "writing", journal))

n = open(os.path.join(DOCS, "newsletter.html"), encoding="utf-8").read()
nl = n[n.index('<section class="hero nl-hero">'):n.index('</section>', n.index('<section class="hero nl-hero">')) + 10]
nl = nl.replace('src="assets/', f'src="{PLACE}')
open(os.path.join(OUT, "embed-newsletter.html"), "w", encoding="utf-8").write(page("Join the family", "home nl", nl))

keep = ["logo-pulsatilla.png","flower.png","newsletter-bg.jpg","nl-folder.jpg","nl-envelope.jpg","wc-left.jpg","toc-right.jpg","blank-right.jpg","paper-left.jpg","coil.svg"]
dst = os.path.join(OUT, "assets-for-readymag"); os.makedirs(dst, exist_ok=True)
for f in keep: shutil.copy(os.path.join(HERE, "assets", f), dst)
print("readymag kit written")
