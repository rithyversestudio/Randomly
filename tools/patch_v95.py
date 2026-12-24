#!/usr/bin/env python3
"""v95 - SEO: the home page's search description (meta, Open Graph, Twitter) is about the number generator itself, in all 11 languages.
Patches site/ directly (like v83-v94; do NOT re-run build.py). Safe to run twice.   python3 tools/patch_v95.py"""
import re, sys
from pathlib import Path
SITE = Path(__file__).resolve().parent.parent / "site"
D = {
 "en": "Free random number generator. Pick a range, then reveal a fair random number with a wheel, crate, card draw or cloud rain. No sign-up.",
 "fr": "Générateur de nombres aléatoires gratuit. Choisissez une plage, puis découvrez un nombre équitable avec une roue, une caisse, un tirage de carte ou la pluie. Sans inscription.",
 "ru": "Бесплатный генератор случайных чисел. Выберите диапазон и узнайте честное число с помощью колеса, ящика, карты или дождя. Без регистрации.",
 "ja": "無料のランダム数字ジェネレーター。範囲を選んで、ルーレット、クレート、カード、雨雲の演出で公平な乱数を発表。登録不要。",
 "fil": "Libreng random number generator. Pumili ng saklaw, saka ibunyag ang patas na numero gamit ang gulong, crate, card draw o ulan. Walang sign-up.",
 "hi": "मुफ़्त रैंडम नंबर जनरेटर। रेंज चुनें और व्हील, क्रेट, कार्ड ड्रा या क्लाउड रेन से एक निष्पक्ष संख्या जानें। साइन-अप की ज़रूरत नहीं।",
 "de": "Kostenloser Zufallszahlengenerator. Wähle einen Bereich und enthülle eine faire Zufallszahl mit Rad, Kiste, Kartenzug oder Wolkenregen. Ohne Anmeldung.",
 "es": "Generador de números aleatorios gratis. Elige un rango y descubre un número justo con ruleta, caja, carta o lluvia. Sin registro.",
 "pt": "Gerador de números aleatórios grátis. Escolha um intervalo e revele um número justo com roleta, caixa, carta ou chuva. Sem cadastro.",
 "id": "Generator angka acak gratis. Pilih rentang, lalu ungkap angka yang adil dengan roda, peti, kartu, atau hujan awan. Tanpa daftar.",
 "ar": "مولد أرقام عشوائية مجاني. اختر نطاقًا ثم اكشف رقمًا عادلًا بعجلة أو صندوق أو سحب بطاقة أو مطر الغيوم. بدون تسجيل.",
}
PATS = [r'(<meta name="description" content=")[^"]*(")', r'(<meta property="og:description" content=")[^"]*(")', r'(<meta name="twitter:description" content=")[^"]*(")']
for lang, text in D.items():
    f = SITE / ("index.html" if lang == "en" else lang + "/index.html")
    s = f.read_text(encoding="utf-8"); head_end = s.index("</head>"); head = s[:head_end]
    for p in PATS:
        head, n = re.subn(p, lambda m: m.group(1) + text + m.group(2), head, count=1)
        if n != 1: sys.exit("missing %s in %s" % (p, f))
    f.write_text(head + s[head_end:], encoding="utf-8"); print("ok", f.relative_to(SITE))
