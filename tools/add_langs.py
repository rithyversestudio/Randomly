#!/usr/bin/env python3
"""One-time: append Spanish (es) and Brazilian Portuguese (pt) to the site.
Edits template.html (dictionary D, language lists), pages_text.py and build.py in place."""
import json, re, sys
from pathlib import Path
import lang_es_pt as L

HERE = Path(__file__).resolve().parent
tpl = HERE / "template.html"
s = tpl.read_text(encoding="utf-8")

# ---- 1. dictionary ------------------------------------------------------
i = s.index("var D=") + 6
j = s.index("},LS=[", i) + 1
D = json.loads(s[i:j])
if len(next(iter(D.values()))) != 7:
    sys.exit("template already has more than 7 languages")
missing = [k for k in D if k not in L.ES or k not in L.PT]
extra = [k for k in list(L.ES) + list(L.PT) if k not in D]
if missing or extra:
    sys.exit("missing %s extra %s" % (missing, extra))
for k in D:
    D[k] = D[k] + [L.ES[k], L.PT[k]]
s = s[:i] + json.dumps(D, ensure_ascii=False) + s[j:]

# ---- 2. language lists in the template -----------------------------------
def sub1(pat, new, text, n=1):
    out, c = re.subn(pat, lambda m: new, text)
    if c != n:
        sys.exit("pattern %r matched %d times, expected %d" % (pat, c, n))
    return out

s = sub1(r"LS=\['en','fr','ru','ja','fil','hi','de'\]", "LS=['en','fr','ru','ja','fil','hi','de','es','pt']", s)
s = sub1(r"de:'de-DE'\}", "de:'de-DE',es:'es-ES',pt:'pt-BR'}", s)
s = sub1(r'<option value="de">DE</option>', '<option value="de">DE</option><option value="es">ES</option><option value="pt">PT</option>', s)
s = sub1(r'"inLanguage":\["en","fr","ru","ja","fil","hi","de"\]', '"inLanguage":["en","fr","ru","ja","fil","hi","de","es","pt"]', s, 2)
s = sub1(r"7 languages", "9 languages", s)
tpl.write_text(s, encoding="utf-8")

# ---- 3. build.py -----------------------------------------------------------
b = HERE / "build.py"
t = b.read_text(encoding="utf-8")
t = sub1(r'LANGS = \["en", "fr", "ru", "ja", "fil", "hi", "de"\]', 'LANGS = ["en", "fr", "ru", "ja", "fil", "hi", "de", "es", "pt"]', t)
t = sub1(r'"fil": "fil_PH", "hi": "hi_IN", "de": "de_DE"\}', '"fil": "fil_PH", "hi": "hi_IN", "de": "de_DE", "es": "es_ES", "pt": "pt_BR"}', t)
t = sub1(r'"hi": "हिन्दी", "en": "English"|"hi": "हिन्दी", "de": "Deutsch"\}', '"hi": "हिन्दी", "de": "Deutsch", "es": "Español", "pt": "Português"}', t)
b.write_text(t, encoding="utf-8")

# ---- 4. pages_text.py --------------------------------------------------------
sys.path.insert(0, str(HERE))
import pages_text as P
assert len(L.TERMS_ES) == len(P.KINDS) == len(L.TERMS_PT), (len(L.TERMS_ES), len(P.KINDS), len(L.TERMS_PT))
for kind, a, c in zip(P.KINDS, L.TERMS_ES, L.TERMS_PT):
    assert (kind == "l") == isinstance(a, list) == isinstance(c, list)
    if kind == "l":
        assert len(a) == len(c)
p = HERE / "pages_text.py"
u = p.read_text(encoding="utf-8")
u = sub1(r'LANGS = \["en", "fr", "ru", "ja", "fil", "hi", "de"\]', 'LANGS = ["en", "fr", "ru", "ja", "fil", "hi", "de", "es", "pt"]', u)
u += "\n\n# --- Spanish and Brazilian Portuguese (added later) ---\n"
u += "BK_HOME += [%s, %s]\n" % (json.dumps(L.BK_HOME["es"], ensure_ascii=False), json.dumps(L.BK_HOME["pt"], ensure_ascii=False))
for k in ("privacy", "terms"):
    u += "DESC[%r] += [%s, %s]\n" % (k, json.dumps(L.DESC[k]["es"], ensure_ascii=False), json.dumps(L.DESC[k]["pt"], ensure_ascii=False))
u += "TERMS['es'] = %s\n" % json.dumps(L.TERMS_ES, ensure_ascii=False, indent=1)
u += "TERMS['pt'] = %s\n" % json.dumps(L.TERMS_PT, ensure_ascii=False, indent=1)
p.write_text(u, encoding="utf-8")
print("languages added")
