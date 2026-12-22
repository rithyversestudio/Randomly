#!/usr/bin/env python3
"""One-time: merge the SEO / FAQ / Guide copy (seo_a/b/c.py) into template.html and build.py.
Run once from the tools/ folder:   python3 seo_apply.py     then   python3 build.py
Safe to re-run (it overwrites the same keys and rebuilds the same markup)."""
import html
import json
import re
import sys
from pathlib import Path

import seo_a, seo_b, seo_c

HERE = Path(__file__).resolve().parent
LANGS = ["en", "fr", "ru", "ja", "fil", "hi", "de", "es", "pt", "id", "ar"]
FAQ_ORDER = [1, 7, 8, 6, 4, 9, 10, 11, 2, 3, 12, 5, 13, 14, 15, 16]   # display + schema order
FAQ_SHOWN = 5                                                          # visible before "Show All FAQs"

T = {}
for m in (seo_a, seo_b, seo_c):
    T.update(m.T)
missing = [l for l in LANGS if l not in T]
if missing:
    sys.exit("missing languages: %s" % missing)

tpl = HERE / "template.html"
s = tpl.read_text(encoding="utf-8").replace("\r\n", "\n")
i = s.index("var D=") + 6
j = s.index("},LS=[", i) + 1
D = json.loads(s[i:j])


def esc(x):
    return html.escape(x, quote=False)


def guide_html(g):
    (intro, h_how, steps, h_range, p_range, h_true, p_true, h_fair, p_fair,
     h_uses, uses, h_tips, tips, h_anim, p_anim, h_good, p_good, link) = g
    assert len(steps) == 4 and len(uses) == 6 and len(tips) == 5
    ol = lambda items: "<ol>" + "".join("<li>%s</li>" % esc(x) for x in items) + "</ol>"
    ul = lambda items: "<ul>" + "".join("<li>%s</li>" % esc(x) for x in items) + "</ul>"
    h3 = lambda x: "<h3>%s</h3>" % esc(x)
    p = lambda x: "<p>%s</p>" % esc(x)
    return "".join([p(intro), h3(h_how), ol(steps), h3(h_range), p(p_range), h3(h_true), p(p_true),
                    h3(h_fair), p(p_fair), h3(h_uses), ul(uses), h3(h_tips), ul(tips),
                    h3(h_anim), p(p_anim), h3(h_good), p(p_good),
                    '<p><a href="#" data-close>%s</a></p>' % esc(link)])


def about_p2_html(x):
    assert x.count("[[") == 1 and x.count("]]") == 1, x
    return esc(x).replace("[[", '<a href="/guide/" data-page="guide">').replace("]]", "</a>")


NEW = {}                                   # key -> [11 values]
for l in LANGS:
    t = T[l]
    assert len(t["faq"]) == 10, l
    vals = {"desc": t["desc"], "about_p": t["about_p"], "about_p2": about_p2_html(t["about_p2"]),
            "r100_p": t["r100_p"], "r1k_p": t["r1k_p"], "r1m_p": t["r1m_p"],
            "q6": t["q6"], "a6": t["a6"], "faq_all": t["faq_all"], "faq_less": t["faq_less"],
            "guide_t": t["guide_t"], "guide_b": guide_html(t["guide"])}
    for n, (q, a) in enumerate(t["faq"], start=7):
        vals["q%d" % n], vals["a%d" % n] = q, a
    for k, v in vals.items():
        NEW.setdefault(k, {})[l] = v

for k, per in NEW.items():
    if k in D:
        arr = list(D[k])
    else:
        arr = [None] * len(LANGS)
    for l, v in per.items():
        arr[LANGS.index(l)] = v
    assert None not in arr, k
    D[k] = arr
for k, v in D.items():
    assert len(v) == len(LANGS), k

s = s[:i] + json.dumps(D, ensure_ascii=False) + s[j:]
en = {k: v[0] for k, v in D.items()}


def sub1(pattern, repl, text, flags=0):
    new, n = re.subn(pattern, lambda m: repl, text, flags=flags)
    if n != 1:
        sys.exit("pattern %r matched %d times" % (pattern, n))
    return new


# ---- homepage intro: second paragraph with a link to the Guide ---------------------------
s = re.sub(r'\n<p style="margin-top:8px" data-trh="about_p2">.*?</p>', "", s, flags=re.S)   # re-run safe
m = re.search(r'<p data-tr="about_p">.*?</p>', s, re.S)
s = s[:m.end()] + '\n<p style="margin-top:8px" data-trh="about_p2">%s</p>' % en["about_p2"] + s[m.end():]
# keep English text of the range cards in step with the dictionary
for key in ("r100_p", "r1k_p", "r1m_p"):
    m = re.search(r'<p data-tr="%s">.*?</p>' % key, s, re.S)
    s = s[:m.start()] + '<p data-tr="%s">%s</p>' % (key, esc(en[key])) + s[m.end():]

# ---- FAQ markup: first FAQ_SHOWN visible, the rest inside a collapsible block --------------
def det(n):
    return '<details><summary data-tr="q%d">%s</summary><p data-tr="a%d">%s</p></details>' % (
        n, esc(en["q%d" % n]), n, esc(en["a%d" % n]))

shown = "\n".join(det(n) for n in FAQ_ORDER[:FAQ_SHOWN])
extra = "\n".join(det(n) for n in FAQ_ORDER[FAQ_SHOWN:])
faq = ('<section class="faq" aria-labelledby="faq-h">\n'
       '<h2 id="faq-h" data-tr="faq_h">Frequently Asked Questions</h2>\n%s\n'
       '<div id="faq-extra" class="faq-extra">\n%s\n</div>\n'
       '<div class="faq-more"><button type="button" class="faq-toggle" id="faq-toggle" aria-expanded="false" '
       'aria-controls="faq-extra" hidden><span class="t-all" data-tr="faq_all">%s</span>'
       '<span class="t-less" data-tr="faq_less">%s</span></button></div>\n'
       '<script>(function(){var box=document.getElementById("faq-extra"),btn=document.getElementById("faq-toggle");'
       'if(!box||!btn)return;box.hidden=true;btn.hidden=false;'
       'btn.addEventListener("click",function(){var open=btn.getAttribute("aria-expanded")!=="true";'
       'box.hidden=!open;btn.setAttribute("aria-expanded",open?"true":"false");'
       'if(!open){var o=box.querySelectorAll("details[open]");for(var i=0;i<o.length;i++)o[i].removeAttribute("open");'
       'try{btn.scrollIntoView({block:"nearest"})}catch(e){}}});})();</script>\n'
       '</section>') % (shown, extra, esc(en["faq_all"]), esc(en["faq_less"]))
s = sub1(r'<section class="faq" aria-labelledby="faq-h">.*?</section>', faq, s, re.S)

# ---- CSS ------------------------------------------------------------------------------------
css = """.info .faq-more{text-align:center;margin-top:18px}
.faq-toggle{display:inline-flex;align-items:center;gap:8px;cursor:pointer;font:inherit;font-weight:700;font-size:.92rem;color:var(--ink);background:var(--field);border:1px solid var(--line);border-radius:999px;padding:9px 20px;transition:border-color .2s,color .2s,background .2s}
.faq-toggle[hidden]{display:none}
.faq-toggle:hover{border-color:var(--brand);color:var(--brand)}
.faq-toggle:focus-visible{outline:2px solid var(--brand);outline-offset:2px}
.faq-toggle::after{content:"";width:7px;height:7px;border-right:2px solid currentColor;border-bottom:2px solid currentColor;transform:translateY(-2px) rotate(45deg);transition:transform .2s}
.faq-toggle[aria-expanded="true"]::after{transform:translateY(2px) rotate(-135deg)}
.faq-toggle .t-less{display:none}
.faq-toggle[aria-expanded="true"] .t-all{display:none}
.faq-toggle[aria-expanded="true"] .t-less{display:inline}
"""
s = re.sub(r"\.info \.faq-more\{.*?\.faq-toggle\[aria-expanded=\"true\"\] \.t-less\{display:inline\}\n", "", s, flags=re.S)
k = s.index(".info .terms{border-top")
s = s[:k] + css + s[k:]
if ".modal-body ol{" not in s:
    a = ".modal-body ul{margin:0 0 8px;padding-left:1.2rem}"
    assert s.count(a) == 1
    s = s.replace(a, a + "\n.modal-body ol{margin:0 0 8px;padding-left:1.2rem}")
    a = "html[dir=rtl] .modal-body ul{padding-left:0;padding-right:1.2rem}"
    assert s.count(a) == 1
    s = s.replace(a, "html[dir=rtl] .modal-body ul,html[dir=rtl] .modal-body ol{padding-left:0;padding-right:1.2rem}")

# ---- structured data: English FAQPage in the template + runtime refresh ----------------------
ld = {"@context": "https://schema.org", "@type": "FAQPage",
      "mainEntity": [{"@type": "Question", "name": en["q%d" % n],
                      "acceptedAnswer": {"@type": "Answer", "text": en["a%d" % n]}} for n in FAQ_ORDER]}
s = sub1(r'<script type="application/ld\+json">\{"@context": "https://schema\.org", "@type": "FAQPage".*?</script>',
         '<script type="application/ld+json">%s</script>' % json.dumps(ld, ensure_ascii=False),
         s, re.S)
order_js = "[" + ",".join(str(n) for n in FAQ_ORDER) + "]"
item_js = "items.push({'@type':'Question',name:t('q'+i),acceptedAnswer:{'@type':'Answer',text:t('a'+i)}})"
s = sub1(r"(?:for\(var i=1;i<=\d+;i\+\+\)|\[[\d,]+\]\.forEach\(function\(i\)\{)items\.push\(\{'@type':'Question',name:t\('q'\+i\),acceptedAnswer:\{'@type':'Answer',text:t\('a'\+i\)\}\}\)(?:;|\}\);)",
         "%s.forEach(function(i){%s});" % (order_js, item_js), s)
tpl.write_text(s, encoding="utf-8")

# ---- build.py: schema uses the same question order ---------------------------------------------
b = HERE / "build.py"
src = b.read_text(encoding="utf-8")
if "FAQ_ORDER" not in src:
    src = src.replace("PAGES = [\"about\", \"guide\", \"privacy\", \"terms\"]",
                      "FAQ_ORDER = %s                      # same order as the FAQ on the page\nPAGES = [\"about\", \"guide\", \"privacy\", \"terms\"]" % FAQ_ORDER, 1)
    old = '"acceptedAnswer": {"@type": "Answer", "text": t("a%d" % i)}} for i in range(1, 7)]}'
    assert old in src
    src = src.replace(old, '"acceptedAnswer": {"@type": "Answer", "text": t("a%d" % i)}} for i in FAQ_ORDER]}')
    b.write_text(src, encoding="utf-8")
print("template.html and build.py updated; now run:  python3 build.py")
