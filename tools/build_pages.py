#!/usr/bin/env python3
"""
Builds the separate About / Guide / Privacy / Terms pages in every language.
Called by build.py (run `python3 build.py`, not this file).

Every page re-uses the site's own CSS, header, footer and Contact popup, so it looks
like the rest of the site. Contact stays a popup on every page.
"""
import html
import json
import re
import sys

import build as B
import pages_text as P
import tools_text as TT
import seo_e as SE
import json as _json

SLUGS = B.PAGES
ALL = B.PAGES + TT.TOOLS          # every separate page (legal pages + tool pages)

# keys the Contact popup / header need at run time (current language only is shipped)
RUNTIME_KEY = re.compile(r"^(cf_|ci_|cl_|cp_|cs_|fb_)")
RUNTIME_EXTRA = {"f_contact", "lang", "light", "dark", "tolight", "todark"}

EXTRA_CSS = """
main{flex:1}
.doc{padding:28px 26px}
.doc h1{font-size:clamp(1.6rem,5vw,2.2rem);margin:0 0 14px}
.doc-back{margin:0 0 14px;font-size:.9rem}
.doc-back a{color:var(--mute);font-weight:700;text-decoration:none}
.doc-back a:hover{color:var(--brand);text-decoration:underline}
.doc .modal-body{padding:0;overflow:visible;font-size:1rem;line-height:1.7}
.doc .modal-body h3{font-size:1.1rem;margin:24px 0 6px}
.doc .modal-body h3:first-child{margin-top:4px}
.doc .modal-body a{color:var(--brand);font-weight:600}
a.brand{text-decoration:none;color:inherit}
@media(max-width:520px){.doc{padding:20px 16px}}
"""


def cut_block(src, marker):
    """Return the <div ...> block that starts at marker (balanced), as text."""
    i = src.index(marker)
    depth = 0
    for m in re.finditer(r"<div\b|</div>", src[i:]):
        depth += 1 if m.group(0).startswith("<div") else -1
        if depth == 0:
            return src[i:i + m.end()]
    sys.exit("unbalanced block at %r" % marker)


def pieces(src):
    css = re.search(r"<style>(.*?)</style>", src, re.S).group(1)
    footer = re.search(r"<footer class=\"site-footer\">.*?</footer>", src, re.S).group(0)
    contact = cut_block(src, '<div class="modal-overlay" id="contact-modal"')
    modal_js = re.search(r"<script>\n\(function\(\)\{\n  var cur=null,from=null;.*?</script>", src, re.S).group(0)
    form_js = re.search(r"<script>\n\(function\(\)\{\n  // Feedback form.*?</script>", src, re.S).group(0)
    year_js = re.search(r"<script>\(function\(\)\{var y=document\.getElementById\('ft-year'\).*?</script>", src, re.S).group(0)
    header_btns = re.search(r'<button class="theme[^"]*" id="theme".*?</button>', src, re.S).group(0)
    ads = re.search(r'<script async src="https://pagead2\.googlesyndication\.com[^>]*>\s*</script>', src).group(0)
    bg = re.search(r'<div class="bgfx".*?</div>\n<script>\(function\(\)\{var b=document\.querySelector\(.\.bgfx.\).*?</script>', src, re.S)
    ex = re.search(r'\.sw\{position:relative\}.*?(?=@media\(prefers-reduced-motion:reduce\)\{\.rcloud)', src, re.S)
    return dict(extra=ex.group(0) if ex else '', bg=bg.group(0) if bg else '', css=css, footer=footer, contact=contact, modal_js=modal_js, form_js=form_js,
                year_js=year_js, theme_btn=header_btns, ads=ads)


def plain(h):
    return html.unescape(re.sub(r"<[^>]+>", "", h)).strip()


def first_paragraph(body, limit=170):
    m = re.search(r"<p>(.*?)</p>", body, re.S)
    t = plain(m.group(1)) if m else ""
    if len(t) > limit:
        cut = t[:limit]
        stop = max(cut.rfind(c) for c in ".。!?！？।")
        t = cut[:stop + 1] if stop > 80 else cut.rsplit(" ", 1)[0] + "…"
    return t


def render_terms(lang):
    seg = P.TERMS[lang]
    out = []
    for kind, text in zip(P.KINDS, seg):
        if kind == "l":
            out.append("<ul>" + "".join("<li>%s</li>" % html.escape(x, quote=False) for x in text) + "</ul>")
            continue
        t = html.escape(text, quote=False)
        t = re.sub(r"@@(.*?)@@", lambda m: '<a href="/privacy/">%s</a>' % m.group(1), t)
        t = re.sub(r"##(.*?)##", lambda m: '<a href="#" data-modal="contact-modal" data-topic="other">%s</a>' % m.group(1), t)
        if kind == "u":
            out.append('<p class="updated">%s</p>' % t)
        elif kind == "h":
            out.append("<h3>%s</h3>" % t)
        else:
            out.append("<p>%s</p>" % t)
    return "\n".join(out)


def page_content(D, lang, slug):
    """-> (h1, description, body_html)"""
    i = P.LANGS.index(lang)
    if slug in TT.TOOLS:
        return TT.body(slug, lang, B.page_path(lang))
    if slug == "about":
        body = D["about_b"][i]
        return D["about_t"][i], first_paragraph(body), body
    if slug == "guide":
        body = D["guide_b"][i].replace('<a href="#" data-close>', '<a href="%s">' % B.page_path(lang))
        return D["guide_t"][i], first_paragraph(body), body
    if slug == "privacy":
        return D["f_privacy"][i], P.DESC["privacy"][i], D["privacy_b"][i]
    if slug == "terms":
        return D["f_terms"][i], P.DESC["terms"][i], render_terms(lang)
    sys.exit("unknown page " + slug)


def build_one(src, D, parts, lang, slug):
    i = P.LANGS.index(lang)
    t = lambda k: D[k][i]
    h1, desc, body = page_content(D, lang, slug)
    title = ("%s — %s" % (h1.replace("Randomly", "RandomlyNumber"), t("h1"))) if slug == "about" else ("%s | RandomlyNumber" % h1)
    url = B.page_url(lang, slug)
    esc = B.esc_attr
    # v54 SEO: richer titles/descriptions, fairness text, BreadcrumbList + WebApplication data
    if slug in SE.TITLE:
        title = SE.TITLE[slug][i]
        dd = SE.DESC.get(slug)
        if isinstance(dd, list): desc = dd[i]
        elif isinstance(dd, dict) and lang in dd: desc = dd[lang]
        g = '<p>%s <a href="%s">%s</a></p>' % (html.escape(SE.FAIR[i], quote=False), B.page_path(lang, "guide"), html.escape(D["guide_t"][i], quote=False))
        k = body.rfind("</div></article>")
        body = body[:k] + g + "\n" + body[k:]
    if slug == "guide" and lang in SE.GUIDE:
        desc = SE.GUIDE[lang]
    if slug == "guide":
        title = SE.GUIDE_TITLE[i] + SE.BRAND
    crumbs = [{"@type": "ListItem", "position": 1, "name": "RandomlyNumber", "item": B.page_url(lang)},
              {"@type": "ListItem", "position": 2, "name": h1, "item": url}]
    ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": crumbs}]
    if slug in SE.TITLE:
        ld.append({"@context": "https://schema.org", "@type": "WebApplication", "name": h1, "url": url, "description": desc,
                   "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any (web browser)", "browserRequirements": "Requires JavaScript",
                   "isAccessibleForFree": True, "inLanguage": lang, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
                   "publisher": {"@id": B.DOMAIN + "/#org"}})
    ldtags = "".join('<script type="application/ld+json">%s</script>\n' % _json.dumps(x, ensure_ascii=False).replace("</", "<\\/") for x in ld)

    hl = "".join('<link rel="alternate" hreflang="%s" href="%s">\n' % (l, B.page_url(l, slug)) for l in B.LANGS)
    hl += '<link rel="alternate" hreflang="x-default" href="%s">\n' % B.page_url("en", slug)
    alts = "".join('<meta property="og:locale:alternate" content="%s">\n' % B.OG_LOCALE[l] for l in B.LANGS if l != lang)

    dir_attr = ' dir="rtl"' if lang in B.RTL else ""
    head = f'''<!DOCTYPE html>
<html lang="{lang}"{dir_attr}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/svg+xml" href="/favicon.svg" sizes="any">
<link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/manifest.webmanifest">
<meta name="theme-color" content="#0e1020">
<script>(function(){{var t=null;try{{t=localStorage.getItem('randomly-theme2')}}catch(e){{}}if(t!=='light'&&t!=='dark')t='dark';document.documentElement.setAttribute('data-theme',t)}})()</script>
<title>{html.escape(title, quote=False)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">
<meta name="author" content="RithyVerse Studio">
<meta name="application-name" content="RandomlyNumber">
<link rel="canonical" href="{url}">
{hl}<meta property="og:type" content="website">
<meta property="og:site_name" content="RandomlyNumber">
<meta property="og:locale" content="{B.OG_LOCALE[lang]}">
{alts}<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{B.DOMAIN}/og-image.png">
<meta property="og:image:type" content="image/png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{B.DOMAIN}/og-image.png">
{ldtags}<style>{parts["css"]}</style>
<style>{EXTRA_CSS}{parts["extra"]}</style>
{parts["ads"]}
</head>
<body>
{parts["bg"]}
'''
    options = "".join('<option value="%s">%s</option>' % (l, l.upper()) for l in B.LANGS)
    header = ('<div class="wrap">\n<header><a class="brand" href="%s"><span class="logo">Randomly</span>'
              '</a>\n'
              '<div class="hbtns"><select class="theme lang" id="lang" autocomplete="off" aria-label="Language" title="Language" '
              'data-tra="aria-label:lang;title:lang">%s</select>%s</div></header>\n') % (B.page_path(lang), options, parts["theme_btn"])
    back = '<p class="doc-back tback"><a href="%s">%s</a></p>' % (B.page_path(lang), html.escape(P.BK_HOME[i], quote=False))
    if slug in TT.TOOLS:
        main = '<main>\n%s\n</main>\n</div>\n' % body.replace('<!--BACK-->', back)
    else:
        main = ('<main>\n<article class="card doc">\n<p class="doc-back"><a href="%s">%s</a></p>\n<h1>%s</h1>\n'
                '<div class="modal-body">\n%s\n</div>\n</article>\n</main>\n</div>\n') % (
            B.page_path(lang), html.escape(P.BK_HOME[i], quote=False), html.escape(h1, quote=False), body)

    # footer: links stay in this language; language links point at the same page in every language
    footer = parts["footer"]
    for s in ALL:
        footer = footer.replace('href="/%s/"' % s, 'href="%s"' % B.page_path(lang, s))
    links = []
    for l in B.LANGS:
        cur = ' aria-current="page"' if l == lang else ""
        links.append('<a href="%s" hreflang="%s" lang="%s"%s>%s</a>' % (B.page_path(l, slug), l, l, cur, B.NATIVE[l]))
    nav = '<nav class="ft-langs" aria-label="Language" data-tra="aria-label:lang">%s</nav>\n' % "".join(links)
    footer = footer.replace('<div class="ft-bottom">', nav + '<div class="ft-bottom">', 1)

    # contact popup: the privacy link inside it points at the real page
    contact = parts["contact"].replace('href="/privacy/"', 'href="%s"' % B.page_path(lang, "privacy"))

    S = {k: v[i] for k, v in D.items() if RUNTIME_KEY.match(k) or k in RUNTIME_EXTRA}
    S = {k: re.sub(r'href="/privacy/"', 'href="%s"' % B.page_path(lang, "privacy"), v) for k, v in S.items()}
    urls = {l: B.page_path(l, slug) for l in B.LANGS}
    runtime = ("<script>\nwindow.RL=(function(){var S=%s,lang=%s;return{t:function(k){return S[k]||k},"
               "cur:function(){return lang},loc:function(){return %s}}})();\n"
               "(function(){var root=document.documentElement,tb=document.getElementById('theme'),tl=document.getElementById('tlabel'),"
               "ls=document.getElementById('lang'),U=%s;\n"
               "function cur(){return root.getAttribute('data-theme')==='dark'?'dark':'light'}\n"
               "function paint(){var d=cur()==='dark',l=RL.t(d?'tolight':'todark');tb.setAttribute('aria-label',l);tb.title=l;"
               "tl.textContent=RL.t(d?'dark':'light');var mc=document.querySelector('meta[name=theme-color]');if(mc)mc.content=d?'#0e1020':'#f5f6fb'}\n"
               "tb.addEventListener('click',function(){var n=cur()==='dark'?'light':'dark';root.setAttribute('data-theme',n);"
               "try{localStorage.setItem('randomly-theme2',n)}catch(e){}paint()});paint();\n"
               "ls.value=RL.cur();ls.addEventListener('change',function(){location.href=U[ls.value]});\n"
               "window.addEventListener('pageshow',function(){ls.value=RL.cur()});\n})();\n</script>\n") % (
        json.dumps(S, ensure_ascii=False), json.dumps(lang), json.dumps(B.OG_LOCALE[lang].replace("_", "-")), json.dumps(urls))

    page = head + header + main + footer + "\n" + parts["year_js"] + "\n" + contact + "\n" + runtime + \
        parts["modal_js"] + "\n" + parts["form_js"] + "\n</body>\n</html>\n"
    page, n = B.translate_body(page, D, i)
    for s in ALL:                         # every link to a separate page stays in this language
        page = page.replace('href="/%s/"' % s, 'href="%s"' % B.page_path(lang, s))
    page = page.replace('<a href="/" data-tr="f_home"', '<a href="%s" data-tr="f_home"' % B.page_path(lang))
    return page, n


def build_all(src, D, out_dir):
    parts = pieces(src)
    for lang in B.LANGS:
        for slug in ALL:
            page, n = build_one(src, D, parts, lang, slug)
            dest = out_dir / B.page_path(lang, slug).strip("/") / "index.html"
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(page, encoding="utf-8")
            print("%-3s %-8s -> %-30s %6d bytes" % (lang, slug, dest.relative_to(out_dir.parent), len(page.encode("utf-8"))))


if __name__ == "__main__":
    sys.exit("Run  python3 build.py  (it builds everything, including these pages).")
