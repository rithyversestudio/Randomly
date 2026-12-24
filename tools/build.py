#!/usr/bin/env python3
"""
Build the per-language pages for randomlynumber.com.

  tools/template.html  ->  site/index.html        (English, at /)
                           site/fr/index.html     (French, at /fr/)
                           site/ru/index.html ... ja, fil, hi, de
                           site/<page>/index.html (About, Guide, Privacy, Terms in English)
                           site/<lang>/<page>/index.html (the same four pages in every language)
                           site/sitemap.xml
  tools/build_pages.py + tools/pages_text.py build the four separate pages.

Edit template.html (and its translation table D) as the single source of truth,
then run:   python3 build.py

Only the Python standard library is needed.
"""
import html
import json
import re
import sys
from datetime import date
from html.parser import HTMLParser
from pathlib import Path

import tools_text as TT

DOMAIN = "https://randomlynumber.com"
LANGS = ["en", "fr", "ru", "ja", "fil", "hi", "de", "es", "pt", "id", "ar"]          # same order as the arrays in D
OG_LOCALE = {"en": "en_US", "fr": "fr_FR", "ru": "ru_RU", "ja": "ja_JP",
             "fil": "fil_PH", "hi": "hi_IN", "de": "de_DE", "es": "es_ES", "pt": "pt_BR", "id": "id_ID", "ar": "ar_AR"}
NATIVE = {"en": "English", "fr": "Français", "ru": "Русский", "ja": "日本語",
          "fil": "Filipino", "hi": "हिन्दी", "de": "Deutsch", "es": "Español", "pt": "Português", "id": "Bahasa Indonesia", "ar": "العربية"}
RTL = {"ar"}                                                   # right-to-left languages

HERE = Path(__file__).resolve().parent
TEMPLATE = HERE / "template.html"
OUT = HERE.parent / "site"

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link",
        "meta", "param", "source", "track", "wbr"}


FAQ_ORDER = [1, 7, 8, 6, 4, 9, 10, 11, 2, 3, 12, 5, 13, 14, 15, 16, 17, 18]                      # same order as the FAQ on the page
TOOLS = TT.TOOLS                                              # extra tool pages (dice, coin-flip)
PAGES = ["about", "guide", "privacy", "terms"]               # separate pages (footer links), one per language


def page_path(lang, slug=""):
    base = "/" if lang == "en" else "/%s/" % lang
    return base + (slug + "/" if slug else "")


def page_url(lang, slug=""):
    return DOMAIN + page_path(lang, slug)


# --------------------------------------------------------------------------
# Translation table
# --------------------------------------------------------------------------
def load_dictionary(src):
    i = src.index("var D=") + len("var D=")
    j = src.index("},LS=[", i) + 1
    D = json.loads(src[i:j])
    for k, v in D.items():
        if len(v) != len(LANGS):
            sys.exit("Translation key %r has %d entries, expected %d" % (k, len(v), len(LANGS)))
    return D


# --------------------------------------------------------------------------
# Small helpers for editing the <head> as text (keeps every other byte intact)
# --------------------------------------------------------------------------
def esc_attr(v):
    return html.escape(v, quote=True)


def replace_one(text, pattern, repl, flags=0):
    new, n = re.subn(pattern, lambda m: repl(m) if callable(repl) else repl, text, flags=flags)
    if n != 1:
        sys.exit("Expected exactly one match for %r, found %d" % (pattern, n))
    return new


def set_meta(text, key, value):
    """Set content="" of <meta name|property="key" ...> (exactly one must exist)."""
    pat = r'<meta\s+(name|property)="%s"[^>]*>' % re.escape(key)
    return replace_one(text, pat, lambda m: '<meta %s="%s" content="%s">' % (m.group(1), key, esc_attr(value)))


# --------------------------------------------------------------------------
# Body translation: find every data-tr / data-trh / data-tra and splice in text
# --------------------------------------------------------------------------
class Finder(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=False)
        self.text = text
        self.line_starts = [0]
        for m in re.finditer("\n", text):
            self.line_starts.append(m.end())
        self.open = []      # open elements whose content we will replace
        self.edits = []     # (start, end, new_text) filled in later via callbacks
        self.found = []     # dicts describing what to replace

    def abs_pos(self):
        line, col = self.getpos()
        return self.line_starts[line - 1] + col

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        raw = self.get_starttag_text()
        start = self.abs_pos()
        end = start + len(raw)
        for o in self.open:
            if o["tag"] == tag and tag not in VOID:
                o["depth"] += 1
        if "data-tra" in d:
            self.found.append({"kind": "attr", "start": start, "end": end, "raw": raw, "spec": d["data-tra"]})
        for mode, attr in (("text", "data-tr"), ("html", "data-trh")):
            if attr in d and tag not in VOID:
                self.open.append({"tag": tag, "depth": 1, "key": d[attr], "mode": mode, "cstart": end})

    def handle_startendtag(self, tag, attrs):
        # <br/>, <input/> ... never carry translatable content
        if "data-tra" in dict(attrs):
            self.handle_starttag(tag, attrs)

    def handle_endtag(self, tag):
        for o in list(self.open):
            if o["tag"] == tag:
                o["depth"] -= 1
                if o["depth"] == 0:
                    self.found.append({"kind": o["mode"], "start": o["cstart"], "end": self.abs_pos(), "key": o["key"]})
                    self.open.remove(o)


def set_attr_in_tag(raw, name, value):
    pat = r'(\s)%s\s*=\s*("[^"]*"|\'[^\']*\'|[^\s>]+)' % re.escape(name)
    new_attr = '%s="%s"' % (name, esc_attr(value))
    if re.search(pat, raw):
        return re.sub(pat, lambda m: m.group(1) + new_attr, raw, count=1)
    return re.sub(r"\s*/?>$", lambda m: " " + new_attr + m.group(0).lstrip(), raw, count=1)


def translate_body(text, D, idx):
    f = Finder(text)
    f.feed(text)
    f.close()
    edits = []
    for item in f.found:
        if item["kind"] == "attr":
            raw = item["raw"]
            for pair in item["spec"].split(";"):
                attr, key = pair.split(":")
                if key not in D:
                    sys.exit("Missing translation key %r (data-tra)" % key)
                raw = set_attr_in_tag(raw, attr, D[key][idx])
            edits.append((item["start"], item["end"], raw))
        else:
            key = item["key"]
            if key not in D:
                sys.exit("Missing translation key %r" % key)
            val = D[key][idx]
            edits.append((item["start"], item["end"], html.escape(val, quote=False) if item["kind"] == "text" else val))
    edits.sort()
    for a, b in zip(edits, edits[1:]):
        if a[1] > b[0]:
            sys.exit("Overlapping translatable regions near offset %d" % b[0])
    for start, end, new in reversed(edits):
        text = text[:start] + new + text[end:]
    return text, len(edits)


# --------------------------------------------------------------------------
# One page
# --------------------------------------------------------------------------
def build_page(src, D, lang):
    idx = LANGS.index(lang)
    t = lambda k: D[k][idx]
    out = src

    out = replace_one(out, r'<html lang="[^"]*"', '<html lang="%s"%s' % (lang, ' dir="rtl"' if lang in RTL else ""))
    out = replace_one(out, r"<title>.*?</title>", "<title>%s</title>" % html.escape(t("title"), quote=False), re.S)
    out = set_meta(out, "description", t("desc"))
    out = set_meta(out, "og:title", t("title"))
    out = set_meta(out, "og:description", t("desc"))
    out = set_meta(out, "twitter:title", t("title"))
    out = set_meta(out, "twitter:description", t("desc"))
    out = set_meta(out, "og:url", page_url(lang))
    out = set_meta(out, "og:locale", OG_LOCALE[lang])

    # og:locale:alternate = every other language
    out = re.sub(r'<meta property="og:locale:alternate"[^>]*>\n?', "", out)
    alts = "".join('<meta property="og:locale:alternate" content="%s">\n' % OG_LOCALE[l] for l in LANGS if l != lang)
    out = replace_one(out, r'(<meta property="og:locale" [^>]*>\n)', lambda m: m.group(1) + alts)

    # canonical (self-referencing) + hreflang cluster, identical on every page
    out = replace_one(out, r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">' % page_url(lang))
    hl = "".join('<link rel="alternate" hreflang="%s" href="%s">\n' % (l, page_url(l)) for l in LANGS)
    hl += '<link rel="alternate" hreflang="x-default" href="%s">\n' % page_url("en")
    out = replace_one(out, r'(<link rel="canonical" href="[^"]*">\n)', lambda m: m.group(1) + hl)

    # FAQPage structured data in this language
    faq = {"@context": "https://schema.org", "@type": "FAQPage",
           "mainEntity": [{"@type": "Question", "name": t("q%d" % i),
                           "acceptedAnswer": {"@type": "Answer", "text": t("a%d" % i)}} for i in FAQ_ORDER]}
    out = replace_one(out, r'<script type="application/ld\+json">\{"@context": "https://schema\.org", "@type": "FAQPage".*?</script>',
                      '<script type="application/ld+json">%s</script>' % json.dumps(faq, ensure_ascii=False), re.S)

    # crawlable language links in the footer
    links = []
    for l in LANGS:
        cur = ' aria-current="page"' if l == lang else ""
        links.append('<a href="%s" hreflang="%s" lang="%s"%s>%s</a>' % (page_path(l), l, l, cur, NATIVE[l]))
    nav = '<nav class="ft-langs" aria-label="Language" data-tra="aria-label:lang">%s</nav>\n' % "".join(links)
    out = replace_one(out, r'(<div class="ft-bottom">)', lambda m: nav + m.group(1))

    # selected option in the header language picker
    out = replace_one(out, r'<option value="%s">' % lang, '<option value="%s" selected>' % lang)

    # translate every data-tr / data-trh / data-tra element
    out, n = translate_body(out, D, idx)

    # links to the separate pages (About, Guide, Terms, Privacy) stay inside this language
    for slug in PAGES + TOOLS:
        out = out.replace('href="/%s/"' % slug, 'href="%s"' % page_path(lang, slug))
    out = out.replace('<a href="/" data-tr="f_home"', '<a href="%s" data-tr="f_home"' % page_path(lang))
    return out, n


DROP_FROM_HOME = ("about_b", "guide_b", "privacy_b", "contact_b")   # long texts that now live on their own pages


def slim_home_dictionary(page):
    """The home page no longer shows these texts, so don't ship them inside its script."""
    i = page.index("var D=") + len("var D=")
    j = page.index("},LS=[", i) + 1
    D = json.loads(page[i:j])
    for k in DROP_FROM_HOME:
        D.pop(k, None)
    return page[:i] + json.dumps(D, ensure_ascii=False, separators=(",", ":")) + page[j:]


def build_sitemap():
    today = date.today().isoformat()
    rows = ['<?xml version="1.0" encoding="UTF-8"?>',
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for slug in [""] + PAGES + TOOLS:
        for l in LANGS:
            rows.append("  <url>")
            rows.append("    <loc>%s</loc>" % page_url(l, slug))
            rows.append("    <lastmod>%s</lastmod>" % today)
            for a in LANGS:
                rows.append('    <xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % (a, page_url(a, slug)))
            rows.append('    <xhtml:link rel="alternate" hreflang="x-default" href="%s"/>' % page_url("en", slug))
            rows.append("  </url>")
    rows.append("</urlset>")
    return "\n".join(rows) + "\n"


def main():
    src = TEMPLATE.read_text(encoding="utf-8").replace("\r\n", "\n")
    D = load_dictionary(src)
    for lang in LANGS:
        page, n = build_page(src, D, lang)
        page = slim_home_dictionary(page)
        dest = OUT / ("index.html" if lang == "en" else "%s/index.html" % lang)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(page, encoding="utf-8")
        print("%-3s -> %-22s %6d bytes, %d translated spots" % (lang, dest.relative_to(OUT.parent), len(page.encode("utf-8")), n))
    import build_pages
    build_pages.build_all(src, D, OUT)
    (OUT / "sitemap.xml").write_text(build_sitemap(), encoding="utf-8")
    print("sitemap.xml written (%d URLs)" % (len(LANGS) * (1 + len(PAGES) + len(TOOLS))))


if __name__ == "__main__":
    main()
