#!/usr/bin/env python3
"""v9 keyword pass: merges the new SEO copy into tools/template.html (all 11 languages).
Run once from the project folder:  python3 tools/seo_d.py   then   python3 tools/build.py
Order of every list: en fr ru ja fil hi de es pt id ar"""
import json, re
from pathlib import Path

T = Path(__file__).resolve().parent / "template.html"
src = T.read_text(encoding="utf-8")
i = src.index("var D=") + 6
j = src.index("},LS=[", i) + 1
D = json.loads(src[i:j])
A = '<a href="/guide/" data-page="guide">'

NEW = {
"sub": ["Free online random number picker. Pick a range and let chance choose.",
 "Générateur de nombres aléatoires en ligne, gratuit. Choisissez une plage et laissez le hasard décider.",
 "Бесплатный онлайн-генератор случайных чисел. Выберите диапазон — остальное решит случай.",
 "無料のオンライン乱数ジェネレーター。範囲を選んで、あとは運に任せよう。",
 "Libreng online random number picker. Pumili ng range at hayaang ang tsansa ang magpasya.",
 "मुफ़्त ऑनलाइन रैंडम नंबर पिकर। रेंज चुनें और संयोग को तय करने दें।",
 "Kostenloser Zufallszahlengenerator online. Wähle einen Bereich und lass den Zufall entscheiden.",
 "Generador de números aleatorios en línea, gratis. Elige un rango y deja que decida el azar.",
 "Gerador de números aleatórios online e grátis. Escolha um intervalo e deixe a sorte decidir.",
 "Pemilih angka acak online gratis. Pilih rentang dan biarkan keberuntungan memutuskan.",
 "مولّد أرقام عشوائية مجاني عبر الإنترنت. اختر نطاقًا ودع الحظ يقرر."],
"desc": ["Free random number generator online. Pick a number from 1–10, 1–100, 1–1,000 or any range, with fun animations. Fast, simple, no sign-up.",
 "Générateur de nombres aléatoires gratuit en ligne. Tirez un nombre de 1 à 10, 1 à 100, 1 à 1 000 ou toute plage, avec animations. Rapide, sans inscription.",
 "Бесплатный генератор случайных чисел онлайн. Число от 1 до 10, 100, 1000 или в любом диапазоне, с анимацией. Быстро, без регистрации.",
 "無料のオンライン乱数ジェネレーター。1〜10、1〜100、1〜1,000など好きな範囲で数字を選べます。アニメ付き、登録不要で簡単。",
 "Libreng online random number generator. Pumili ng numero mula 1–10, 1–100, 1–1,000 o anumang range, may animation. Mabilis, walang sign-up.",
 "मुफ़्त ऑनलाइन रैंडम नंबर जनरेटर। 1–10, 1–100, 1–1,000 या कोई भी रेंज चुनें, एनीमेशन के साथ। तेज़, आसान, साइन-अप की ज़रूरत नहीं।",
 "Kostenloser Zufallszahlengenerator online. Zahl von 1–10, 1–100, 1–1.000 oder beliebigem Bereich, mit Animationen. Schnell, einfach, ohne Anmeldung.",
 "Generador de números aleatorios gratis en línea. Elige un número de 1–10, 1–100, 1–1.000 o cualquier rango, con animaciones. Rápido, sin registro.",
 "Gerador de números aleatórios grátis online. Sorteie de 1–10, 1–100, 1–1.000 ou qualquer intervalo, com animações. Rápido, simples, sem cadastro.",
 "Generator angka acak online gratis. Pilih angka 1–10, 1–100, 1–1.000 atau rentang apa pun, dengan animasi. Cepat, mudah, tanpa daftar.",
 "مولّد أرقام عشوائية مجاني عبر الإنترنت. اختر رقمًا من 1–10 أو 1–100 أو 1–1,000 أو أي نطاق مع رسوم متحركة. سريع وبسيط وبلا تسجيل."],
"about_p2": [
 "Use it as a random number picker online for games, giveaways, classroom turns or everyday decisions. This modern, interactive random number generator has animation and visual effects, works on mobile with no signup or login, and is simple and easy to use in light or dark mode. New to random numbers? Read the %srandom number generator guide</a>.",
 "Utilisez-le comme sélecteur de nombres aléatoires en ligne pour les jeux, les tirages au sort, les tours de classe ou les décisions du quotidien. Ce générateur moderne et interactif propose des animations et des effets visuels, fonctionne sur mobile sans inscription ni connexion, et reste simple et facile à utiliser en mode clair ou sombre. Nouveau ? Lisez le %sguide du générateur de nombres aléatoires</a>.",
 "Используйте его как онлайн-выбор случайного числа для игр, розыгрышей, занятий в классе или повседневных решений. Это современный интерактивный генератор с анимацией и визуальными эффектами: он работает на телефоне без регистрации и входа, прост и удобен в светлой и тёмной теме. Впервые? Прочитайте %sруководство по генератору случайных чисел</a>.",
 "ゲーム、プレゼント企画、授業での指名、日々の決めごとに使えるオンラインのランダム数字ピッカーです。アニメーションと視覚効果を備えたモダンでインタラクティブな乱数ジェネレーターで、スマートフォンでも登録・ログイン不要、ライト／ダークモードに対応したシンプルで使いやすい設計です。初めての方は%s乱数ジェネレーターのガイド</a>をご覧ください。",
 "Gamitin ito bilang random number picker online para sa mga laro, giveaway, turn sa klase o pang-araw-araw na desisyon. Modern at interactive itong random number generator na may animation at visual effects, gumagana sa mobile nang walang signup o login, at simple at madaling gamitin sa light o dark mode. Bago ka ba? Basahin ang %sgabay sa random number generator</a>.",
 "इसे खेलों, गिवअवे, कक्षा में बारी तय करने या रोज़मर्रा के फ़ैसलों के लिए ऑनलाइन रैंडम नंबर पिकर की तरह इस्तेमाल करें। यह आधुनिक, इंटरैक्टिव रैंडम नंबर जनरेटर एनीमेशन और विज़ुअल इफ़ेक्ट के साथ आता है, मोबाइल पर बिना साइन-अप या लॉगिन के चलता है, और लाइट या डार्क मोड में सरल और आसान है। नए हैं? %sरैंडम नंबर जनरेटर गाइड</a> पढ़ें।",
 "Nutze ihn als Zufallszahlen-Picker online für Spiele, Verlosungen, Klassenrunden oder Alltagsentscheidungen. Dieser moderne, interaktive Zufallszahlengenerator bietet Animationen und visuelle Effekte, läuft auf dem Handy ohne Anmeldung oder Login und ist im hellen und dunklen Modus einfach zu bedienen. Neu hier? Lies den %sLeitfaden zum Zufallszahlengenerator</a>.",
 "Úsalo como selector de números aleatorios en línea para juegos, sorteos, turnos en clase o decisiones cotidianas. Este generador moderno e interactivo incluye animaciones y efectos visuales, funciona en el móvil sin registro ni inicio de sesión, y es sencillo y fácil de usar en modo claro u oscuro. ¿Eres nuevo? Lee la %sguía del generador de números aleatorios</a>.",
 "Use como sorteador de números online para jogos, sorteios, a vez de cada aluno na sala ou decisões do dia a dia. Este gerador moderno e interativo tem animações e efeitos visuais, funciona no celular sem cadastro nem login e é simples e fácil de usar no modo claro ou escuro. Novo por aqui? Leia o %sguia do gerador de números aleatórios</a>.",
 "Gunakan sebagai pemilih angka acak online untuk game, giveaway, giliran di kelas, atau keputusan sehari-hari. Generator angka acak yang modern dan interaktif ini punya animasi dan efek visual, berjalan di ponsel tanpa daftar atau login, serta sederhana dan mudah dipakai di mode terang maupun gelap. Baru mulai? Baca %spanduan generator angka acak</a>.",
 "استخدمه كأداة لاختيار رقم عشوائي عبر الإنترنت للألعاب والسحوبات ودور الطلاب في الصف أو القرارات اليومية. هذا المولّد الحديث والتفاعلي يوفر رسومًا متحركة ومؤثرات بصرية، ويعمل على الجوال بلا تسجيل أو دخول، وهو بسيط وسهل الاستخدام في الوضعين الفاتح والداكن. جديد هنا؟ اقرأ %sدليل مولّد الأرقام العشوائية</a>."],
"use_p": ["Use Randomly as a random number generator for games, giveaways, contests, students and classroom turns, picking a winner, or decision making.",
 "Utilisez Randomly comme générateur de nombres aléatoires pour les jeux, les concours et tirages au sort, les élèves et la classe, pour désigner un gagnant ou pour prendre une décision.",
 "Используйте Randomly как генератор случайных чисел для игр, розыгрышей и конкурсов, для учеников и класса, чтобы выбрать победителя или принять решение.",
 "ゲーム、プレゼント企画やコンテスト、生徒・授業、当選者の選出、意思決定に使える乱数ジェネレーターとしてRandomlyをご利用ください。",
 "Gamitin ang Randomly bilang random number generator para sa mga laro, giveaway, paligsahan, estudyante at klase, pagpili ng mananalo, o paggawa ng desisyon.",
 "Randomly को गेम, गिवअवे, प्रतियोगिताओं, छात्रों और कक्षा, विजेता चुनने या फ़ैसले लेने के लिए रैंडम नंबर जनरेटर की तरह इस्तेमाल करें।",
 "Nutze Randomly als Zufallszahlengenerator für Spiele, Verlosungen, Wettbewerbe, Schüler und Klassenzimmer, zur Gewinnerauswahl oder zur Entscheidungsfindung.",
 "Usa Randomly como generador de números aleatorios para juegos, sorteos, concursos, estudiantes y clase, para elegir un ganador o para tomar decisiones.",
 "Use o Randomly como gerador de números aleatórios para jogos, sorteios, concursos, estudantes e sala de aula, para escolher um vencedor ou tomar decisões.",
 "Gunakan Randomly sebagai generator angka acak untuk game, giveaway, kontes, siswa dan kelas, memilih pemenang, atau membantu mengambil keputusan.",
 "استخدم Randomly كمولّد أرقام عشوائية للألعاب والسحوبات والمسابقات والطلاب والفصل الدراسي واختيار الفائز واتخاذ القرارات."],
"u3": ["Giveaways and contests","Tirages au sort et concours","Розыгрыши и конкурсы","プレゼント企画とコンテスト","Giveaway at paligsahan","गिवअवे और प्रतियोगिताएँ","Verlosungen und Wettbewerbe","Sorteos y concursos","Sorteios e concursos","Giveaway dan kontes","السحوبات والمسابقات"],
"u4": ["Picking a winner","Désigner un gagnant","Выбор победителя","当選者の選出","Pagpili ng mananalo","विजेता चुनना","Gewinner auswählen","Elegir un ganador","Escolher um vencedor","Memilih pemenang","اختيار الفائز"],
"rx_p": ["Enter your minimum and maximum, or tap a quick range, then reveal a random whole number.",
 "Saisissez votre minimum et votre maximum, ou touchez une plage rapide, puis révélez un nombre entier aléatoire.",
 "Введите минимум и максимум или выберите быстрый диапазон и откройте случайное целое число.",
 "最小値と最大値を入力するか、クイック範囲をタップして、ランダムな整数を表示します。",
 "Ilagay ang minimum at maximum, o pumili ng quick range, saka ibunyag ang random na buong numero.",
 "न्यूनतम और अधिकतम दर्ज करें या कोई त्वरित रेंज चुनें, फिर एक रैंडम पूर्ण संख्या दिखाएँ।",
 "Gib Minimum und Maximum ein oder tippe auf einen Schnellbereich und enthülle eine zufällige ganze Zahl.",
 "Escribe tu mínimo y máximo, o toca un rango rápido, y revela un número entero aleatorio.",
 "Digite o mínimo e o máximo, ou toque em um intervalo rápido, e revele um número inteiro aleatório.",
 "Masukkan minimum dan maksimum, atau ketuk rentang cepat, lalu tampilkan bilangan bulat acak.",
 "أدخل الحد الأدنى والأقصى أو اضغط على نطاق سريع، ثم اكشف عددًا صحيحًا عشوائيًا."],
"q17": ["Is there a random number generator without signup or login?","Existe-t-il un générateur de nombres aléatoires sans inscription ni connexion ?","Есть ли генератор случайных чисел без регистрации и входа?","登録やログイン不要の乱数ジェネレーターはありますか？","May random number generator ba na walang signup o login?","क्या बिना साइन-अप या लॉगिन वाला रैंडम नंबर जनरेटर है?","Gibt es einen Zufallszahlengenerator ohne Anmeldung oder Login?","¿Hay un generador de números aleatorios sin registro ni inicio de sesión?","Existe um gerador de números aleatórios sem cadastro nem login?","Apakah ada generator angka acak tanpa daftar atau login?","هل يوجد مولّد أرقام عشوائية بدون تسجيل أو تسجيل دخول؟"],
"a17": ["Yes. Randomly is a free random number generator with no signup and no login. Open the page, choose a range, and reveal your number. There is nothing to install.",
 "Oui. Randomly est un générateur gratuit, sans inscription ni connexion. Ouvrez la page, choisissez une plage et révélez votre nombre. Rien à installer.",
 "Да. Randomly — бесплатный генератор без регистрации и входа. Откройте страницу, выберите диапазон и узнайте число. Ничего устанавливать не нужно.",
 "はい。Randomlyは無料で、登録もログインも不要です。ページを開いて範囲を選び、数字を表示するだけ。インストールも不要です。",
 "Oo. Libre ang Randomly at walang signup o login. Buksan ang page, pumili ng range, at ibunyag ang numero. Walang kailangang i-install.",
 "हाँ। Randomly मुफ़्त है और इसमें साइन-अप या लॉगिन नहीं चाहिए। पेज खोलें, रेंज चुनें और अपना नंबर देखें। कुछ इंस्टॉल करने की ज़रूरत नहीं।",
 "Ja. Randomly ist kostenlos und braucht weder Anmeldung noch Login. Seite öffnen, Bereich wählen, Zahl enthüllen. Nichts zu installieren.",
 "Sí. Randomly es gratuito y no requiere registro ni inicio de sesión. Abre la página, elige un rango y revela tu número. No hay nada que instalar.",
 "Sim. O Randomly é grátis e não exige cadastro nem login. Abra a página, escolha um intervalo e revele seu número. Nada para instalar.",
 "Ya. Randomly gratis dan tidak perlu daftar atau login. Buka halaman, pilih rentang, lalu tampilkan angkanya. Tidak ada yang perlu diinstal.",
 "نعم. Randomly مجاني ولا يتطلب تسجيلًا أو تسجيل دخول. افتح الصفحة واختر نطاقًا واكشف رقمك. لا حاجة لتثبيت أي شيء."],
"q18": ["Can I use it for giveaways, contests or picking a winner?","Puis-je l'utiliser pour des tirages au sort, des concours ou pour désigner un gagnant ?","Можно ли использовать для розыгрышей, конкурсов и выбора победителя?","プレゼント企画やコンテスト、当選者の選出に使えますか？","Magagamit ba ito sa giveaway, paligsahan o pagpili ng mananalo?","क्या इसे गिवअवे, प्रतियोगिता या विजेता चुनने के लिए इस्तेमाल कर सकते हैं?","Kann ich ihn für Verlosungen, Wettbewerbe oder die Gewinnerauswahl nutzen?","¿Puedo usarlo para sorteos, concursos o elegir un ganador?","Posso usar para sorteios, concursos ou escolher um vencedor?","Bisakah dipakai untuk giveaway, kontes, atau memilih pemenang?","هل يمكنني استخدامه للسحوبات والمسابقات أو اختيار الفائز؟"],
"a18": ["Yes, for casual giveaways, contests and classroom draws. Number your entries, set the range to match, and pick a number. For regulated draws, valuable prizes or anything that must be legally certified, use an official method instead.",
 "Oui, pour des tirages au sort, concours et jeux de classe informels. Numérotez les participants, réglez la plage en conséquence et tirez un nombre. Pour un tirage réglementé, des lots de valeur ou tout cas exigeant une certification, utilisez une méthode officielle.",
 "Да, для неформальных розыгрышей, конкурсов и классных игр. Пронумеруйте участников, задайте нужный диапазон и выберите число. Для регулируемых розыгрышей, ценных призов и случаев, где нужна сертификация, используйте официальный метод.",
 "はい、気軽なプレゼント企画、コンテスト、授業での抽選に使えます。参加者に番号を振り、範囲を合わせて数字を選びます。法的規制のある抽選や高額な賞品、認証が必要な場合は公式な方法を使ってください。",
 "Oo, para sa kaswal na giveaway, paligsahan at palaro sa klase. Bigyan ng numero ang mga kalahok, itugma ang range, at pumili ng numero. Para sa reguladong raffle, mahahalagang premyo o kailangang may sertipikasyon, gumamit ng opisyal na paraan.",
 "हाँ, आम गिवअवे, प्रतियोगिताओं और कक्षा के ड्रॉ के लिए। प्रतिभागियों को नंबर दें, रेंज उसी हिसाब से सेट करें और नंबर चुनें। नियमों से बंधे ड्रॉ, कीमती इनाम या प्रमाणन वाले मामलों में आधिकारिक तरीका अपनाएँ।",
 "Ja, für zwanglose Verlosungen, Wettbewerbe und Klassenspiele. Nummeriere die Teilnehmenden, stelle den passenden Bereich ein und ziehe eine Zahl. Für regulierte Ziehungen, wertvolle Preise oder zertifizierungspflichtige Fälle nutze ein offizielles Verfahren.",
 "Sí, para sorteos, concursos y dinámicas de clase informales. Numera a los participantes, ajusta el rango y elige un número. Para sorteos regulados, premios de valor o casos que exijan certificación, usa un método oficial.",
 "Sim, para sorteios, concursos e brincadeiras de sala informais. Numere os participantes, ajuste o intervalo e sorteie um número. Para sorteios regulamentados, prêmios valiosos ou casos que exijam certificação, use um método oficial.",
 "Bisa, untuk giveaway, kontes, dan undian kelas yang santai. Beri nomor peserta, sesuaikan rentang, lalu pilih angka. Untuk undian yang diatur hukum, hadiah bernilai besar, atau yang perlu sertifikasi, gunakan metode resmi.",
 "نعم، للسحوبات والمسابقات وألعاب الفصل غير الرسمية. رقّم المشاركين واضبط النطاق ثم اختر رقمًا. للسحوبات المنظَّمة قانونًا أو الجوائز القيّمة أو ما يتطلب اعتمادًا رسميًا، استخدم طريقة رسمية."],
}
NEW["about_p2"] = [v % A for v in NEW["about_p2"]]
for k, v in NEW.items():
    assert len(v) == 11, k
    D[k] = v

# headings for the extra range cards, derived from the existing 1-100 / 1-1,000 headings
def swap(s, n):
    return re.sub(r"100$", n, s)
D["r10_h"] = [swap(h, "10") for h in D["r100_h"]]
D["r50_h"] = [swap(h, "50") for h in D["r100_h"]]
D["r10k_h"] = [re.sub(r"1([ ,.])000$", r"10\g<1>000", h) for h in D["r1k_h"]]
for k in ("r10_h", "r50_h", "r10k_h"):
    assert all(a != b for a, b in zip(D[k], D["r100_h"])), k

src = src[:i] + json.dumps(D, ensure_ascii=False, separators=(",", ":")) + src[j:]

def sub1(pat, rep, s, flags=0):
    s2, n = re.subn(pat, lambda m: rep, s, count=1, flags=flags)
    assert n == 1, pat
    return s2

# 1) about_p2 default (English) text
src = sub1(r'(<p style="margin-top:8px" data-trh="about_p2">).*?(</p>)', "", src) if False else src
src = re.sub(r'(<p style="margin-top:8px" data-trh="about_p2">).*?(</p></div>)',
             lambda m: m.group(1) + NEW["about_p2"][0] + m.group(2), src, count=1, flags=re.S)
# hero subtitle default
src = re.sub(r'(<p data-tr="sub">).*?(</p>)', lambda m: m.group(1) + NEW["sub"][0] + m.group(2), src, count=1)
# chips
src = re.sub(r'(<li data-tr="u3">).*?(</li>)', lambda m: m.group(1) + "Giveaways and contests" + m.group(2), src, count=1)
src = re.sub(r'(<li data-tr="u4">).*?(</li>)', lambda m: m.group(1) + "Picking a winner" + m.group(2), src, count=1)
# use-case sentence under the chips
src = sub1(r'(<li data-tr="u8">[^<]*</li>\n</ul>)', '\\1', src) if False else src
src = src.replace('<li data-tr="u8">Everyday choices</li>\n</ul></div>',
                  '<li data-tr="u8">Everyday choices</li>\n</ul>\n<p style="margin-top:12px" data-tr="use_p">%s</p></div>' % NEW["use_p"][0], 1)
assert 'data-tr="use_p"' in src

# 2) range cards: 1-10, 1-50, 1-100, 1-1,000, 1-10,000, 1-1,000,000
def card(h, hk, pk, ptxt, hid):
    return ('<section class="rcard" aria-labelledby="%s"><details class="sec"><summary><h2 id="%s" data-tr="%s">%s</h2></summary>'
            '<div class="sec-body"><p data-tr="%s">%s</p></div></details></section>\n') % (hid, hid, hk, h, pk, ptxt)
rx = NEW["rx_p"][0]
c10 = card("Random Number Generator 1–10", "r10_h", "rx_p", rx, "r10-h")
c50 = card("Random Number Generator 1–50", "r50_h", "rx_p", rx, "r50-h")
c10k = card("Random Number Generator 1–10,000", "r10k_h", "rx_p", rx, "r10k-h")
src = src.replace('<section class="rcard" aria-labelledby="r100-h">', c10 + c50 + '<section class="rcard" aria-labelledby="r100-h">', 1)
src = src.replace('<section class="rcard" aria-labelledby="r1m-h">', c10k + '<section class="rcard" aria-labelledby="r1m-h">', 1)

# 3) two more FAQ items (they sit inside "Show All FAQs", so the page stays short)
faq_new = ('<details><summary data-tr="q17">%s</summary><p data-tr="a17">%s</p></details>\n'
           '<details><summary data-tr="q18">%s</summary><p data-tr="a18">%s</p></details>\n') % (
           NEW["q17"][0], NEW["a17"][0], NEW["q18"][0], NEW["a18"][0])
m = re.search(r'(<details><summary data-tr="q16">.*?</details>\n)', src, re.S)
assert m
src = src[:m.end()] + faq_new + src[m.end():]
src = src.replace("[1,7,8,6,4,9,10,11,2,3,12,5,13,14,15,16].forEach", "[1,7,8,6,4,9,10,11,2,3,12,5,13,14,15,16,17,18].forEach", 1)

# 4) structured data (English WebApplication block) + build.py FAQ order
old_desc = "Free random number generator and online number picker. Choose any range from 1 to 1,000,000 and reveal your number with fun animations. No sign-up."
src = src.replace(old_desc, "Free online random number generator and number picker. Pick a number from 1-10, 1-100, 1-1,000 or any range up to 1,000,000, with fun animations. No sign-up or login.")
src = src.replace('"Random whole numbers from 1 to 1,000,000"', '"Random numbers from 1-10, 1-50, 1-100, 1-1,000, 1-10,000 up to 1,000,000"')
T.write_text(src, encoding="utf-8")

B = T.parent / "build.py"
b = B.read_text(encoding="utf-8")
b = b.replace("FAQ_ORDER = [1, 7, 8, 6, 4, 9, 10, 11, 2, 3, 12, 5, 13, 14, 15, 16]", "FAQ_ORDER = [1, 7, 8, 6, 4, 9, 10, 11, 2, 3, 12, 5, 13, 14, 15, 16, 17, 18]")
B.write_text(b, encoding="utf-8")
print("template.html and build.py updated")
