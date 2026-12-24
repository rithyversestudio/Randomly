#!/usr/bin/env python3
"""v81 - adds the Full screen button + immersive mode to every built page that has the animation card
(home page and Dice / Coin Flip / Cup Shuffle, all 11 languages). Idempotent: re-running replaces the old block.
Order:  python3 tools/build.py && python3 tools/add_articles.py && python3 tools/add_fullscreen.py"""
import os, re, json, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fullscreen import CSS, JS, LABELS

SITE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "site")
js = JS.replace("%LABELS%", json.dumps(LABELS, ensure_ascii=False))
RX_CSS = re.compile(r'<style id="fs-css">.*?</style>\s*', re.S)
RX_JS = re.compile(r'<script id="fs-js">.*?</script>\s*', re.S)
n = 0
for root, _, files in os.walk(SITE):
    if "index.html" not in files:
        continue
    p = os.path.join(root, "index.html")
    s = open(p, encoding="utf-8").read()
    if 'class="card res' not in s:
        continue
    s = s.replace('Math.min(104,sw*.84)', 'Math.min(104*(window.FSK||1),sw*.84)')   # cups grow in full screen (also in tool_ui.py)
    s = RX_CSS.sub("", s)
    s = RX_JS.sub("", s)
    s = s.replace("</head>", '<style id="fs-css">' + CSS + "</style>\n</head>", 1)
    s = s.replace("</body>", '<script id="fs-js">' + js + "</script>\n</body>", 1)
    open(p, "w", encoding="utf-8").write(s)
    n += 1
print("full screen added to", n, "pages")
