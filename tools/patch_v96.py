#!/usr/bin/env python3
"""v96 - smoother reveal "wave" (ring) + flash on phones. Patches site/ directly (like v83-v95; do NOT re-run build.py). Safe to run twice.
   python3 tools/patch_v96.py"""
import re, sys
from pathlib import Path
SITE = Path(__file__).resolve().parent.parent / "site"

OLD_PULSE = "function pulse(id){var e=$(id);e.classList.remove('go');void e.offsetWidth;e.classList.add('go')}"
NEW_PULSE = ("function pulse(id){var e=$(id);if((id==='ring'||id==='flash')&&e.animate){"
 "if(e._pa)e._pa.cancel();"
 "e._pa=id==='ring'?e.animate([{opacity:.9,transform:'scale(.3)'},{opacity:0,transform:'scale(2)'}],{duration:700,easing:'ease-out'})"
 ":e.animate([{opacity:0},{opacity:.95,offset:.18},{opacity:0}],{duration:550,easing:'ease-out'});return}"
 "e.classList.remove('go');void e.offsetWidth;e.classList.add('go')}")

SHAKE_RE = re.compile(r"function shake\(\)\{(?!if\(window\.matchMedia)")
SHAKE_NEW = "function shake(){if(window.matchMedia&&matchMedia('(hover:none)').matches)return;"

SPARKS_RE = re.compile(r"function sparks\(")
WRAP = "function sparks(){var a=arguments;requestAnimationFrame(function(){sparks0.apply(null,a)})}"

CSS = ('<style id="perf96">/* v96: the reveal "wave" (ring) and flash layers are promoted once, up front, instead of at the moment of the reveal; '
 'they play through the Web Animations API (no forced layout); sparks start on the next frame; no stage shake on touch screens */\n'
 '.ring,.flash{will-change:transform,opacity;backface-visibility:hidden}\n'
 '@media (hover:none){.stage.shk{animation:none!important}}\n</style>')

n = 0
for f in sorted(SITE.rglob("index.html")):
    s = f.read_text(encoding="utf-8")
    if OLD_PULSE not in s and 'id="perf96"' not in s:
        continue
    if 'id="perf96"' in s:
        print("already", f.relative_to(SITE)); continue
    s = s.replace(OLD_PULSE, NEW_PULSE, 1)
    s, k = SHAKE_RE.subn(SHAKE_NEW, s, count=1)
    if "function sparks0(" not in s:
        s, k2 = SPARKS_RE.subn("function sparks0(", s, count=1)
        if k2 != 1: sys.exit("sparks missing in %s" % f)
        # add wrapper right before the renamed function
        s = s.replace("function sparks0(", WRAP + "\nfunction sparks0(", 1)
    s = s.replace("</head>", CSS + "\n</head>", 1)
    f.write_text(s, encoding="utf-8"); n += 1; print("ok", f.relative_to(SITE))
print(n, "pages patched")
