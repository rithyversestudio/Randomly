#!/usr/bin/env python3
"""
Adds the English Articles section, a real Contact page and a longer About page
to the built site.   Run AFTER build.py:

    python3 tools/build.py && python3 tools/add_articles.py

What it does (safe to run more than once):
  * site/articles/index.html and site/articles/<slug>/index.html  (11 articles, English)
  * site/contact/index.html                                       (visible email + contact form link)
  * replaces the text of site/about/index.html with a longer English About page
  * adds "Articles" and "Contact details" links to the footer of EVERY page (all languages)
  * adds an "Articles and guides" block to the English home page
  * English Dice / Coin Flip / Cup Shuffle pages get a longer text block (tools/tools_extra_text.py)
  * ALL tool pages (11 languages) get the "Help shape Randomly" box, copied from each language's home page
  * appends the new URLs to site/sitemap.xml

Article texts live in tools/articles_text.py.  Only the Python standard library is needed.
"""
import html
import json
import re
from pathlib import Path

import articles_text as AT
import tools_extra_text as TX

HERE = Path(__file__).resolve().parent
SITE = HERE.parent / "site"
DOMAIN = "https://randomlynumber.com"
TODAY = "2026-10-12"
TODAY_LONG = "October 12, 2026"
EMAIL = "rithyversestudio@gmail.com"
LANGS = ["fr", "ru", "ja", "fil", "hi", "de", "es", "pt", "id", "ar"]

# --------------------------------------------------------------------------------------
# Page texts
# --------------------------------------------------------------------------------------
ABOUT_BODY = """
<p>Randomly is a free random number generator made by RithyVerse Studio. You choose a minimum and a maximum (anything from 1 to 1,000,000), pick a reveal style, and get a random whole number in a few seconds. There is nothing to install and no account to create, and it works on phones, tablets and computers, in light or dark mode.</p>

<h3>Why we built it</h3>
<p>Plenty of websites can print a random number. We wanted one that is fair, fast and also enjoyable to use. Picking who goes first in a game, calling on a student, drawing a giveaway winner or settling a small argument should take a few seconds and leave nobody doubting the result. So Randomly combines a carefully fair way of choosing the number with reveal animations that make the moment more fun: a wheel, a mystery crate, a number machine, a card draw and a cloud rain.</p>

<h3>How we keep it fair</h3>
<p>Numbers are generated in your own browser with the Web Crypto API, which draws on your device's cryptographically secure random source. To turn the raw random bits into a number in your range without favouring any value, the generator uses rejection sampling. This avoids a subtle problem called modulo bias, and it means every whole number in your range, including both endpoints, is equally likely. The number is chosen before any animation starts, so the animation only reveals the result and can never change it. You can read the full explanation in <a href="/articles/how-random-number-generators-work/">How Random Number Generators Work</a>.</p>

<h3>Private by design</h3>
<p>The minimum and maximum you enter and the numbers you draw are processed on your device. They are not sent to our servers or stored by us. The site remembers a few preferences, such as your language, theme and sound setting, in your browser's local storage so you do not have to set them again. Our <a href="/privacy/">Privacy Policy</a> explains this, along with how advertising and cookies work on the site.</p>

<h3>What you can do on Randomly</h3>
<ul>
<li><strong>Random number generator:</strong> any range from 1 to 1,000,000, with a No repeats option and a list of recent draws.</li>
<li><strong><a href="/dice/">Dice roller:</a></strong> realistic 3D dice that tumble and land, with several dice types.</li>
<li><strong><a href="/coin-flip/">Coin flip:</a></strong> a spinning 3D coin with a fair 50/50 result and running totals.</li>
<li><strong><a href="/cup-shuffle/">Number cup shuffle:</a></strong> hide numbers under 2 to 10 cups, watch them shuffle and pick one.</li>
<li><strong><a href="/guide/">Guide</a> and <a href="/articles/">Articles:</a></strong> plain-English explanations of randomness, probability, fair draws and classroom ideas.</li>
</ul>

<h3>Available in 11 languages</h3>
<p>Randomly is available in English, French, Russian, Japanese, Filipino, Hindi, German, Spanish, Brazilian Portuguese, Indonesian and Arabic (with right-to-left layout). You can switch language from the menu at the top of any page. If you spot a translation that could be better, please tell us through the <a href="/contact/">contact page</a>.</p>

<h3>Who it is for</h3>
<p>Teachers use it to call on students and form groups, families use it for game nights and chores, creators use it to pick giveaway winners, and developers and students use it for quick test values and probability experiments. If you want ideas, see <a href="/articles/random-number-ideas-for-teachers/">ways teachers use a random number generator</a> and <a href="/articles/games-with-random-numbers/">games you can play with one</a>.</p>

<h3>What Randomly is not for</h3>
<p>Randomly is made for everyday use. It is not intended for lotteries, gambling, regulated prize draws or generating cryptographic keys or passwords. If a draw must be legally certified or audited, please use an official method that meets the rules where you live.</p>

<h3>Our articles and how we write them</h3>
<p>The articles on this site are written to explain how randomness and probability actually work, using accurate, well-known facts and simple examples. We update them when we find mistakes or when something changes. If you think a statement is wrong or unclear, let us know and we will review it.</p>

<h3>How the site is funded</h3>
<p>Randomly is free to use. To cover hosting and development time, the site may show ads served by Google AdSense and other third-party vendors. Ads never affect the numbers that are generated, and the way advertising cookies are handled is described in our Privacy Policy.</p>

<h3>Get in touch</h3>
<p>We read every message about bugs, suggestions and feedback. You can find our email address and the contact form on the <a href="/contact/">contact page</a>.</p>
"""

CONTACT_BODY = """
<p>We would love to hear from you, whether you found a bug, spotted a translation that could be better, have an idea for a new tool or just want to say what you think of Randomly.</p>

<h3>Email</h3>
<p><a href="mailto:%(email)s">%(email)s</a></p>
<p>Operator: RithyVerse Studio. We read every message and aim to reply within a few business days.</p>

<h3>Use the contact form</h3>
<p>If you prefer, you can send a message without leaving the site. <a href="#" data-modal="contact-modal" data-topic="other" role="button">Open the contact form</a> and choose whether you want to send a suggestion, general feedback or a bug report.</p>

<h3>Reporting a bug</h3>
<p>A good bug report helps us fix problems quickly. Please tell us:</p>
<ul>
<li>what you did (for example, the range you entered and the reveal mode you chose),</li>
<li>what you expected to happen and what actually happened,</li>
<li>your device and browser (for example, an iPhone with Safari or a laptop with Chrome),</li>
<li>the language you were using, and a screenshot if you can.</li>
</ul>

<h3>Suggesting a feature or a new tool</h3>
<p>Randomly has grown from user ideas, such as the dice roller, the coin flip and the number cup shuffle. If there is a tool or option you would like to see, describe what you would use it for and we will consider it.</p>

<h3>Translation corrections</h3>
<p>Randomly is available in 11 languages. If a sentence sounds unnatural or a word is wrong, send us the page address and your suggested wording.</p>

<h3>Privacy questions</h3>
<p>Please read our <a href="/privacy/">Privacy Policy</a> first. It explains what the site stores and how advertising cookies work. If you still have a question about your data, email us and include the address of the page you are asking about.</p>

<h3>Corrections to our articles</h3>
<p>If you believe a fact in one of our <a href="/articles/">articles</a> is wrong or unclear, let us know which article and which sentence, and we will review it.</p>

<h3>What we cannot help with</h3>
<p>Randomly is a free tool and we cannot verify, certify or take responsibility for prize draws, lotteries or contests that use it. For regulated draws, please use an official method.</p>
""" % {"email": EMAIL}

ARTICLES_INTRO = """
<p>These guides explain how random numbers work, how to use chance fairly, and how to get more out of the tools on Randomly. They are written in plain English with real examples, whether you are a teacher, a game host, a student or just curious.</p>
"""

FOOTER_TEXT = {
    "en": ("Articles", "Contact details"),
    "fr": ("Articles", "Coordonnées"),
    "ru": ("Статьи", "Контакты"),
    "ja": ("記事", "連絡先"),
    "fil": ("Mga Artikulo", "Detalye ng contact"),
    "hi": ("लेख", "संपर्क विवरण"),
    "de": ("Artikel", "Kontaktdaten"),
    "es": ("Artículos", "Datos de contacto"),
    "pt": ("Artigos", "Dados de contato"),
    "id": ("Artikel", "Detail kontak"),
    "ar": ("مقالات", "بيانات التواصل"),
}


# --------------------------------------------------------------------------------------
# Helpers
# --------------------------------------------------------------------------------------
def esc(s):
    return html.escape(s, quote=True)


def plain(h):
    return " ".join(re.sub(r"<[^>]+>", " ", h).split())


def read(p):
    return Path(p).read_text(encoding="utf-8")


def write(p, s):
    p = Path(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(s, encoding="utf-8")


def set_meta(h, key, value, attr="property"):
    pat = re.compile(r'(<meta %s="%s" content=")[^"]*(")' % (attr, re.escape(key)))
    return pat.sub(lambda m: m.group(1) + esc(value) + m.group(2), h)


def make_page(shell, path, title, desc, article_html, breadcrumb, extra_ld=None):
    """Turn the English Guide page into another English page at `path` (e.g. /articles/x/)."""
    h = shell
    url = DOMAIN + path
    full_title = title + " | RandomlyNumber"
    h = re.sub(r"<title>.*?</title>", lambda m: "<title>%s</title>" % esc(full_title), h, count=1, flags=re.S)
    h = set_meta(h, "description", desc, "name")
    h = set_meta(h, "og:title", full_title)
    h = set_meta(h, "og:description", desc)
    h = set_meta(h, "og:url", url)
    h = set_meta(h, "twitter:title", full_title, "name")
    h = set_meta(h, "twitter:description", desc, "name")
    h = re.sub(r'(<link rel="canonical" href=")[^"]*(")', lambda m: m.group(1) + url + m.group(2), h, count=1)
    # English-only page: no language alternates
    h = re.sub(r'<link rel="alternate" hreflang="[^"]+" href="[^"]+">\n?', "", h)
    # structured data
    ld = [{
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": DOMAIN + u}
            for i, (n, u) in enumerate(breadcrumb)
        ],
    }]
    if extra_ld:
        ld.append(extra_ld)
    ld_html = "".join('<script type="application/ld+json">%s</script>\n' % json.dumps(x, ensure_ascii=False) for x in ld)
    h = re.sub(r'<script[^>]*application/ld\+json[^>]*>.*?</script>\n?', "", h, flags=re.S)
    h = h.replace("<style>", ld_html + "<style>", 1)
    # content
    h = re.sub(r'<article class="card doc">.*?</article>', lambda m: article_html, h, count=1, flags=re.S)
    # language switchers: no translated copy of these pages, so send people to the language home pages
    h = re.sub(r'href="/(fr|ru|ja|fil|hi|de|es|pt|id|ar)/guide/"', r'href="/\1/"', h)
    h = re.sub(r'href="/guide/" hreflang="en"', 'href="%s" hreflang="en"' % path, h)
    h = re.sub(r'(: )"/(fr|ru|ja|fil|hi|de|es|pt|id|ar)/guide/"', r'\1"/\2/"', h)
    h = h.replace('"en": "/guide/"', '"en": "%s"' % path)
    return h


def article_block(h1, body, back_label="Articles", back_href="/articles/", byline=None, related=""):
    by = '<p class="updated">%s</p>\n' % byline if byline else ""
    return (
        '<article class="card doc">\n'
        '<p class="doc-back"><a href="%s">&larr; %s</a></p>\n'
        "<h1>%s</h1>\n%s"
        '<div class="modal-body">\n%s\n%s</div>\n</article>'
    ) % (back_href, esc(back_label), esc(h1), by, body, related)


TOOL_SLUGS = ["dice", "coin-flip", "cup-shuffle"]


def extend_tool_pages():
    """1) English tool pages get a longer text block.  2) Every tool page (all languages) gets the
    'Help shape Randomly' box, copied from that language's own home page."""
    added_text = added_box = 0
    for lang in ["en"] + LANGS:
        home = SITE / ("index.html" if lang == "en" else lang + "/index.html")
        hs = read(home)
        m = re.search(r'<section class="card fbcta".*?</section>', hs, flags=re.S)
        sc = None
        for sm in re.finditer(r"<script>(?:(?!</script>).)*?\.fbcta(?:(?!</script>).)*?</script>", hs, flags=re.S):
            sc = sm.group(0)
            break
        if not m or not sc:
            print("WARNING: no Help shape box found on", home)
            continue
        box = "\n" + m.group(0) + "\n" + sc + "\n"
        for slug in TOOL_SLUGS:
            f = SITE / slug / "index.html" if lang == "en" else SITE / lang / slug / "index.html"
            if not f.exists():
                continue
            h = read(f)
            changed = False
            if lang == "en" and "More questions" not in h:
                extra = '<article class="card doc"><div class="modal-body">\n%s</div></article>' % TX.EXTRA[slug]
                h, c = re.subn(r'(<article class="card doc"><div class="modal-body">.*?</div></article>)',
                               lambda mm: mm.group(1) + "\n" + extra, h, count=1, flags=re.S)
                if c:
                    changed = True
                    added_text += 1
            if 'id="fb-h"' not in h:
                h = h.replace("</main>", box + "</main>", 1)
                changed = True
                added_box += 1
            if changed:
                write(f, h)
    print("tool pages: longer text on", added_text, "| Help shape box added on", added_box)


# --------------------------------------------------------------------------------------
# Main
# --------------------------------------------------------------------------------------
def main():
    shell = read(SITE / "guide" / "index.html")
    urls = ["/articles/", "/contact/"]

    # --- articles -----------------------------------------------------------------
    for slug in AT.ORDER:
        a = AT.ARTICLES[slug]
        words = len(plain(a["body"]).split())
        mins = max(2, round(words / 200))
        rel = "".join(
            '<li><a href="/articles/%s/">%s</a></li>' % (r, esc(AT.ARTICLES[r]["title"])) for r in a["related"]
        )
        related = (
            "<h3>Keep reading</h3>\n<ul>%s</ul>\n"
            '<p><a href="/articles/">All articles</a> &middot; <a href="/">Try the random number generator &rarr;</a></p>\n'
        ) % rel
        byline = "By RithyVerse Studio &middot; Updated %s &middot; %d min read" % (TODAY_LONG, mins)
        path = "/articles/%s/" % slug
        ld = {
            "@context": "https://schema.org", "@type": "Article", "headline": a["title"], "description": a["desc"],
            "datePublished": TODAY, "dateModified": TODAY, "inLanguage": "en",
            "mainEntityOfPage": DOMAIN + path,
            "author": {"@type": "Organization", "name": "RithyVerse Studio"},
            "publisher": {"@type": "Organization", "name": "RithyVerse Studio"},
            "image": DOMAIN + "/og-image.png",
        }
        page = make_page(
            shell, path, a["title"], a["desc"],
            article_block(a["title"], a["body"], byline=byline, related=related),
            [("RandomlyNumber", "/"), ("Articles", "/articles/"), (a["title"], path)], ld,
        )
        write(SITE / "articles" / slug / "index.html", page)
        urls.append(path)

    # --- articles index -----------------------------------------------------------
    items = "".join(
        '<li><a href="/articles/%s/"><strong>%s</strong></a><br>%s</li>' % (s, esc(AT.ARTICLES[s]["title"]), esc(AT.ARTICLES[s]["desc"]))
        for s in AT.ORDER
    )
    index_body = (
        ARTICLES_INTRO
        + "<h3>All articles</h3>\n<ul>%s</ul>\n" % items
        + '<h3>More on Randomly</h3>\n<ul>'
        '<li><a href="/">Random number generator</a></li>'
        '<li><a href="/guide/">Guide: how it works and how to use it</a></li>'
        '<li><a href="/dice/">Dice roller</a></li><li><a href="/coin-flip/">Coin flip</a></li>'
        '<li><a href="/cup-shuffle/">Number cup shuffle</a></li></ul>\n'
    )
    page = make_page(
        shell, "/articles/", "Articles: Random Numbers, Probability and Fair Draws",
        "Plain-English guides to random numbers, probability, fair giveaways, classroom ideas and games from RandomlyNumber.",
        article_block("Articles: Random Numbers, Probability and Fair Draws", index_body, "Back to the generator", "/"),
        [("RandomlyNumber", "/"), ("Articles", "/articles/")],
    )
    write(SITE / "articles" / "index.html", page)

    # --- contact page -------------------------------------------------------------
    page = make_page(
        shell, "/contact/", "Contact Us",
        "Contact RandomlyNumber by email or form: report a bug, suggest a feature, correct a translation or ask a privacy question.",
        article_block("Contact us", CONTACT_BODY, "Back to the generator", "/"),
        [("RandomlyNumber", "/"), ("Contact", "/contact/")],
    )
    write(SITE / "contact" / "index.html", page)

    # --- longer About page (English) ----------------------------------------------
    ap = SITE / "about" / "index.html"
    h = read(ap)
    h = re.sub(
        r'(<article class="card doc">\s*<p class="doc-back">.*?</p>\s*<h1>.*?</h1>\s*<div class="modal-body">).*?(</div>\s*</article>)',
        lambda m: m.group(1) + "\n" + ABOUT_BODY.strip() + "\n" + m.group(2), h, count=1, flags=re.S)
    d = "Randomly is a free, fair random number generator by RithyVerse Studio, with dice, coin flip and cup shuffle tools, in 11 languages."
    h = set_meta(h, "description", d, "name")
    h = set_meta(h, "og:description", d)
    write(ap, h)

    # --- footer links on every page -------------------------------------------------
    guide_re = re.compile(r'(<a href="/(?:[a-z]+/)?guide/" data-tr="f_guide">[^<]*</a>)')
    contact_re = re.compile(r'(<a href="#" data-modal="contact-modal" data-topic="other" role="button" data-tr="f_contact">[^<]*</a>)')
    n = 0
    for f in SITE.rglob("index.html"):
        s = read(f)
        lm = re.search(r'<html lang="([a-z]+)"', s)
        lang = lm.group(1) if lm else "en"
        art, con = FOOTER_TEXT.get(lang, FOOTER_TEXT["en"])
        s2 = s
        if 'href="/articles/">' + art not in s2:
            s2 = guide_re.sub(lambda m: m.group(1) + '\n<a href="/articles/">%s</a>' % art, s2, count=1)
        if 'href="/contact/">' not in s2:
            s2 = contact_re.sub(lambda m: m.group(1) + '\n<a href="/contact/">%s</a>' % con, s2, count=1)
        if s2 != s:
            write(f, s2)
            n += 1
    print("footer links added on", n, "pages")

    # --- English home page: visible articles block ---------------------------------
    hp = SITE / "index.html"
    h = read(hp)
    if 'id="art-h"' not in h:
        feat = AT.ORDER[:6]
        li = "".join('<li><a href="/articles/%s/">%s</a></li>' % (s, esc(AT.ARTICLES[s]["title"])) for s in feat)
        block = (
            '<section class="card" aria-labelledby="art-h" style="margin-top:18px">\n'
            '<h2 id="art-h">Articles and guides</h2>\n'
            "<p>Learn how random numbers work, how to run a fair draw, and how to use chance in the classroom and in games.</p>\n"
            '<ul style="margin:8px 0 0;padding-left:1.2rem;line-height:1.7">%s</ul>\n'
            '<p style="margin-top:10px"><a href="/articles/">See all articles &rarr;</a></p>\n</section>\n\n'
        ) % li
        marker = '<section class="card fbcta"'
        if marker in h:
            h = h.replace(marker, block + marker, 1)
            write(hp, h)

    # --- tool pages: longer English text + 'Help shape Randomly' box ---------------------
    extend_tool_pages()

    # --- sitemap -------------------------------------------------------------------------
    sm = SITE / "sitemap.xml"
    s = read(sm)
    if "/articles/" not in s:
        add = "".join(
            "  <url>\n    <loc>%s%s</loc>\n    <lastmod>%s</lastmod>\n  </url>\n" % (DOMAIN, u, TODAY) for u in urls
        )
        s = s.replace("</urlset>", add + "</urlset>")
        write(sm, s)
    print("articles:", len(AT.ORDER), "| new URLs in sitemap:", len(urls))


if __name__ == "__main__":
    main()
