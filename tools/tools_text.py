#!/usr/bin/env python3
"""
Extra tool pages (Dice Roller, Coin Flip, Number Cup Shuffle) - texts in all 11 languages + the page body builder.
Order of every list:  en, fr, ru, ja, fil, hi, de, es, pt, id, ar   (same as LANGS in build.py)

To add a tool later: add its slug to TOOLS, its texts to T, a body function and a card in template.html.
"""
import html
import json

import tool_ui as TU

LANGS = ["en", "fr", "ru", "ja", "fil", "hi", "de", "es", "pt", "id", "ar"]
TOOLS = ["dice", "coin-flip"]

# ---------------------------------------------------------------- home-page section + footer keys
# (these are merged into the template dictionary D by  python3 tools/tools_text.py --merge)
HOME = {
    "mt_h": ["More tools", "Plus d'outils", "Другие инструменты", "その他のツール", "Iba pang tool", "और टूल",
             "Weitere Tools", "Más herramientas", "Mais ferramentas", "Alat lainnya", "المزيد من الأدوات"],
    "mt_p": ["Free random tools that work right in your browser.",
             "Des outils aléatoires gratuits, directement dans votre navigateur.",
             "Бесплатные инструменты случайного выбора прямо в браузере.",
             "ブラウザですぐ使える無料のランダムツール。",
             "Mga libreng random tool na gumagana mismo sa browser mo.",
             "आपके ब्राउज़र में ही चलने वाले मुफ़्त रैंडम टूल।",
             "Kostenlose Zufallstools, die direkt im Browser laufen.",
             "Herramientas aleatorias gratuitas que funcionan en tu navegador.",
             "Ferramentas aleatórias gratuitas que funcionam direto no navegador.",
             "Alat acak gratis yang langsung berjalan di browser Anda.",
             "أدوات عشوائية مجانية تعمل مباشرة في متصفحك."],
    "t_dice_n": ["Dice Roller", "Lanceur de dés", "Бросок кубиков", "サイコロ", "Dice Roller", "पासा रोलर",
                 "Würfel", "Tirar dados", "Rolar dados", "Lempar Dadu", "رمي النرد"],
    "t_dice_d": ["Roll a die and see the number.",
                 "Lancez un dé et voyez le résultat.",
                 "Бросьте кубик и узнайте число.",
                 "サイコロを振って出目を確認。",
                 "Maghagis ng dice at tingnan ang numero.",
                 "पासा फेंकें और नंबर देखें।",
                 "Wirf einen Würfel und sieh die Zahl.",
                 "Tira un dado y mira el número.",
                 "Role um dado e veja o número.",
                 "Lempar satu dadu dan lihat angkanya.",
                 "ارمِ حجر نرد وشاهد الرقم."],
    "t_coin_n": ["Coin Flip", "Pile ou face", "Орёл или решка", "コイントス", "Coin Flip", "सिक्का उछालें",
                 "Münzwurf", "Cara o cruz", "Cara ou coroa", "Lempar Koin", "رمي العملة"],
    "t_coin_d": ["Flip a coin: heads or tails.",
                 "Lancez une pièce : pile ou face.",
                 "Подбросьте монету: орёл или решка.",
                 "コインを投げて表か裏か。",
                 "Magtapon ng barya: ulo o buntot.",
                 "सिक्का उछालें: चित या पट।",
                 "Wirf eine Münze: Kopf oder Zahl.",
                 "Lanza una moneda: cara o cruz.",
                 "Jogue uma moeda: cara ou coroa.",
                 "Lempar koin: gambar atau angka.",
                 "اقلب عملة: صورة أو كتابة."],
    "t_open": ["Open", "Ouvrir", "Открыть", "開く", "Buksan", "खोलें", "Öffnen", "Abrir", "Abrir", "Buka", "فتح"],
}

# ---------------------------------------------------------------- UI labels used inside the tools
L = {
    "roll": ["Roll", "Lancer", "Бросить", "振る", "Ihagis", "फेंकें", "Würfeln", "Tirar", "Rolar", "Lempar", "ارمِ"],
    "dice": ["Dice", "Dés", "Кубики", "個数", "Dice", "पासे", "Würfel", "Dados", "Dados", "Dadu", "النرد"],
    "sides": ["Sides", "Faces", "Граней", "面", "Mga gilid", "पक्ष", "Seiten", "Caras", "Lados", "Sisi", "الأوجه"],
    "total": ["Total", "Total", "Сумма", "合計", "Kabuuan", "कुल", "Summe", "Total", "Total", "Total", "المجموع"],
    "flip": ["Flip", "Lancer", "Подбросить", "投げる", "Ihagis", "उछालें", "Werfen", "Lanzar", "Jogar", "Lempar", "اقلب"],
    "heads": ["Heads", "Face", "Орёл", "表", "Ulo", "चित", "Kopf", "Cara", "Cara", "Gambar", "صورة"],
    "tails": ["Tails", "Pile", "Решка", "裏", "Buntot", "पट", "Zahl", "Cruz", "Coroa", "Angka", "كتابة"],
    "flips": ["Flips", "Lancers", "Бросков", "回数", "Mga hagis", "उछाल", "Würfe", "Lanzamientos", "Lançamentos",
              "Lemparan", "عدد الرميات"],
    "reset": ["Reset", "Réinitialiser", "Сбросить", "リセット", "I-reset", "रीसेट", "Zurücksetzen", "Reiniciar",
              "Redefinir", "Atur ulang", "إعادة تعيين"],
}
H_FAQ = ["FAQ", "FAQ", "Вопросы и ответы", "よくある質問", "Mga Madalas Itanong", "अक्सर पूछे जाने वाले प्रश्न",
         "Häufige Fragen", "Preguntas frecuentes", "Perguntas frequentes", "Pertanyaan umum", "الأسئلة الشائعة"]
MORE_GEN = ["Try the random number generator →", "Essayer le générateur de nombres aléatoires →",
            "Открыть генератор случайных чисел →", "乱数ジェネレーターを試す →",
            "Subukan ang random number generator →", "रैंडम नंबर जनरेटर आज़माएं →",
            "Zum Zufallszahlengenerator →", "Probar el generador de números aleatorios →",
            "Experimentar o gerador de números aleatórios →", "Coba generator angka acak →",
            "جرّب مولد الأرقام العشوائية ←"]

# ---------------------------------------------------------------- page texts
T = {
    "dice": {
        "h1": ["Dice Roller", "Lanceur de dés en ligne", "Бросок кубиков онлайн", "オンラインサイコロ",
               "Online Dice Roller", "ऑनलाइन पासा रोलर", "Würfel online", "Lanzador de dados en línea",
               "Rolar dados online", "Lempar Dadu Online", "رمي النرد أونلاين"],
        "desc": ["Free online dice roller. Roll a die and see the result instantly.",
                 "Lanceur de dé gratuit en ligne. Lancez un dé et voyez le résultat instantanément.",
                 "Бесплатный онлайн-бросок кубика. Бросайте кубик и сразу смотрите результат.",
                 "無料のオンラインサイコロ。サイコロを振って、出目をすぐに確認できます。",
                 "Libreng online dice roller. Maghagis ng dice at makita agad ang resulta.",
                 "मुफ़्त ऑनलाइन पासा रोलर। पासा फेंकें और नतीजा तुरंत देखें।",
                 "Kostenloser Online-Würfel. Wirf den Würfel und sieh das Ergebnis sofort.",
                 "Lanzador de dados en línea gratis. Tira un dado y mira el resultado al instante.",
                 "Rolador de dados online grátis. Role um dado e veja o resultado na hora.",
                 "Pelempar dadu online gratis. Lempar satu dadu dan lihat hasilnya seketika.",
                 "رمي نرد مجاني عبر الإنترنت. ارمِ حجر نرد وشاهد النتيجة فورًا."],
        "intro": ["Press Roll to throw the die. The result is drawn with your browser's cryptographic random source, so every side is equally likely and nothing is sent to a server.",
                 "Appuyez sur Lancer pour jeter le dé. Le résultat est tiré avec la source aléatoire cryptographique de votre navigateur : chaque face a la même probabilité et rien n'est envoyé à un serveur.",
                 "Нажмите «Бросить», чтобы бросить кубик. Результат определяется криптографическим источником случайности браузера, поэтому у каждой грани одинаковый шанс, а данные не отправляются на сервер.",
                 "「振る」を押すとサイコロを振ります。出目はブラウザの暗号論的乱数源で決まるため、どの面も同じ確率で出ます。データがサーバーに送られることはありません。",
                 "Pindutin ang Ihagis para ihagis ang dice. Pinipili ang resulta gamit ang cryptographic random source ng browser mo, kaya pantay ang tsansa ng bawat gilid at walang ipinapadala sa server.",
                 "पासा फेंकने के लिए फेंकें दबाएं। नतीजा आपके ब्राउज़र के क्रिप्टोग्राफ़िक रैंडम स्रोत से चुना जाता है, इसलिए हर पक्ष की संभावना बराबर है और कुछ भी सर्वर को नहीं भेजा जाता।",
                 "Drücke auf Würfeln, um den Würfel zu werfen. Das Ergebnis wird mit der kryptografischen Zufallsquelle deines Browsers bestimmt, sodass jede Seite gleich wahrscheinlich ist und nichts an einen Server gesendet wird.",
                 "Pulsa Tirar para lanzar el dado. El resultado se obtiene con la fuente aleatoria criptográfica de tu navegador, así que cada cara tiene la misma probabilidad y nada se envía a un servidor.",
                 "Toque em Rolar para lançar o dado. O resultado é sorteado com a fonte aleatória criptográfica do navegador, então cada lado tem a mesma chance e nada é enviado a um servidor.",
                 "Tekan Lempar untuk melempar dadu. Hasilnya dipilih dengan sumber acak kriptografi di browser Anda, sehingga setiap sisi punya peluang sama dan tidak ada yang dikirim ke server.",
                 "اضغط «ارمِ» لرمي حجر النرد. تُحدَّد النتيجة بمصدر العشوائية التشفيري في متصفحك، فيكون لكل وجه الاحتمال نفسه ولا يُرسل أي شيء إلى خادم."],
        "q1": ["Is this dice roller fair?", "Ce lanceur de dés est-il équitable ?", "Честно ли работает этот бросок кубиков?",
               "このサイコロは公平ですか？", "Patas ba ang dice roller na ito?", "क्या यह पासा रोलर निष्पक्ष है?",
               "Ist dieser Online-Würfel fair?", "¿Es justo este lanzador de dados?", "Este rolador de dados é justo?",
               "Apakah pelempar dadu ini adil?", "هل رمي النرد هذا عادل؟"],
        "a1": ["Yes. The roll uses your browser's cryptographic random generator, so every side has exactly the same chance.",
               "Oui. Le lancer utilise le générateur aléatoire cryptographique de votre navigateur : chaque face a exactement la même probabilité.",
               "Да. Бросок использует криптографический генератор случайных чисел браузера, поэтому у каждой грани строго одинаковый шанс.",
               "はい。出目はブラウザの暗号論的乱数生成器で決まるため、どの面も完全に同じ確率で出ます。",
               "Oo. Gumagamit ang hagis ng cryptographic random generator ng browser mo, kaya eksaktong pantay ang tsansa ng bawat gilid.",
               "हाँ। हर फेंक आपके ब्राउज़र के क्रिप्टोग्राफ़िक रैंडम जनरेटर का उपयोग करती है, इसलिए हर पक्ष की संभावना बिल्कुल बराबर है।",
               "Ja. Der Wurf nutzt den kryptografischen Zufallsgenerator deines Browsers, sodass jede Seite genau die gleiche Chance hat.",
               "Sí. La tirada usa el generador aleatorio criptográfico de tu navegador, así que cada cara tiene exactamente la misma probabilidad.",
               "Sim. A rolagem usa o gerador aleatório criptográfico do navegador, então cada lado tem exatamente a mesma chance.",
               "Ya. Lemparan memakai generator acak kriptografi di browser Anda, sehingga setiap sisi punya peluang yang sama persis.",
               "نعم. تستخدم الرمية مولّد العشوائية التشفيري في متصفحك، فيكون لكل وجه الاحتمال نفسه تمامًا."],
        "q2": ["Which dice can I roll?", "Quels dés puis-je lancer ?", "Какие кубики можно бросать?",
               "どんなサイコロが振れますか？", "Anong mga dice ang puwede kong ihagis?", "मैं कौन-से पासे फेंक सकता/सकती हूँ?",
               "Welche Würfel kann ich werfen?", "¿Qué dados puedo tirar?", "Quais dados posso rolar?",
               "Dadu apa saja yang bisa dilempar?", "أي أحجار نرد يمكنني رميها؟"],
        "a2": ["One standard six-sided die. That covers most board games and quick decisions.",
                 "Un dé classique à six faces. De quoi couvrir la plupart des jeux de société.",
                 "Один обычный шестигранный кубик. Этого хватает для большинства настольных игр.",
                 "標準的な6面サイコロを1個振れます。多くのボードゲームに対応できます。",
                 "Isang karaniwang dice na may anim na gilid. Sakop nito ang karamihan ng board game.",
                 "एक सामान्य छह-पक्षीय पासा। यह ज़्यादातर बोर्ड गेम के लिए काफ़ी है।",
                 "Ein normaler sechsseitiger Würfel. Das reicht für die meisten Brettspiele.",
                 "Un dado normal de seis caras. Sirve para la mayoría de juegos de mesa.",
                 "Um dado comum de seis lados. Atende à maioria dos jogos de tabuleiro.",
                 "Satu dadu standar enam sisi. Cukup untuk sebagian besar permainan papan.",
                 "حجر نرد عادي بستة أوجه. وهذا يكفي لمعظم الألعاب اللوحية."],
    },
    "coin-flip": {
        "h1": ["Coin Flip", "Pile ou face en ligne", "Орёл или решка онлайн", "オンラインコイントス",
               "Online Coin Flip", "ऑनलाइन सिक्का उछालें", "Münzwurf online", "Lanzar una moneda en línea",
               "Cara ou coroa online", "Lempar Koin Online", "رمي العملة أونلاين"],
        "desc": ["Free online coin flip. Heads or tails, a fair 50/50 every time.",
                 "Pile ou face gratuit en ligne. Un vrai 50/50 à chaque lancer.",
                 "Бесплатный онлайн-орёл или решка. Честные 50/50 при каждом броске.",
                 "無料のオンラインコイントス。毎回きっちり50対50で表か裏が決まります。",
                 "Libreng online coin flip. Ulo o buntot, patas na 50/50 sa bawat hagis.",
                 "मुफ़्त ऑनलाइन सिक्का उछालें। चित या पट, हर बार निष्पक्ष 50/50।",
                 "Kostenloser Online-Münzwurf. Kopf oder Zahl, jedes Mal ein faires 50/50.",
                 "Lanzamiento de moneda en línea gratis. Cara o cruz, un 50/50 justo cada vez.",
                 "Cara ou coroa online grátis. Um 50/50 justo a cada jogada.",
                 "Lempar koin online gratis. Gambar atau angka, adil 50/50 setiap kali.",
                 "رمي عملة مجاني عبر الإنترنت. صورة أو كتابة، 50/50 عادل في كل مرة."],
        "intro": ["Press Flip and the coin spins before landing on heads or tails. The result comes from your browser's cryptographic random source, so every flip is a fair 50/50 and nothing is sent to a server.",
                  "Appuyez sur Lancer : la pièce tourne puis retombe sur pile ou face. Le résultat vient de la source aléatoire cryptographique de votre navigateur : chaque lancer est un vrai 50/50 et rien n'est envoyé à un serveur.",
                  "Нажмите «Подбросить»: монета крутится и падает орлом или решкой. Результат берётся из криптографического источника случайности браузера, поэтому каждый бросок — честные 50/50, а данные не уходят на сервер.",
                  "「投げる」を押すとコインが回転し、表か裏で止まります。結果はブラウザの暗号論的乱数源で決まるため、毎回きっちり50対50で、データがサーバーに送られることもありません。",
                  "Pindutin ang Ihagis at iikot ang barya bago bumagsak sa ulo o buntot. Galing ang resulta sa cryptographic random source ng browser mo, kaya patas na 50/50 ang bawat hagis at walang ipinapadala sa server.",
                  "उछालें दबाएं और सिक्का घूमकर चित या पट पर गिरता है। नतीजा आपके ब्राउज़र के क्रिप्टोग्राफ़िक रैंडम स्रोत से आता है, इसलिए हर उछाल निष्पक्ष 50/50 है और कुछ भी सर्वर को नहीं भेजा जाता।",
                  "Drücke auf Werfen, die Münze dreht sich und landet auf Kopf oder Zahl. Das Ergebnis stammt aus der kryptografischen Zufallsquelle deines Browsers, jeder Wurf ist also ein faires 50/50, und nichts wird an einen Server gesendet.",
                  "Pulsa Lanzar y la moneda gira antes de caer en cara o cruz. El resultado sale de la fuente aleatoria criptográfica de tu navegador, así que cada lanzamiento es un 50/50 justo y nada se envía a un servidor.",
                  "Toque em Jogar e a moeda gira antes de cair em cara ou coroa. O resultado vem da fonte aleatória criptográfica do navegador, então cada jogada é um 50/50 justo e nada é enviado a um servidor.",
                  "Tekan Lempar dan koin berputar sebelum jatuh di gambar atau angka. Hasilnya berasal dari sumber acak kriptografi di browser Anda, sehingga setiap lemparan adil 50/50 dan tidak ada yang dikirim ke server.",
                  "اضغط «اقلب» فتدور العملة ثم تستقر على صورة أو كتابة. تأتي النتيجة من مصدر العشوائية التشفيري في متصفحك، فكل رمية 50/50 عادلة ولا يُرسل أي شيء إلى خادم."],
        "q1": ["Is the coin flip fair?", "Ce pile ou face est-il équitable ?", "Честный ли этот орёл или решка?",
               "このコイントスは公平ですか？", "Patas ba ang coin flip na ito?", "क्या यह सिक्का उछालना निष्पक्ष है?",
               "Ist der Münzwurf fair?", "¿Es justo el lanzamiento de moneda?", "O cara ou coroa é justo?",
               "Apakah lempar koin ini adil?", "هل رمي العملة عادل؟"],
        "a1": ["Yes. Heads and tails are decided by your browser's cryptographic random source. Each has a 50% chance on every flip, no matter what came before.",
               "Oui. Pile ou face est décidé par la source aléatoire cryptographique de votre navigateur. Chacun a 50 % de chances à chaque lancer, quel que soit le résultat précédent.",
               "Да. Результат определяет криптографический источник случайности браузера. При каждом броске у каждой стороны 50% шансов, независимо от предыдущих результатов.",
               "はい。表か裏かはブラウザの暗号論的乱数源で決まり、直前の結果に関係なく毎回50％の確率です。",
               "Oo. Ang ulo o buntot ay napagpapasyahan ng cryptographic random source ng browser mo. Bawat isa ay may 50% na tsansa sa bawat hagis, anuman ang nauna.",
               "हाँ। चित या पट का फ़ैसला आपके ब्राउज़र का क्रिप्टोग्राफ़िक रैंडम स्रोत करता है। पिछले नतीजे चाहे जो हों, हर उछाल में दोनों की संभावना 50% रहती है।",
               "Ja. Kopf oder Zahl entscheidet die kryptografische Zufallsquelle deines Browsers. Bei jedem Wurf hat jede Seite 50 % Chance, unabhängig von den Würfen davor.",
               "Sí. Cara o cruz lo decide la fuente aleatoria criptográfica de tu navegador. Cada una tiene un 50 % de probabilidad en cada lanzamiento, sin importar lo anterior.",
               "Sim. Cara ou coroa é decidido pela fonte aleatória criptográfica do navegador. Cada lado tem 50% de chance em toda jogada, não importa o resultado anterior.",
               "Ya. Gambar atau angka ditentukan oleh sumber acak kriptografi di browser Anda. Masing-masing berpeluang 50% di setiap lemparan, apa pun hasil sebelumnya.",
               "نعم. يحدد مصدر العشوائية التشفيري في متصفحك الصورة أو الكتابة. لكل منهما احتمال 50% في كل رمية مهما كانت النتائج السابقة."],
        "q2": ["Does the coin remember earlier flips?", "La pièce se souvient-elle des lancers précédents ?", "Помнит ли монета прошлые броски?",
               "コインは前の結果を覚えていますか？", "Naaalala ba ng barya ang mga nakaraang hagis?", "क्या सिक्का पिछले उछाल याद रखता है?",
               "Merkt sich die Münze frühere Würfe?", "¿La moneda recuerda los lanzamientos anteriores?", "A moeda lembra das jogadas anteriores?",
               "Apakah koin mengingat lemparan sebelumnya?", "هل تتذكر العملة الرميات السابقة؟"],
        "a2": ["No. Every flip is independent, so a streak of the same side doesn't make the other side any more likely next time.",
               "Non. Chaque lancer est indépendant : une série du même côté ne rend pas l'autre côté plus probable au lancer suivant.",
               "Нет. Каждый бросок независим, поэтому серия одной стороны не делает другую сторону вероятнее в следующий раз.",
               "いいえ。毎回の結果は独立していて、同じ面が続いても次に反対の面が出やすくなることはありません。",
               "Hindi. Independent ang bawat hagis, kaya hindi nagiging mas malamang ang kabilang panig kahit sunod-sunod ang parehong panig.",
               "नहीं। हर उछाल स्वतंत्र है, इसलिए एक ही पक्ष लगातार आने से अगली बार दूसरे पक्ष की संभावना नहीं बढ़ती।",
               "Nein. Jeder Wurf ist unabhängig, eine Serie derselben Seite macht die andere Seite beim nächsten Wurf nicht wahrscheinlicher.",
               "No. Cada lanzamiento es independiente, así que una racha del mismo lado no hace más probable el otro lado la próxima vez.",
               "Não. Cada jogada é independente, então uma sequência do mesmo lado não torna o outro lado mais provável na próxima vez.",
               "Tidak. Setiap lemparan independen, jadi rentetan sisi yang sama tidak membuat sisi lainnya lebih mungkin muncul berikutnya.",
               "لا. كل رمية مستقلة، فتكرار الوجه نفسه لا يجعل الوجه الآخر أكثر احتمالًا في المرة التالية."],
    },
}

import cup_text as _CT
TOOLS.append(_CT.SLUG)
T[_CT.SLUG] = _CT.T
L.update(_CT.L)
HOME.update(_CT.HOME)

for _slug, _d in T.items():
    for _k, _v in _d.items():
        assert len(_v) == 11, (_slug, _k, len(_v))
for _k, _v in list(L.items()) + list(HOME.items()):
    assert len(_v) == 11, _k
assert len(H_FAQ) == 11 and len(MORE_GEN) == 11

CSS = """
<style>
.tl{display:flex;flex-direction:column;align-items:center;gap:18px;padding:22px 16px;margin:0 0 22px;border-radius:18px;border:1px solid var(--line);background:var(--field)}
.tl-ctl{display:flex;gap:14px;flex-wrap:wrap;justify-content:center}
.tl-ctl label{display:flex;flex-direction:column;gap:6px;font-size:.8rem;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--mute)}
.tl-ctl select{min-width:96px;min-height:44px;padding:0 12px;border-radius:12px;border:1px solid var(--line);background:var(--card);color:var(--ink);font:inherit;font-size:1rem;font-weight:700}
.tl-ctl select:focus-visible,.tl-btn:focus-visible{outline:3px solid var(--brand);outline-offset:2px}
.tl-btn{min-height:48px;padding:0 34px;border:0;border-radius:999px;background:linear-gradient(135deg,var(--brand),var(--brand2));color:#fff;font:inherit;font-weight:800;font-size:1rem;cursor:pointer;box-shadow:0 6px 20px var(--glow);transition:transform .15s,box-shadow .15s}
.tl-btn:hover{transform:translateY(-1px)}
.tl-btn:active{transform:none}
.tl-btn.ghost{background:var(--card);color:var(--ink);border:1px solid var(--line);box-shadow:none;min-height:40px;padding:0 20px;font-size:.9rem}
.tl-dice{display:flex;flex-wrap:wrap;gap:12px;justify-content:center;min-height:76px}
.tl-die{display:grid;place-items:center;width:72px;height:72px;border-radius:16px;background:var(--card);border:2px solid var(--brand);color:var(--ink);font-size:1.7rem;font-weight:800;font-variant-numeric:tabular-nums;box-shadow:0 4px 14px var(--glow)}
.tl-dice.shake .tl-die{animation:tlshake .14s linear infinite}
@keyframes tlshake{0%{transform:rotate(-7deg) translateY(0)}50%{transform:rotate(7deg) translateY(-5px)}100%{transform:rotate(-7deg) translateY(0)}}
.tl-total{margin:0;min-height:1.6em;font-size:1.25rem;font-weight:800;color:var(--ink)}
.tl-coin{display:grid;place-items:center;width:150px;height:150px;border-radius:50%;background:linear-gradient(135deg,var(--brand),var(--brand2));color:#fff;font-size:1.3rem;font-weight:800;box-shadow:0 10px 30px var(--glow),inset 0 0 0 7px rgba(255,255,255,.18)}
.tl-coin.spin{animation:tlflip .85s cubic-bezier(.3,.6,.3,1)}
.tl-coin.hide span{opacity:0}
@keyframes tlflip{0%{transform:perspective(600px) rotateY(0) translateY(0)}50%{transform:perspective(600px) rotateY(540deg) translateY(-44px)}100%{transform:perspective(600px) rotateY(1080deg) translateY(0)}}
.tl-tally{margin:0;font-weight:700;color:var(--mute);font-variant-numeric:tabular-nums;text-align:center}
.tl-row{display:flex;gap:10px;flex-wrap:wrap;justify-content:center}
.doc .modal-body h4{font-size:1rem;margin:16px 0 4px}
@media(prefers-reduced-motion:reduce){.tl-dice.shake .tl-die,.tl-coin.spin{animation:none}}
</style>
"""

RND = ("function rnd(n){var c=window.crypto||window.msCrypto;if(!c||!c.getRandomValues)return Math.floor(Math.random()*n);"
       "var m=Math.floor(4294967296/n)*n,a=new Uint32Array(1);do{c.getRandomValues(a)}while(a[0]>=m);return a[0]%n}")


def _labels(i):
    d = {k: v[i] for k, v in L.items()}
    d.update(TU.common(i))          # history / skip / options strings re-used from the home page
    return d


def _js(i, code):
    lab = json.dumps(_labels(i), ensure_ascii=False).replace("</", "<\\/")
    return "<script>(function(){var L=%s;%s\n%s})();</script>" % (lab, RND, code)


DICE_JS = """
var dn=document.getElementById('dn'),ds=document.getElementById('ds'),dd=document.getElementById('dd'),dt=document.getElementById('dt'),btn=document.getElementById('dr'),busy=false;
var rm=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
function draw(v,t){dd.innerHTML='';v.forEach(function(x){var d=document.createElement('div');d.className='tl-die';d.textContent=x;dd.appendChild(d)});dt.textContent=t==null?'':L.total+': '+t}
function blank(){var a=[];for(var i=0;i<+dn.value;i++)a.push('?');draw(a,null)}
function roll(){if(busy)return;var n=+dn.value,s=+ds.value,v=[],t=0,i;for(i=0;i<n;i++){var x=rnd(s)+1;v.push(x);t+=x}
if(rm){draw(v,t);return}
busy=true;dd.classList.add('shake');var k=0,iv=setInterval(function(){var tmp=[],j;for(j=0;j<n;j++)tmp.push(rnd(s)+1);draw(tmp,null);if(++k>=9){clearInterval(iv);dd.classList.remove('shake');draw(v,t);busy=false}},70)}
dn.addEventListener('change',blank);btn.addEventListener('click',roll);blank();
"""

COIN_JS = """
var coin=document.getElementById('cn'),txt=document.getElementById('ctx'),tal=document.getElementById('ctl'),fb=document.getElementById('cf'),rb=document.getElementById('cr'),h=0,t=0,busy=false;
var rm=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
function upd(){tal.textContent=L.heads+': '+h+'  ·  '+L.tails+': '+t+'  ·  '+L.flips+': '+(h+t)}
function flip(){if(busy)return;busy=true;var r=rnd(2);coin.classList.remove('spin');void coin.offsetWidth;if(!rm){coin.classList.add('spin');coin.classList.add('hide')}
setTimeout(function(){txt.textContent=r?L.tails:L.heads;coin.classList.remove('hide');if(r)t++;else h++;upd();busy=false},rm?0:850)}
fb.addEventListener('click',flip);rb.addEventListener('click',function(){h=0;t=0;txt.textContent='?';upd()});upd();
"""


def body(slug, lang, home_href):
    """-> (h1, meta description, html for <main>) for a tool page.
    Same layout as the home page: hero -> result card (animated stage) -> settings card -> FAQ text."""
    i = LANGS.index(lang)
    e = lambda s: html.escape(s, quote=False)
    d = T[slug]
    lab = _labels(i)
    h1 = d["h1"][i]
    ui, code = TU.card_ui(slug, lab, h1)
    script = _js(i, TU.LIB + code)
    text = ('<!--BACK-->\n<section class="hero"><h1>%s</h1><p>%s</p></section>\n%s\n'
            '<article class="card doc"><div class="modal-body">\n<p>%s</p>\n<h3>%s</h3>\n<h4>%s</h4>\n<p>%s</p>\n<h4>%s</h4>\n<p>%s</p>\n'
            '<p><a href="%s">%s</a></p>\n</div></article>\n%s') % (
        e(h1), e(TU._first_sentence(d["intro"][i])), ui, e(d["intro"][i]), e(H_FAQ[i]),
        e(d["q1"][i]), e(d["a1"][i]), e(d["q2"][i]), e(d["a2"][i]), home_href, e(MORE_GEN[i]), script)
    return h1, d["desc"][i], TU.CSS + text


def merge_into_template(path):
    """Adds the HOME keys to the dictionary D inside template.html (safe to run again)."""
    src = open(path, encoding="utf-8").read()
    a = src.index("var D=") + len("var D=")
    b = src.index("},LS=[", a) + 1
    D = json.loads(src[a:b])
    D.update(HOME)
    open(path, "w", encoding="utf-8").write(src[:a] + json.dumps(D, ensure_ascii=False, separators=(",", ":")) + src[b:])
    print("merged %d keys into %s" % (len(HOME), path))


if __name__ == "__main__":
    import sys
    from pathlib import Path
    if "--merge" in sys.argv:
        merge_into_template(Path(__file__).resolve().parent / "template.html")
    else:
        print("python3 tools/tools_text.py --merge   (adds the home-page strings to template.html)")
