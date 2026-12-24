#!/usr/bin/env python3
"""
v94 - mobile layout: (1) tap targets of at least 44 px, (3) collapsible "Settings" card on phones.
Patches the finished pages in site/ directly (like v83-v93; do NOT re-run build.py afterwards). Safe to run twice.
    python3 tools/patch_v94.py     (run from the project root)

Settings card (home, Dice, Coin Flip, Cup Shuffle), phones only (max-width 560px): a "Settings" button sits on top of the card.
  Dice / Coin / Cup: closed at first.  Home: open at first (the range is the main input there).
  It opens by itself when an error message appears (e.g. a bad custom number in Cup Shuffle).
"""
import sys
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / "site"

CSS = """<style id="ux94">/* v94: tap targets of 44 px on touch screens / phones, and the collapsible Settings card on phones */
@media (hover:none),(max-width:820px){
.theme,.tswitch,.chip,.mode span,.msel,.faq-toggle{min-height:44px!important}
.tswitch{height:44px!important}
#snd.theme{min-width:44px}
.fsbtn{width:44px!important;height:44px!important}
a[data-tr="ft_top"],a[href="/articles/"][href$="/"]:not(.toolcard):not([class]){display:inline-flex;align-items:center;min-height:44px}
a.brand{display:inline-flex;align-items:center;min-height:44px}
.tback a{display:inline-flex;align-items:center;min-height:44px}
.site-footer .ft-col a{display:flex;align-items:center;min-height:44px;min-width:44px}
.ft-langs a{display:inline-flex;align-items:center;justify-content:center;min-height:44px;min-width:44px;padding:0 8px}
.doc p>a:only-child,.doc li>a:only-child,.toolsub a{display:inline-flex;align-items:center;min-height:44px}
.msel{min-height:44px}
}
.sc-toggle{display:none}
@media (max-width:560px){
.sc-toggle{display:flex;align-items:center;justify-content:space-between;gap:10px;width:100%;min-height:48px;padding:0 16px;border:1px solid var(--line);border-radius:14px;background:var(--field);color:var(--ink);font:inherit;font-weight:700;cursor:pointer;-webkit-appearance:none;appearance:none}
.sc-toggle:focus-visible{outline:3px solid var(--brand);outline-offset:2px}
.sc-toggle svg{width:18px;height:18px;flex:none;transition:transform .2s}
.sc-toggle[aria-expanded="true"] svg{transform:rotate(180deg)}
.setcard .sc-toggle[aria-expanded="true"]{margin-bottom:14px}
.setcard.sc-closed .setbox{display:none}
}
</style>"""

JS = """<script id="sc94">(function(){
var c=document.querySelector('.setcard'),b=c&&c.querySelector('.setbox');if(!c||!b)return;
var T={en:'Settings',fr:'Réglages',ru:'Настройки',ja:'設定',fil:'Mga Setting',hi:'सेटिंग्स',de:'Einstellungen',es:'Ajustes',pt:'Configurações',id:'Pengaturan',ar:'الإعدادات'},
    lg=(document.documentElement.lang||'en').toLowerCase(),lab=T[lg]||T[lg.slice(0,2)]||T.en;
if(!b.id)b.id='setbox';
var bt=document.createElement('button');bt.type='button';bt.className='sc-toggle';bt.setAttribute('aria-controls',b.id);
bt.innerHTML='<span></span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>';
bt.firstChild.textContent=lab;c.insertBefore(bt,c.firstChild);
function set(o){c.classList.toggle('sc-closed',!o);bt.setAttribute('aria-expanded',o?'true':'false')}
set(!!document.getElementById('modesel'));   /* home: open at first; tool pages: closed (only shows on phones, see CSS) */
bt.addEventListener('click',function(){set(c.classList.contains('sc-closed'))});
var m=document.getElementById('msg');if(m&&window.MutationObserver)new MutationObserver(function(){if(/(^|\\s)err(\\s|$)/.test(m.className))set(true)}).observe(m,{attributes:true,attributeFilter:['class']});
})();</script>
"""

done = skipped = 0
for f in sorted(SITE.rglob("index.html")):
    s = f.read_text(encoding="utf-8")
    if 'id="ux94"' in s:   # already patched: just refresh the CSS (the script JS is left alone)
        a = s.index('<style id="ux94">'); b = s.index("</style>", a) + len("</style>")
        new = s[:a] + CSS + s[b:]
        if new != s:
            f.write_text(new, encoding="utf-8"); done += 1
        else:
            skipped += 1
        continue
    if 'id="perf93"' not in s:
        sys.exit("run patch_v93.py first: " + str(f))
    i = s.index("</style>", s.index('id="perf93"')) + len("</style>")
    s = s[:i] + "\n" + CSS + s[i:]
    if 'class="card setcard' in s:
        if s.count("</body>") != 1:
            sys.exit("no single </body> in " + str(f))
        s = s.replace("</body>", JS + "</body>")
    f.write_text(s, encoding="utf-8")
    done += 1
print("done: %d patched, %d already done" % (done, skipped))
