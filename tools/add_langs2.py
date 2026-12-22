#!/usr/bin/env python3
"""One-time: append Indonesian (id) and Arabic (ar, right-to-left) to the site."""
import json, re, sys
from pathlib import Path
import lang_id_ar as L

HERE = Path(__file__).resolve().parent
def sub1(pat, new, text, n=1):
    out, c = re.subn(pat, lambda m: new, text)
    if c != n:
        sys.exit("pattern %r matched %d times, expected %d" % (pat, c, n))
    return out

# ---- template.html -----------------------------------------------------
tpl = HERE / "template.html"
s = tpl.read_text(encoding="utf-8")
i = s.index("var D=") + 6
j = s.index("},LS=[", i) + 1
D = json.loads(s[i:j])
if len(next(iter(D.values()))) != 9:
    sys.exit("expected 9 languages in template, found %d" % len(next(iter(D.values()))))
bad = [k for k in D if k not in L.ID or k not in L.AR] + [k for k in list(L.ID) + list(L.AR) if k not in D]
if bad:
    sys.exit("key mismatch: %s" % bad)
for k in D:
    D[k] = D[k] + [L.ID[k], L.AR[k]]
s = s[:i] + json.dumps(D, ensure_ascii=False) + s[j:]

s = sub1(r"LS=\['en','fr','ru','ja','fil','hi','de','es','pt'\]", "LS=['en','fr','ru','ja','fil','hi','de','es','pt','id','ar']", s)
s = sub1(r"pt:'pt-BR'\}", "pt:'pt-BR',id:'id-ID',ar:'ar-SA-u-nu-latn'}", s)
s = sub1(r'<option value="pt">PT</option>', '<option value="pt">PT</option><option value="id">ID</option><option value="ar">AR</option>', s)
s = sub1(r'"inLanguage":\["en","fr","ru","ja","fil","hi","de","es","pt"\]', '"inLanguage":["en","fr","ru","ja","fil","hi","de","es","pt","id","ar"]', s, 2)
s = sub1(r"9 languages", "11 languages", s)
# keep <html dir> in step when the visitor switches language in the picker
s = sub1(r"function apply\(\)\{\n  document\.documentElement\.lang=lang;",
         "function apply(){\n  document.documentElement.lang=lang;document.documentElement.dir=(lang==='ar'?'rtl':'ltr');", s)
s = sub1(r"setAttribute\('content',LOC\[lang\]\.replace\('-','_'\)\)",
         "setAttribute('content',LOC[lang].split('-u-')[0].replace('-','_'))", s)
RTL_CSS = (
"/* right-to-left (Arabic) */\n"
"html[dir=rtl] .wscene,html[dir=rtl] .mscene,html[dir=rtl] .scene,html[dir=rtl] .cscene{direction:ltr}\n"
"html[dir=rtl] input[type=number],html[dir=rtl] input[inputmode]{direction:ltr}\n"
"html[dir=rtl] .info ol,html[dir=rtl] .info .terms ul,html[dir=rtl] .modal-body ul{padding-left:0;padding-right:1.2rem}\n"
"html[dir=rtl] footer.site-footer{text-align:right}\n"
"html[dir=rtl] body{font-family:system-ui,-apple-system,'Segoe UI',Tahoma,'Noto Sans Arabic',Arial,sans-serif}\n")
k = s.index("</style>")
s = s[:k] + RTL_CSS + s[k:]
tpl.write_text(s, encoding="utf-8")

# ---- build.py ----------------------------------------------------------------
b = HERE / "build.py"
t = b.read_text(encoding="utf-8")
t = sub1(r'LANGS = \["en", "fr", "ru", "ja", "fil", "hi", "de", "es", "pt"\]', 'LANGS = ["en", "fr", "ru", "ja", "fil", "hi", "de", "es", "pt", "id", "ar"]', t)
t = sub1(r'"es": "es_ES", "pt": "pt_BR"\}', '"es": "es_ES", "pt": "pt_BR", "id": "id_ID", "ar": "ar_AR"}', t)
t = sub1(r'"es": "Español", "pt": "Português"\}', '"es": "Español", "pt": "Português", "id": "Bahasa Indonesia", "ar": "العربية"}\nRTL = {"ar"}                                                   # right-to-left languages', t)
t = sub1(r"""out = replace_one\(out, r'<html lang="\[\^"\]\*"', '<html lang="%s"' % lang\)""",
         """out = replace_one(out, r'<html lang="[^"]*"', '<html lang="%s"%s' % (lang, ' dir="rtl"' if lang in RTL else ""))""", t)
b.write_text(t, encoding="utf-8")

# ---- build_pages.py -------------------------------------------------------------
bp = HERE / "build_pages.py"
u = bp.read_text(encoding="utf-8")
u = sub1(r'<html lang="\{lang\}">', '<html lang="{lang}"{dir_attr}>', u)
u = sub1(r"    head = f'''<!DOCTYPE html>", "    dir_attr = ' dir=\"rtl\"' if lang in B.RTL else \"\"\n    head = f'''<!DOCTYPE html>", u)
bp.write_text(u, encoding="utf-8")

# ---- pages_text.py -------------------------------------------------------------------
sys.path.insert(0, str(HERE))
import pages_text as P
assert len(L.TERMS_ID) == len(P.KINDS) == len(L.TERMS_AR), (len(L.TERMS_ID), len(P.KINDS), len(L.TERMS_AR))
for kind, a, c in zip(P.KINDS, L.TERMS_ID, L.TERMS_AR):
    assert (kind == "l") == isinstance(a, list) == isinstance(c, list)
    if kind == "l":
        assert len(a) == len(c)
p = HERE / "pages_text.py"
v = p.read_text(encoding="utf-8")
v = sub1(r'LANGS = \["en", "fr", "ru", "ja", "fil", "hi", "de", "es", "pt"\]', 'LANGS = ["en", "fr", "ru", "ja", "fil", "hi", "de", "es", "pt", "id", "ar"]', v)
v += "\n\n# --- Indonesian and Arabic (added later) ---\n"
v += "BK_HOME += [%s, %s]\n" % (json.dumps(L.BK_HOME["id"], ensure_ascii=False), json.dumps(L.BK_HOME["ar"], ensure_ascii=False))
for kk in ("privacy", "terms"):
    v += "DESC[%r] += [%s, %s]\n" % (kk, json.dumps(L.DESC[kk]["id"], ensure_ascii=False), json.dumps(L.DESC[kk]["ar"], ensure_ascii=False))
v += "TERMS['id'] = %s\n" % json.dumps(L.TERMS_ID, ensure_ascii=False, indent=1)
v += "TERMS['ar'] = %s\n" % json.dumps(L.TERMS_AR, ensure_ascii=False, indent=1)
p.write_text(v, encoding="utf-8")
print("id + ar added")
