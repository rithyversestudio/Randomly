#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
v99 - Proper full-width responsive site header (<header class="site-header">) across all 101 pages:
  * Custom SVG brand mark + Randomly wordmark on the left
  * Integrated desktop navigation bar (.hdr-nav) in the center with active pill state
  * Utility controls (Language selector, Sound toggle, Light/Dark theme switch) on the right
  * Mobile menu button (#hdr-menu-btn) + clean mobile navigation drawer (#hdr-drawer) with a 2x2 tools grid
    and resource links on screens <= 900px (no cut-off horizontal text strips).

Run after patch_v98_adsense.py. Safe to run multiple times.
    python3 tools/patch_v99_header.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"

UI_I18N = {
    "en": {
        "nav_aria": "Main navigation",
        "menu": "Menu",
        "tools_h": "Tools",
        "info_h": "Resources",
        "home": "Number Generator",
        "dice": "Dice Roller",
        "coin": "Coin Flip",
        "cups": "Cup Shuffle",
        "guide": "Guide",
        "articles": "Articles",
        "about": "About",
        "contact": "Contact",
    },
    "fr": {
        "nav_aria": "Navigation principale",
        "menu": "Menu",
        "tools_h": "Outils",
        "info_h": "Ressources",
        "home": "Générateur",
        "dice": "Lanceur de dés",
        "coin": "Pile ou face",
        "cups": "Gobelets",
        "guide": "Guide",
        "articles": "Articles",
        "about": "À propos",
        "contact": "Contact",
    },
    "ru": {
        "nav_aria": "Основная навигация",
        "menu": "Меню",
        "tools_h": "Инструменты",
        "info_h": "Разделы",
        "home": "Генератор",
        "dice": "Кубик",
        "coin": "Монетка",
        "cups": "Стаканчики",
        "guide": "Руководство",
        "articles": "Статьи",
        "about": "О сайте",
        "contact": "Контакты",
    },
    "ja": {
        "nav_aria": "メインナビゲーション",
        "menu": "メニュー",
        "tools_h": "ツール",
        "info_h": "ガイド・情報",
        "home": "乱数生成",
        "dice": "サイコロ",
        "coin": "コイントス",
        "cups": "カップ",
        "guide": "ガイド",
        "articles": "記事",
        "about": "概要",
        "contact": "連絡先",
    },
    "fil": {
        "nav_aria": "Pangunahing nabigasyon",
        "menu": "Menu",
        "tools_h": "Mga Tool",
        "info_h": "Impormasyon",
        "home": "Generator",
        "dice": "Dice Roller",
        "coin": "Coin Flip",
        "cups": "Cup Shuffle",
        "guide": "Gabay",
        "articles": "Artikulo",
        "about": "Tungkol",
        "contact": "Kontak",
    },
    "hi": {
        "nav_aria": "मुख्य नेविगेशन",
        "menu": "मेनू",
        "tools_h": "टूल्स",
        "info_h": "जानकारी",
        "home": "नंबर जनरेटर",
        "dice": "पासा रोलर",
        "coin": "सिक्का उछालें",
        "cups": "कप शफल",
        "guide": "गाइड",
        "articles": "लेख",
        "about": "परिचय",
        "contact": "संपर्क",
    },
    "de": {
        "nav_aria": "Hauptnavigation",
        "menu": "Menü",
        "tools_h": "Werkzeuge",
        "info_h": "Infos & Hilfe",
        "home": "Generator",
        "dice": "Würfel",
        "coin": "Münzwurf",
        "cups": "Becherspiel",
        "guide": "Anleitung",
        "articles": "Artikel",
        "about": "Über uns",
        "contact": "Kontakt",
    },
    "es": {
        "nav_aria": "Navegación principal",
        "menu": "Menú",
        "tools_h": "Herramientas",
        "info_h": "Recursos",
        "home": "Generador",
        "dice": "Dados",
        "coin": "Moneda",
        "cups": "Vasos",
        "guide": "Guía",
        "articles": "Artículos",
        "about": "Acerca de",
        "contact": "Contacto",
    },
    "pt": {
        "nav_aria": "Navegação principal",
        "menu": "Menu",
        "tools_h": "Ferramentas",
        "info_h": "Recursos",
        "home": "Gerador",
        "dice": "Dados",
        "coin": "Cara ou coroa",
        "cups": "Copos",
        "guide": "Guia",
        "articles": "Artigos",
        "about": "Sobre",
        "contact": "Contato",
    },
    "id": {
        "nav_aria": "Navigasi utama",
        "menu": "Menu",
        "tools_h": "Alat",
        "info_h": "Informasi",
        "home": "Generator",
        "dice": "Lempar Dadu",
        "coin": "Lempar Koin",
        "cups": "Acak Gelas",
        "guide": "Panduan",
        "articles": "Artikel",
        "about": "Tentang",
        "contact": "Kontak",
    },
    "ar": {
        "nav_aria": "التنقل الرئيسي",
        "menu": "القائمة",
        "tools_h": "الأدوات",
        "info_h": "معلومات",
        "home": "مولد الأرقام",
        "dice": "رمي النرد",
        "coin": "رمي العملة",
        "cups": "خلط الأكواب",
        "guide": "الدليل",
        "articles": "مقالات",
        "about": "حول الموقع",
        "contact": "اتصل بنا",
    },
}

BRAND_ICON_SVG = (
    '<span class="brand-ic" aria-hidden="true">'
    '<svg viewBox="0 0 28 28" fill="none">'
    '<rect width="28" height="28" rx="8" fill="url(#bgrad)"/>'
    '<defs><linearGradient id="bgrad" x1="0" y1="0" x2="28" y2="28" gradientUnits="userSpaceOnUse">'
    '<stop stop-color="var(--brand)"/><stop offset="1" stop-color="var(--brand2)"/></linearGradient></defs>'
    '<circle cx="9.5" cy="9.5" r="2" fill="#fff"/>'
    '<circle cx="18.5" cy="9.5" r="2" fill="#fff"/>'
    '<circle cx="14" cy="14" r="2" fill="#fff"/>'
    '<circle cx="9.5" cy="18.5" r="2" fill="#fff"/>'
    '<circle cx="18.5" cy="18.5" r="2" fill="#fff"/>'
    '</svg></span>'
)

ICO_TOOL = {
    "home": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="3"/><path d="M12 3v6M12 15v6M3 12h6M15 12h6"/></svg>',
    "dice": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="4"/><circle cx="8.5" cy="8.5" r="1.2" fill="currentColor"/><circle cx="15.5" cy="8.5" r="1.2" fill="currentColor"/><circle cx="12" cy="12" r="1.2" fill="currentColor"/><circle cx="8.5" cy="15.5" r="1.2" fill="currentColor"/><circle cx="15.5" cy="15.5" r="1.2" fill="currentColor"/></svg>',
    "coin-flip": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 6.5l1.6 3.3 3.6.5-2.6 2.5.6 3.6-3.2-1.7-3.2 1.7.6-3.6-2.6-2.5 3.6-.5z"/></svg>',
    "cup-shuffle": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 4h12l2 15H4L6 4z"/><path d="M3 19h18"/></svg>',
}

CSS_HEADER_V99 = """<style id="hdr99">/* v99: Proper full-width responsive site header + mobile navigation drawer */
header.site-header{position:sticky;top:0;z-index:80;display:block!important;width:100%;padding:0!important;margin:0 0 10px;background:var(--card);border-bottom:1px solid var(--line);box-shadow:0 4px 20px rgba(15,18,50,.06)}
:root[data-theme="dark"] header.site-header{background:rgba(22,25,46,.96);box-shadow:0 4px 24px rgba(0,0,0,.32)}
.hdr-bar{width:100%;max-width:1200px;min-height:64px;margin:0 auto;padding:8px 24px;display:flex;align-items:center;justify-content:space-between;gap:20px}
a.brand{display:inline-flex;align-items:center;gap:10px;text-decoration:none;flex:0 0 auto;min-height:44px}
.brand-ic{width:32px;height:32px;border-radius:8px;display:inline-flex;align-items:center;justify-content:center;box-shadow:0 4px 12px var(--glow);flex:none}
.brand-ic svg{width:32px;height:32px;display:block}
a.brand .logo{font-weight:800;font-size:1.32rem;letter-spacing:-.02em;background:linear-gradient(90deg,var(--brand),var(--brand2));-webkit-background-clip:text;background-clip:text;color:transparent}
.hdr-nav{display:flex;align-items:center;gap:4px;flex:1 1 auto;justify-content:center;min-width:0}
.hdr-nav a{display:inline-flex;align-items:center;gap:6px;min-height:36px;padding:0 12px;border-radius:999px;font-size:.86rem;font-weight:700;color:var(--mute);text-decoration:none;white-space:nowrap;border:1px solid transparent;transition:color .15s,background .15s,border-color .15s,box-shadow .15s}
.hdr-nav a:hover{color:var(--ink);background:var(--field)}
.hdr-nav a[aria-current="page"]{color:var(--ink);background:var(--field);border-color:var(--line)}
.hdr-nav .nav-sep{width:1px;height:18px;background:var(--line);margin:0 4px;flex:none}
.hbtns{display:flex;align-items:center;gap:8px;flex:0 0 auto}
.hdr-menu-btn{display:none;width:44px;height:44px;padding:0;justify-content:center;align-items:center;border-radius:12px}
.hdr-menu-btn svg{width:20px;height:20px;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;fill:none}
.hdr-menu-btn .ic-close{display:none}
.hdr-menu-btn[aria-expanded="true"]{border-color:var(--brand);color:var(--brand);background:var(--field)}
.hdr-menu-btn[aria-expanded="true"] .ic-open{display:none}
.hdr-menu-btn[aria-expanded="true"] .ic-close{display:block}
.hdr-drawer{display:none;position:absolute;top:100%;left:0;right:0;width:100%;z-index:85;border-top:1px solid var(--line);border-bottom:1px solid var(--line);background:var(--card);padding:16px 20px 20px;box-shadow:0 18px 40px rgba(0,0,0,.32)}
.hdr-drawer.open{display:block}
.hdr-drawer-in{max-width:820px;margin:0 auto;display:grid;gap:14px}
.hdr-sec-lbl{font-size:.72rem;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--mute);margin:0 0 6px}
.hdr-tgrid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
.hdr-tlink{display:flex;align-items:center;gap:10px;min-height:46px;padding:8px 12px;border-radius:14px;background:var(--field);border:1px solid var(--line);color:var(--ink);font-size:.9rem;font-weight:700;text-decoration:none;transition:border-color .15s,background .15s}
.hdr-tlink svg{width:20px;height:20px;color:var(--brand);flex:none}
.hdr-tlink:hover{border-color:var(--brand)}
.hdr-tlink[aria-current="page"]{background:linear-gradient(135deg,var(--brand),var(--brand2));color:#fff;border-color:transparent;box-shadow:0 4px 12px var(--glow)}
.hdr-tlink[aria-current="page"] svg{color:#fff}
.hdr-ilinks{display:flex;flex-wrap:wrap;gap:8px}
.hdr-ilinks a{display:inline-flex;align-items:center;min-height:40px;padding:0 14px;border-radius:999px;background:var(--field);border:1px solid var(--line);color:var(--mute);font-size:.86rem;font-weight:700;text-decoration:none}
.hdr-ilinks a:hover,.hdr-ilinks a[aria-current="page"]{color:var(--ink);border-color:var(--brand)}
.tknob{top:50%!important;margin-top:-14px!important;left:3.5px!important}
:root[data-theme="dark"] .tknob{left:calc(100% - 31.5px)!important}
@media (hover:none),(max-width:820px){
  .theme.tswitch{width:72px!important;height:44px!important}
  .tknob{width:34px!important;height:34px!important;top:50%!important;margin-top:-17px!important;left:4px!important}
  :root[data-theme="dark"] .tknob{left:calc(100% - 38px)!important}
  .tsw-track .tsun{left:12.5px!important}
  .tsw-track .tmoon{right:12.5px!important}
}
@media(max-width:960px){
  .hdr-nav{display:none}
  .hdr-menu-btn{display:inline-flex}
  .hdr-bar{min-height:58px;padding:6px 14px;gap:8px}
}
@media(max-width:420px){
  a.brand .logo{font-size:1.15rem}
  .brand-ic,.brand-ic svg{width:28px;height:28px}
  .hdr-tgrid{grid-template-columns:1fr}
}
</style>"""


def detect_lang_and_kind(rel_path):
    parts = rel_path.split("/")
    lang = "en"
    if parts[0] in UI_I18N and parts[0] != "en":
        lang = parts[0]
        rest = parts[1:]
    else:
        rest = parts
    if len(rest) == 1 and rest[0] == "index.html":
        kind = "home"
    elif rest[0] in ("dice", "coin-flip", "cup-shuffle", "about", "guide", "privacy", "terms", "contact"):
        kind = rest[0]
    elif rest[0] == "articles":
        kind = "articles"
    else:
        kind = "other"
    return lang, kind


def build_site_header(lang, kind, hbtns_inner):
    tr = UI_I18N.get(lang, UI_I18N["en"])
    pfx = "" if lang == "en" else "/" + lang
    home_href = "/" if lang == "en" else f"/{lang}/"

    tool_links = [
        ("dice", f"{pfx}/dice/", tr["dice"], ICO_TOOL["dice"]),
        ("coin-flip", f"{pfx}/coin-flip/", tr["coin"], ICO_TOOL["coin-flip"]),
        ("cup-shuffle", f"{pfx}/cup-shuffle/", tr["cups"], ICO_TOOL["cup-shuffle"]),
    ]
    info_links = [
        ("guide", f"{pfx}/guide/", tr["guide"]),
        ("articles", "/articles/", tr["articles"]),
        ("about", f"{pfx}/about/", tr["about"]),
        ("contact", "/contact/", tr["contact"]),
    ]

    # Desktop nav
    d_items = []
    for k, href, label, _ in tool_links:
        cur = ' aria-current="page"' if k == kind else ""
        d_items.append(f'<a href="{href}"{cur}>{label}</a>')
    d_items.append('<span class="nav-sep" aria-hidden="true"></span>')
    for k, href, label in info_links:
        cur = ' aria-current="page"' if k == kind else ""
        d_items.append(f'<a href="{href}"{cur}>{label}</a>')
    desktop_nav = f'<nav class="hdr-nav" aria-label="{tr["nav_aria"]}">' + "".join(d_items) + "</nav>"

    # Mobile menu button inside .hbtns
    menu_btn = (
        f'<button class="theme hdr-menu-btn" id="hdr-menu-btn" type="button" '
        f'aria-expanded="false" aria-controls="hdr-drawer" aria-label="{tr["menu"]}" title="{tr["menu"]}">'
        f'<svg class="ic-open" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>'
        f'<svg class="ic-close" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>'
        f'</button>'
    )

    # Mobile drawer
    m_tools = []
    for k, href, label, svg in tool_links:
        cur = ' aria-current="page"' if k == kind else ""
        m_tools.append(f'<a class="hdr-tlink" href="{href}"{cur}>{svg}<span>{label}</span></a>')
    m_infos = []
    for k, href, label in info_links:
        cur = ' aria-current="page"' if k == kind else ""
        m_infos.append(f'<a href="{href}"{cur}>{label}</a>')

    drawer = (
        f'<div class="hdr-drawer" id="hdr-drawer" hidden>'
        f'<div class="hdr-drawer-in">'
        f'<div><div class="hdr-sec-lbl">{tr["tools_h"]}</div><div class="hdr-tgrid">{"".join(m_tools)}</div></div>'
        f'<div><div class="hdr-sec-lbl">{tr["info_h"]}</div><div class="hdr-ilinks">{"".join(m_infos)}</div></div>'
        f'</div></div>'
    )

    return (
        f'<header class="site-header">'
        f'<div class="hdr-bar">'
        f'<a class="brand" href="{home_href}">{BRAND_ICON_SVG}<span class="logo">Randomly</span></a>'
        f'{desktop_nav}'
        f'<div class="hbtns">{hbtns_inner}{menu_btn}</div>'
        f'</div>'
        f'{drawer}'
        f'</header>\n'
        f'<div class="wrap">'
    )


JS_HEADER_V99 = (
    '<script id="hdr99-js">(function(){'
    'var b=document.getElementById("hdr-menu-btn"),d=document.getElementById("hdr-drawer"),h=document.querySelector(".site-header");'
    'if(!b||!d)return;'
    'function set(o){d.classList.toggle("open",o);d.hidden=!o;b.setAttribute("aria-expanded",o?"true":"false")}'
    'b.addEventListener("click",function(e){e.stopPropagation();set(!d.classList.contains("open"))});'
    'document.addEventListener("click",function(e){if(d.classList.contains("open")&&h&&!h.contains(e.target))set(false)});'
    'document.addEventListener("keydown",function(e){if(e.key==="Escape"&&d.classList.contains("open")){set(false);b.focus()}});'
    '})();</script>'
)


def main():
    files = sorted(SITE.rglob("index.html"))
    patched = 0
    pat = re.compile(
        r'<div class="wrap">\s*<header>.*?<div class="hbtns">(.*?)</div>\s*</header>\s*<nav class="topnav"[^>]*>.*?</nav>',
        re.S,
    )
    pat_existing = re.compile(
        r'<header class="site-header">.*?</header>\s*<div class="wrap">',
        re.S,
    )
    for f in files:
        rel = f.relative_to(SITE).as_posix()
        s = f.read_text(encoding="utf-8")
        lang, kind = detect_lang_and_kind(rel)

        # Extract hbtns inner HTML
        m = pat.search(s)
        if m:
            hbtns_inner = m.group(1)
            # remove any existing hdr-menu-btn if re-running
            hbtns_inner = re.sub(r'<button class="theme hdr-menu-btn".*?</button>', "", hbtns_inner, flags=re.S)
            new_hdr = build_site_header(lang, kind, hbtns_inner)
            s = s[:m.start()] + new_hdr + s[m.end():]
        else:
            m2 = pat_existing.search(s)
            if not m2:
                sys.exit(f"Could not match header in {rel}")
            hm = re.search(r'<div class="hbtns">(.*?)<button class="theme hdr-menu-btn"', m2.group(0), re.S)
            hbtns_inner = hm.group(1)
            new_hdr = build_site_header(lang, kind, hbtns_inner)
            s = s[:m2.start()] + new_hdr + s[m2.end():]

        # Replace or insert CSS_HEADER_V99
        if 'id="hdr99"' in s:
            s = re.sub(r'<style id="hdr99">.*?</style>', lambda _: CSS_HEADER_V99, s, count=1, flags=re.S)
        else:
            anchor = 'id="adsense98"' if 'id="adsense98"' in s else 'id="perf97"'
            idx = s.index("</style>", s.index(anchor)) + len("</style>")
            s = s[:idx] + "\n" + CSS_HEADER_V99 + s[idx:]

        # Insert JS_HEADER_V99 before </body>
        if 'id="hdr99-js"' not in s:
            s = s.replace("</body>", JS_HEADER_V99 + "\n</body>", 1)

        f.write_text(s, encoding="utf-8")
        patched += 1

    print(f"v99 header applied to {patched} pages.")


if __name__ == "__main__":
    main()
