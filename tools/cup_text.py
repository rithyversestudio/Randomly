#!/usr/bin/env python3
"""Number Cup Shuffle - texts (11 languages), CSS, JS and UI markup. Imported by tools_text.py.
Order of every list:  en, fr, ru, ja, fil, hi, de, es, pt, id, ar"""
import html

SLUG = "cup-shuffle"

HOME = {
    "t_cup_n": ["Number Cup Shuffle", "Gobelets à nombres", "Числа под стаканами", "ナンバーカップ", "Number Cup Shuffle",
                "नंबर कप शफल", "Zahlen-Becherspiel", "Vasos con números", "Copos com números", "Gelas Angka", "أكواب الأرقام"],
    "t_cup_d": ["Hide numbers under 2 to 10 cups, shuffle them and pick one to reveal.",
                "Cachez des nombres sous 2 à 10 gobelets, mélangez et choisissez-en un.",
                "Спрячьте числа под 2–10 стаканами, перемешайте и выберите один.",
                "2〜10個のカップに数字を隠してシャッフル。1つ選んで数字を確認。",
                "Itago ang mga numero sa 2 hanggang 10 tasa, i-shuffle, at pumili ng isa.",
                "2 से 10 कपों के नीचे संख्याएं छिपाएं, मिलाएं और एक चुनें।",
                "Verstecke Zahlen unter 2 bis 10 Bechern, mische und wähle einen.",
                "Esconde números bajo 2 a 10 vasos, mézclalos y elige uno.",
                "Esconda números sob 2 a 10 copos, embaralhe e escolha um.",
                "Sembunyikan angka di bawah 2 hingga 10 gelas, acak, lalu pilih satu.",
                "أخفِ الأرقام تحت ما بين 2 و10 أكواب، واخلطها واختر كوبًا."],
}

L = {
    "cs_cups": ["Number of cups", "Nombre de gobelets", "Количество стаканов", "カップの数", "Bilang ng tasa", "कप की संख्या",
                "Anzahl der Becher", "Número de vasos", "Número de copos", "Jumlah gelas", "عدد الأكواب"],
    "cs_norep": ["No repeats", "Sans répétition", "Без повторов", "重複なし", "Walang ulit", "बिना दोहराव",
                 "Ohne Wiederholung", "Sin repetir", "Sem repetir", "Tanpa pengulangan", "بدون تكرار"],
    "cs_left": ["Cups left:", "Gobelets restants :", "Осталось стаканов:", "残りのカップ：", "Natitirang tasa:", "बचे हुए कप:",
                "Übrige Becher:", "Vasos restantes:", "Copos restantes:", "Gelas tersisa:", "الأكواب المتبقية:"],
    "cs_last": ["Last number drawn! Shuffle again to start over.", "Dernier nombre tiré ! Mélangez à nouveau pour recommencer.",
                "Последнее число! Перемешайте снова, чтобы начать заново.", "最後の数字です！もう一度シャッフルで最初から。",
                "Huling numero! I-shuffle ulit para magsimula muli.", "आखिरी संख्या! दोबारा शुरू करने के लिए फिर से मिलाएं।",
                "Letzte Zahl gezogen! Mische erneut, um von vorn zu beginnen.", "¡Último número! Mezcla de nuevo para empezar otra vez.",
                "Último número! Embaralhe de novo para recomeçar.", "Angka terakhir! Acak lagi untuk mulai dari awal.",
                "آخر رقم! اخلط مجددًا للبدء من جديد."],
    "cs_mode": ["Numbers", "Nombres", "Числа", "数字", "Mga numero", "संख्याएं", "Zahlen", "Números", "Números", "Angka", "الأرقام"],
    "cs_quick": ["Quick Pick", "Sélection rapide", "Быстрый выбор", "クイック設定", "Mabilis na pili", "क्विक पिक",
                 "Schnellauswahl", "Selección rápida", "Seleção rápida", "Pilih cepat", "اختيار سريع"],
    "cs_custom": ["Custom Numbers", "Nombres personnalisés", "Свои числа", "好きな数字", "Sariling mga numero", "अपनी संख्याएं",
                  "Eigene Zahlen", "Números personalizados", "Números personalizados", "Angka kustom", "أرقام مخصصة"],
    "cs_uses": ["Numbers under the cups:", "Nombres sous les gobelets :", "Числа под стаканами:", "カップの下の数字：",
                "Mga numero sa ilalim ng tasa:", "कपों के नीचे की संख्याएं:", "Zahlen unter den Bechern:",
                "Números bajo los vasos:", "Números sob os copos:", "Angka di bawah gelas:", "الأرقام تحت الأكواب:"],
    "cs_enter": ["Enter a number for each cup.", "Saisissez un nombre pour chaque gobelet.", "Введите число для каждого стакана.",
                 "各カップに入れる数字を入力してください。", "Maglagay ng numero para sa bawat tasa.", "हर कप के लिए एक संख्या दर्ज करें।",
                 "Gib für jeden Becher eine Zahl ein.", "Escribe un número para cada vaso.", "Digite um número para cada copo.",
                 "Masukkan satu angka untuk setiap gelas.", "أدخل رقمًا لكل كوب."],
    "cs_err": ["Please enter a whole number in every box.", "Saisissez un nombre entier dans chaque case.",
               "Введите целое число в каждое поле.", "すべての欄に整数を入力してください。",
               "Maglagay ng buong numero sa bawat kahon.", "हर बॉक्स में एक पूर्ण संख्या दर्ज करें।",
               "Bitte gib in jedes Feld eine ganze Zahl ein.", "Escribe un número entero en cada casilla.",
               "Digite um número inteiro em cada campo.", "Masukkan bilangan bulat di setiap kotak.",
               "يرجى إدخال عدد صحيح في كل خانة."],
    "cs_start": ["Hide numbers under cups", "Cacher les nombres sous les gobelets", "Спрятать числа под стаканы",
                 "数字をカップに隠す", "Itago ang mga numero sa ilalim ng tasa", "संख्याएं कपों के नीचे छिपाएं",
                 "Zahlen unter den Bechern verstecken", "Esconder los números bajo los vasos",
                 "Esconder os números sob os copos", "Sembunyikan angka di bawah gelas", "أخفِ الأرقام تحت الأكواب"],
    "cs_shuffle": ["Shuffle", "Mélanger", "Перемешать", "シャッフル", "I-shuffle", "मिलाएं", "Mischen", "Mezclar", "Embaralhar", "Acak", "اخلط"],
    "cs_shuffling": ["Shuffling…", "Mélange en cours…", "Перемешиваем…", "シャッフル中…", "Nagsi-shuffle…", "मिला रहे हैं…",
                     "Wird gemischt…", "Mezclando…", "Embaralhando…", "Mengacak…", "جارٍ الخلط…"],
    "cs_pick": ["Pick a cup", "Choisissez un gobelet", "Выберите стакан", "カップを選んでください", "Pumili ng tasa", "एक कप चुनें",
                "Wähle einen Becher", "Elige un vaso", "Escolha um copo", "Pilih satu gelas", "اختر كوبًا"],
    "cs_ready": ["These are the numbers in play. Press Shuffle to cover and mix the cups.",
                 "Voici les nombres en jeu. Appuyez sur Mélanger pour couvrir et mélanger les gobelets.",
                 "Вот числа в игре. Нажмите «Перемешать», чтобы накрыть и перемешать стаканы.",
                 "これが使われる数字です。「シャッフル」を押して、カップを伏せて混ぜましょう。",
                 "Ito ang mga numerong kasali. Pindutin ang I-shuffle para takpan at paghaluin ang mga tasa.",
                 "ये खेल की संख्याएं हैं। कप ढकने और मिलाने के लिए मिलाएं दबाएं।",
                 "Das sind die Zahlen im Spiel. Drücke Mischen, um die Becher zu verdecken und zu mischen.",
                 "Estos son los números en juego. Pulsa Mezclar para tapar y mezclar los vasos.",
                 "Estes são os números em jogo. Toque em Embaralhar para cobrir e misturar os copos.",
                 "Ini angka-angka yang dimainkan. Tekan Acak untuk menutup dan mengacak gelas.",
                 "هذه هي الأرقام المشاركة. اضغط «اخلط» لتغطية الأكواب وخلطها."],
    "cs_result": ["Your Number", "Votre nombre", "Ваше число", "あなたの数字", "Ang iyong numero", "आपकी संख्या",
                  "Deine Zahl", "Tu número", "Seu número", "Angka Anda", "رقمك"],
    "cs_again": ["Shuffle Again", "Mélanger à nouveau", "Перемешать снова", "もう一度シャッフル", "I-shuffle muli", "फिर से मिलाएं",
                 "Nochmal mischen", "Mezclar otra vez", "Embaralhar de novo", "Acak lagi", "اخلط مجددًا"],
    "cs_play": ["Play Again", "Rejouer", "Играть снова", "もう一度遊ぶ", "Maglaro muli", "फिर खेलें",
                "Nochmal spielen", "Jugar de nuevo", "Jogar de novo", "Main lagi", "العب مجددًا"],
    "cs_back": ["Change setup", "Modifier la configuration", "Изменить настройки", "設定を変更", "Baguhin ang setup", "सेटअप बदलें",
                "Einstellungen ändern", "Cambiar configuración", "Alterar configuração", "Ubah pengaturan", "تغيير الإعدادات"],
    "cs_cup": ["Cup", "Gobelet", "Стакан", "カップ", "Tasa", "कप", "Becher", "Vaso", "Copo", "Gelas", "كوب"],
}

T = {
    "h1": ["Number Cup Shuffle", "Jeu des gobelets avec nombres", "Числа под стаканами", "ナンバーカップシャッフル",
           "Number Cup Shuffle", "नंबर कप शफल", "Zahlen-Becherspiel", "Juego de vasos con números",
           "Jogo dos copos com números", "Tebak Angka Gelas", "لعبة الأكواب والأرقام"],
    "desc": ["Free number cup shuffle game. Hide numbers under 2 to 10 cups, shuffle them like a shell game, then pick a cup to reveal your number.",
             "Jeu de gobelets gratuit avec nombres. Cachez des nombres sous 2 à 10 gobelets, mélangez-les comme au bonneteau, puis choisissez un gobelet pour révéler votre nombre.",
             "Бесплатная игра «числа под стаканами». Спрячьте числа под 2–10 стаканами, перемешайте их, как в игре в напёрстки, и выберите стакан, чтобы узнать число.",
             "無料のナンバーカップシャッフル。2〜10個のカップに数字を隠し、シェルゲームのようにシャッフルして、カップを選ぶと数字が現れます。",
             "Libreng number cup shuffle game. Itago ang mga numero sa 2 hanggang 10 tasa, i-shuffle na parang shell game, at pumili ng tasa para makita ang iyong numero.",
             "मुफ़्त नंबर कप शफल गेम। 2 से 10 कपों के नीचे संख्याएं छिपाएं, शेल गेम की तरह उन्हें मिलाएं और एक कप चुनकर अपनी संख्या देखें।",
             "Kostenloses Zahlen-Becherspiel. Verstecke Zahlen unter 2 bis 10 Bechern, mische sie wie beim Hütchenspiel und wähle einen Becher, um deine Zahl zu enthüllen.",
             "Juego de vasos con números gratis. Esconde números bajo 2 a 10 vasos, mézclalos como en el juego del trile y elige un vaso para revelar tu número.",
             "Jogo dos copos com números grátis. Esconda números sob 2 a 10 copos, embaralhe como no jogo da bolinha e escolha um copo para revelar seu número.",
             "Game gelas angka gratis. Sembunyikan angka di bawah 2 hingga 10 gelas, acak seperti permainan tebak gelas, lalu pilih satu gelas untuk melihat angkanya.",
             "لعبة أكواب الأرقام المجانية. أخفِ الأرقام تحت ما بين 2 و10 أكواب، واخلطها كما في لعبة الأكواب، ثم اختر كوبًا لتكشف رقمك."],
    "intro": ["Pick 2 to 10 cups, then use Quick Pick (1, 2, 3…) or type your own numbers. The numbers are shown under the cups first and get covered when you shuffle. Press Shuffle and the cups swap places; when they stop, the numbers are secretly re-dealt under them at random, so following a cup can't help you find a number. Then pick one cup to lift it and reveal your number. Turn on No repeats to take each picked cup off the table: the remaining cups are shuffled again, so every number comes up only once. Everything is chosen with your browser's cryptographic random source, and nothing is sent to a server.",
              "Choisissez 2 à 10 gobelets, puis utilisez la sélection rapide (1, 2, 3…) ou saisissez vos propres nombres. Les nombres sont d'abord visibles sous les gobelets, puis recouverts au mélange. Appuyez sur Mélanger : les gobelets échangent leurs places et, à l'arrêt, les nombres sont redistribués secrètement au hasard sous les gobelets, donc suivre un gobelet ne sert à rien. Choisissez ensuite un gobelet pour le soulever et révéler votre nombre. Activez Sans répétition pour retirer chaque gobelet choisi de la table : les gobelets restants sont mélangés à nouveau, et chaque nombre ne sort qu'une fois. Tout est tiré avec la source aléatoire cryptographique de votre navigateur et rien n'est envoyé à un serveur.",
              "Выберите от 2 до 10 стаканов и используйте быстрый выбор (1, 2, 3…) или введите свои числа. Сначала числа видны под стаканами, а при перемешивании их закрывают. Нажмите «Перемешать»: стаканы меняются местами, а когда они останавливаются, числа тайно раздаются под ними заново случайным образом, поэтому следить за стаканом бесполезно. Затем выберите один стакан, чтобы поднять его и увидеть число. Включите «Без повторов», чтобы выбранный стакан убирался со стола: оставшиеся стаканы перемешиваются снова, и каждое число выпадает только один раз. Всё выбирается криптографическим источником случайности браузера, и ничего не отправляется на сервер.",
              "カップの数を2〜10個から選び、クイック設定（1、2、3…）か好きな数字を入力します。最初は数字がカップの下に見えていて、シャッフルすると隠れます。「シャッフル」を押すとカップが入れ替わり、止まると同時に数字がカップの下でひそかにランダムに配り直されるため、カップを目で追っても当てられません。カップを1つ選ぶと持ち上がり、数字が現れます。「重複なし」をオンにすると、選んだカップがテーブルから外れ、残りのカップをもう一度シャッフルするので、同じ数字は1度しか出ません。すべてブラウザの暗号論的乱数源で決まり、サーバーには何も送信されません。",
              "Pumili ng 2 hanggang 10 tasa, saka gamitin ang Mabilis na pili (1, 2, 3…) o i-type ang sarili mong mga numero. Una mong makikita ang mga numero sa ilalim ng mga tasa, at tatakpan ang mga ito kapag nag-shuffle. Pindutin ang I-shuffle: nagpapalitan ng puwesto ang mga tasa, at pagtigil nila, palihim na random na ipinapamahagi muli ang mga numero sa ilalim nila, kaya walang silbi ang pagsunod sa isang tasa. Pumili ng isang tasa para iangat ito at makita ang numero. I-on ang Walang ulit para maalis sa mesa ang bawat napiling tasa: muling ish-shuffle ang natitirang mga tasa, kaya isang beses lang lalabas ang bawat numero. Lahat ay pinipili gamit ang cryptographic random source ng browser mo, at walang ipinapadala sa server.",
              "2 से 10 कप चुनें, फिर क्विक पिक (1, 2, 3…) इस्तेमाल करें या अपनी संख्याएं लिखें। पहले संख्याएं कपों के नीचे दिखती हैं, और मिलाते ही ढक जाती हैं। मिलाएं दबाते ही कप जगह बदलते हैं, और रुकने पर संख्याएं चुपचाप कपों के नीचे दोबारा बेतरतीब बाँटी जाती हैं, इसलिए किसी कप का पीछा करने से कोई फ़ायदा नहीं। फिर एक कप चुनें, वह ऊपर उठेगा और आपकी संख्या दिखेगी। बिना दोहराव चालू करने पर चुना गया हर कप मेज़ से हट जाता है और बाकी कप फिर से मिलाए जाते हैं, इसलिए हर संख्या सिर्फ़ एक बार आती है। सब कुछ आपके ब्राउज़र के क्रिप्टोग्राफ़िक रैंडम स्रोत से तय होता है और कुछ भी सर्वर को नहीं भेजा जाता।",
              "Wähle 2 bis 10 Becher und nutze die Schnellauswahl (1, 2, 3…) oder gib eigene Zahlen ein. Die Zahlen sind zuerst unter den Bechern zu sehen und werden beim Mischen verdeckt. Drücke Mischen: Die Becher tauschen ihre Plätze, und wenn sie stehen, werden die Zahlen heimlich zufällig neu unter ihnen verteilt – einem Becher zu folgen hilft dir also nicht. Wähle dann einen Becher, er hebt sich und zeigt deine Zahl. Mit „Ohne Wiederholung“ verschwindet jeder gewählte Becher vom Tisch und die übrigen Becher werden erneut gemischt, sodass jede Zahl nur einmal vorkommt. Alles wird mit der kryptografischen Zufallsquelle deines Browsers bestimmt, und nichts wird an einen Server gesendet.",
              "Elige 2 a 10 vasos y usa la selección rápida (1, 2, 3…) o escribe tus propios números. Los números se ven primero bajo los vasos y se tapan al mezclar. Pulsa Mezclar: los vasos intercambian sus lugares y, cuando se detienen, los números se reparten de nuevo en secreto y al azar bajo ellos, así que seguir un vaso no sirve de nada. Después elige un vaso para levantarlo y revelar tu número. Activa Sin repetir para quitar de la mesa cada vaso elegido: los vasos restantes se mezclan de nuevo, así que cada número sale una sola vez. Todo se elige con la fuente aleatoria criptográfica de tu navegador y nada se envía a un servidor.",
              "Escolha 2 a 10 copos e use a seleção rápida (1, 2, 3…) ou digite seus próprios números. Os números aparecem primeiro sob os copos e são cobertos ao embaralhar. Toque em Embaralhar: os copos trocam de lugar e, quando param, os números são redistribuídos em segredo e ao acaso sob eles, então seguir um copo não adianta. Depois escolha um copo para levantá-lo e revelar seu número. Ative Sem repetir para tirar da mesa cada copo escolhido: os copos restantes são embaralhados de novo, então cada número sai só uma vez. Tudo é sorteado com a fonte aleatória criptográfica do navegador e nada é enviado a um servidor.",
              "Pilih 2 hingga 10 gelas, lalu gunakan Pilih cepat (1, 2, 3…) atau ketik angka Anda sendiri. Angka terlihat dulu di bawah gelas, lalu ditutup saat diacak. Tekan Acak: gelas bertukar tempat, dan setelah berhenti, angka dibagikan ulang secara diam-diam dan acak di bawahnya, jadi mengikuti satu gelas tidak ada gunanya. Lalu pilih satu gelas untuk mengangkatnya dan melihat angkanya. Aktifkan Tanpa pengulangan agar setiap gelas yang dipilih disingkirkan dari meja: gelas yang tersisa diacak lagi, sehingga setiap angka hanya keluar sekali. Semuanya ditentukan oleh sumber acak kriptografi di browser Anda, dan tidak ada yang dikirim ke server.",
              "اختر من 2 إلى 10 أكواب، ثم استخدم الاختيار السريع (1، 2، 3…) أو اكتب أرقامك بنفسك. تظهر الأرقام أولًا تحت الأكواب ثم تُغطّى عند الخلط. اضغط «اخلط» فتتبادل الأكواب أماكنها، وعندما تتوقف تُعاد الأرقام سرًّا وعشوائيًا تحتها، فلا فائدة من تتبّع كوب بعينه. ثم اختر كوبًا ليرتفع ويكشف رقمك. فعّل «بدون تكرار» لإزالة كل كوب مختار من الطاولة؛ تُخلط الأكواب المتبقية مجددًا، فيظهر كل رقم مرة واحدة فقط. يُحدَّد كل شيء بمصدر العشوائية التشفيري في متصفحك، ولا يُرسل أي شيء إلى خادم."],
    "q1": ["Are the numbers really shuffled?", "Les nombres sont-ils vraiment mélangés ?", "Числа действительно перемешиваются?",
           "数字は本当にシャッフルされますか？", "Talaga bang nasi-shuffle ang mga numero?", "क्या संख्याएं सचमुच मिलाई जाती हैं?",
           "Werden die Zahlen wirklich gemischt?", "¿Los números se mezclan de verdad?", "Os números são embaralhados de verdade?",
           "Apakah angkanya benar-benar diacak?", "هل تُخلط الأرقام فعلًا؟"],
    "a1": ["Yes. The cups really swap places, and when they stop your browser's cryptographic random source re-deals the numbers under them at random. Because of that, no cup can be tracked, and every cup is equally likely to hide every number.",
           "Oui. Les gobelets échangent réellement leurs places, puis, à l'arrêt, la source aléatoire cryptographique de votre navigateur redistribue les nombres au hasard dessous. Aucun gobelet ne peut donc être suivi : chaque gobelet a la même probabilité de cacher chaque nombre.",
           "Да. Стаканы действительно меняются местами, а когда они останавливаются, криптографический источник случайности браузера заново случайно раздаёт числа под ними. Поэтому проследить за стаканом нельзя: любое число с равной вероятностью окажется под любым стаканом.",
           "はい。カップは実際に入れ替わり、止まるとブラウザの暗号論的乱数源が数字をカップの下にランダムに配り直します。そのためカップを追跡しても意味がなく、どのカップにもどの数字が同じ確率で入ります。",
           "Oo. Talagang nagpapalitan ng puwesto ang mga tasa, at pagtigil nila, ang cryptographic random source ng browser mo ang random na namamahagi muli ng mga numero sa ilalim. Kaya hindi masusundan ang anumang tasa, at pantay ang tsansa ng bawat tasa na maglaman ng bawat numero.",
           "हाँ। कप सचमुच जगह बदलते हैं, और रुकने पर आपके ब्राउज़र का क्रिप्टोग्राफ़िक रैंडम स्रोत संख्याओं को उनके नीचे बेतरतीब ढंग से दोबारा बाँटता है। इसलिए किसी कप का पीछा नहीं किया जा सकता, और हर कप के नीचे हर संख्या होने की संभावना बराबर है।",
           "Ja. Die Becher tauschen wirklich ihre Plätze, und sobald sie stehen, verteilt die kryptografische Zufallsquelle deines Browsers die Zahlen zufällig neu darunter. Deshalb lässt sich kein Becher verfolgen, und unter jedem Becher ist jede Zahl gleich wahrscheinlich.",
           "Sí. Los vasos intercambian sus lugares de verdad y, al detenerse, la fuente aleatoria criptográfica de tu navegador reparte los números al azar debajo. Por eso no se puede seguir ningún vaso, y cada vaso tiene la misma probabilidad de ocultar cada número.",
           "Sim. Os copos trocam de lugar de verdade e, quando param, a fonte aleatória criptográfica do navegador redistribui os números ao acaso embaixo deles. Por isso nenhum copo pode ser rastreado, e cada copo tem a mesma chance de esconder cada número.",
           "Ya. Gelas benar-benar bertukar tempat, dan setelah berhenti, sumber acak kriptografi di browser Anda membagikan ulang angka secara acak di bawahnya. Karena itu tidak ada gelas yang bisa dilacak, dan setiap gelas berpeluang sama menyembunyikan angka mana pun.",
           "نعم. تتبادل الأكواب أماكنها فعلًا، وعند توقفها يعيد مصدر العشوائية التشفيري في متصفحك توزيع الأرقام تحتها عشوائيًا. لذلك لا يمكن تتبّع أي كوب، ولكل كوب الاحتمال نفسه لإخفاء أي رقم."],
    "q2": ["Can I use my own numbers?", "Puis-je utiliser mes propres nombres ?", "Можно ли использовать свои числа?",
           "好きな数字を使えますか？", "Puwede ba akong gumamit ng sarili kong mga numero?", "क्या मैं अपनी संख्याएं इस्तेमाल कर सकता/सकती हूँ?",
           "Kann ich eigene Zahlen verwenden?", "¿Puedo usar mis propios números?", "Posso usar meus próprios números?",
           "Bisakah saya memakai angka sendiri?", "هل يمكنني استخدام أرقامي الخاصة؟"],
    "a2": ["Yes. Choose Custom Numbers and a box appears for each cup. Enter whole numbers of up to 6 digits (negatives are fine), then press Shuffle.",
           "Oui. Choisissez Nombres personnalisés : une case apparaît pour chaque gobelet. Saisissez des nombres entiers de 6 chiffres maximum (les négatifs sont acceptés), puis appuyez sur Mélanger.",
           "Да. Выберите «Свои числа», и для каждого стакана появится поле. Введите целые числа до 6 цифр (отрицательные тоже подойдут) и нажмите «Перемешать».",
           "はい。「好きな数字」を選ぶと、カップごとに入力欄が表示されます。6桁までの整数（負の数も可）を入力して「シャッフル」を押してください。",
           "Oo. Piliin ang Sariling mga numero at lalabas ang kahon para sa bawat tasa. Maglagay ng buong numero na hanggang 6 na digit (puwede ang negatibo), saka pindutin ang I-shuffle.",
           "हाँ। अपनी संख्याएं चुनें, तो हर कप के लिए एक बॉक्स दिखेगा। 6 अंकों तक की पूर्ण संख्याएं दर्ज करें (ऋणात्मक भी चलेंगी), फिर मिलाएं दबाएं।",
           "Ja. Wähle Eigene Zahlen, dann erscheint für jeden Becher ein Feld. Gib ganze Zahlen mit bis zu 6 Ziffern ein (negative sind erlaubt) und drücke Mischen.",
           "Sí. Elige Números personalizados y aparecerá una casilla por cada vaso. Escribe números enteros de hasta 6 cifras (los negativos valen) y pulsa Mezclar.",
           "Sim. Escolha Números personalizados e aparecerá um campo para cada copo. Digite números inteiros de até 6 dígitos (negativos valem) e toque em Embaralhar.",
           "Bisa. Pilih Angka kustom dan sebuah kotak muncul untuk setiap gelas. Masukkan bilangan bulat hingga 6 digit (negatif boleh), lalu tekan Acak.",
           "نعم. اختر «أرقام مخصصة» فتظهر خانة لكل كوب. أدخل أعدادًا صحيحة حتى 6 أرقام (والسالبة مقبولة) ثم اضغط «اخلط»."],
}

CSS = """
<style>
.cs{width:100%}
.cs [hidden]{display:none!important}
.cs-setup,.cs-play{width:100%;display:flex;flex-direction:column;align-items:center;gap:18px}
.cs-grp{display:flex;flex-direction:column;align-items:center;gap:8px;width:100%}
.cs-lbl{font-size:.8rem;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--mute);text-align:center}
.cs-chips{display:flex;gap:10px;flex-wrap:wrap;justify-content:center}
.cs-chip{position:relative;cursor:pointer}
.cs-chip input{position:absolute;opacity:0;width:100%;height:100%;margin:0;cursor:pointer}
.cs-chip span{display:flex;align-items:center;justify-content:center;min-width:56px;min-height:44px;padding:0 18px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--ink);font-weight:700;font-size:.95rem;transition:background .15s,border-color .15s,color .15s}
.cs-chip:hover span{border-color:var(--brand)}
.cs-chip input:checked+span{background:linear-gradient(135deg,var(--brand),var(--brand2));border-color:transparent;color:#fff;box-shadow:0 4px 14px var(--glow)}
.cs-chip input:focus-visible+span{outline:3px solid var(--brand);outline-offset:2px}
.cs-hint{margin:0;color:var(--mute);font-size:.92rem;text-align:center}
.cs-inputs{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;direction:ltr}
.cs-in{width:68px;height:48px;padding:0 6px;text-align:center;border-radius:12px;border:1px solid var(--line);background:var(--card);color:var(--ink);font:inherit;font-size:1.05rem;font-weight:800}
.cs-in:focus-visible{outline:3px solid var(--brand);outline-offset:1px}
.cs-in.bad{border-color:#e5484d}
.cs-err{margin:0;min-height:1.3em;color:#e5484d;font-size:.9rem;font-weight:700;text-align:center}
.cs-stage{position:relative;width:100%;max-width:640px;--cw:90px;--ch:99px;--lift:70px;--mv:300ms}
.cs-cup{position:absolute;left:0;top:var(--lift);width:var(--cw);height:var(--ch);padding:0;margin:0;border:0;background:none;color:inherit;font:inherit;cursor:default;-webkit-tap-highlight-color:transparent;transition:transform var(--mv) cubic-bezier(.45,.05,.3,1)}
.cs-cup:disabled{opacity:1;color:inherit}
.cs-stage.nt .cs-cup{transition:none}
.cs-cup:focus-visible{outline:3px solid var(--brand);outline-offset:4px;border-radius:14px}
.cs-hop{position:absolute;inset:0;display:block;transition:transform .18s}
.cs-stage.pick .cs-cup:not(:disabled){cursor:pointer}
.cs-stage.pick .cs-cup:not(:disabled):hover .cs-hop,.cs-stage.pick .cs-cup:focus-visible .cs-hop{transform:translateY(-8px)}
.cs-shadow{position:absolute;left:6%;right:6%;bottom:-7px;height:12px;border-radius:50%;background:rgba(0,0,0,.3);filter:blur(4px)}
.cs-body{position:absolute;left:0;top:0;width:100%;height:100%;z-index:2;transform-origin:50% 100%;transition:transform .55s cubic-bezier(.2,1.25,.4,1);filter:drop-shadow(0 6px 8px rgba(0,0,0,.25))}
.cs-cup.open{z-index:5}
.cs-cup.open .cs-body{transform:translateY(calc(var(--lift)*-1)) rotate(-12deg)}
.cs-num{position:absolute;left:-12%;right:-12%;bottom:10%;z-index:1;text-align:center;font-weight:800;line-height:1;color:var(--ink);white-space:nowrap;font-variant-numeric:tabular-nums;opacity:0;transform:scale(.4);transition:opacity .25s .18s,transform .45s .18s cubic-bezier(.2,1.5,.4,1)}
.cs-cup.open .cs-num{opacity:1;transform:scale(1)}
.cs-prompt{margin:0;min-height:1.6em;font-size:1rem;font-weight:700;color:var(--mute);text-align:center}
.cs-prompt.big{font-size:1.35rem;color:var(--brand)}
.cs-res{margin:0;min-height:1.7em;font-size:1.4rem;font-weight:800;text-align:center}
.cs-res strong{color:var(--brand);font-size:1.2em;font-variant-numeric:tabular-nums}
@media(prefers-reduced-motion:reduce){.cs-cup,.cs-hop,.cs-body,.cs-num{transition:none}}
</style>
"""

JS = r"""
var $=function(i){return document.getElementById(i)};
var setup=$('cssetup'),play=$('csplay'),stage=$('csstage'),inBox=$('csinputs'),hint=$('cshint'),err=$('cserr'),prompt=$('csprompt'),res=$('csres'),bShuf=$('csshuf'),bBack=$('csback'),bStart=$('csstart');
var rm=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
var CUP='<svg class="cs-body" viewBox="0 0 100 110" preserveAspectRatio="none" aria-hidden="true" focusable="false"><path d="M20 4h60l14 98H6z" fill="url(#csg)"/><path d="M31 14l-9 74" stroke="rgba(255,255,255,.4)" stroke-width="7" stroke-linecap="round" fill="none"/><ellipse cx="50" cy="5" rx="30" ry="4" fill="rgba(255,255,255,.35)"/><rect x="2" y="93" width="96" height="15" rx="7.5" fill="rgba(255,255,255,.28)"/></svg>';
var n=3,mode='quick',vals=['','','','','','',''],cups=[],slotCup=[],phase='setup',timers=[],cw=90,ch=99,lift=70,sw=100,cols=3,rows=1,pitch=0,opened=false;
function later(f,ms){var t=setTimeout(f,ms);timers.push(t)}
function clearTimers(){timers.forEach(clearTimeout);timers=[]}
function radio(nm){var r=document.querySelector('input[name='+nm+']:checked');return r?r.value:null}
function quickNums(){var a=[],i;for(i=1;i<=n;i++)a.push(i);return a}
function buildInputs(){inBox.innerHTML='';for(var i=0;i<n;i++){(function(i){var inp=document.createElement('input');inp.type='text';inp.setAttribute('inputmode','numeric');inp.maxLength=7;inp.autocomplete='off';inp.className='cs-in';inp.dir='ltr';inp.placeholder='#';inp.value=vals[i];inp.setAttribute('aria-label',L.cs_cup+' '+(i+1));
inp.addEventListener('input',function(){var v=inp.value.replace(/[^0-9\-]/g,'');if(v!==inp.value)inp.value=v;vals[i]=v;inp.classList.remove('bad');err.textContent=''});
inp.addEventListener('keydown',function(e){if(e.key==='Enter'){e.preventDefault();start()}});inBox.appendChild(inp)})(i)}}
function renderSetup(){n=+radio('cscount');mode=radio('csmode');err.textContent='';
if(mode==='quick'){inBox.hidden=true;inBox.innerHTML='';hint.textContent=L.cs_uses+' '+quickNums().join(', ')}
else{hint.textContent=L.cs_enter;inBox.hidden=false;buildInputs()}}
function getNumbers(){if(mode==='quick')return quickNums();var out=[],bad=-1,i,ins=inBox.querySelectorAll('.cs-in');
for(i=0;i<n;i++){var v=(vals[i]||'').trim();ins[i].classList.remove('bad');if(/^-?\d{1,6}$/.test(v))out.push(parseInt(v,10));else{ins[i].classList.add('bad');if(bad<0)bad=i}}
if(bad>=0){ins[bad].focus();return null}return out}
function place(){for(var s=0;s<n;s++){var col=s%cols,row=Math.floor(s/cols),inRow=Math.min(cols,n-row*cols),off=(cols-inRow)*sw/2;
cups[slotCup[s]].el.style.transform='translate('+Math.round(col*sw+off+(sw-cw)/2)+'px,'+(row*pitch)+'px)'}}
function fit(c){var len=String(c.num).length;c.numEl.style.fontSize=Math.max(11,Math.min(cw*.55,cw*1.0/(len*.62)))+'px'}
function layout(instant){var W=stage.clientWidth||300;rows=(n>3&&W/n<62)?2:1;cols=Math.ceil(n/rows);sw=W/cols;cw=Math.max(34,Math.min(104,sw*.84));ch=Math.round(cw*1.1);lift=Math.round(ch*(rows>1?.6:.72));pitch=rows>1?Math.round(ch*1.42):0;
stage.style.setProperty('--cw',cw+'px');stage.style.setProperty('--ch',ch+'px');stage.style.setProperty('--lift',lift+'px');stage.style.height=(lift+pitch*(rows-1)+ch+18)+'px';
if(instant)stage.classList.add('nt');place();if(instant){void stage.offsetWidth;stage.classList.remove('nt')}
cups.forEach(function(c){if(c.el.classList.contains('open'))fit(c)})}
function ui(){var ph=phase;bShuf.hidden=!(ph==='ready'||ph==='done');bBack.hidden=(ph==='shuffling');
bShuf.textContent=ph==='done'?L.cs_again:L.cs_shuffle;bBack.textContent=ph==='done'?L.cs_play:L.cs_back;
prompt.classList.toggle('big',ph==='pick');
if(ph==='ready')prompt.textContent=L.cs_ready;else if(ph==='shuffling')prompt.textContent=L.cs_shuffling;else if(ph==='pick')prompt.textContent=L.cs_pick;else if(ph==='done')prompt.textContent='';
stage.classList.toggle('pick',ph==='pick')}
function build(nums){stage.querySelectorAll('.cs-cup').forEach(function(e){e.remove()});cups=[];slotCup=[];
nums.forEach(function(v,i){var b=document.createElement('button');b.type='button';b.className='cs-cup';b.disabled=true;b.dataset.i=i;b.setAttribute('aria-label',L.cs_cup+' '+(i+1));
b.innerHTML='<span class="cs-hop"><span class="cs-shadow"></span><span class="cs-num"></span>'+CUP+'</span>';
b.addEventListener('click',function(){pickCup(+b.dataset.i)});stage.appendChild(b);
cups.push({el:b,hop:b.firstChild,numEl:b.querySelector('.cs-num'),num:v});slotCup.push(i)})}
function start(){var nums=getNumbers();if(!nums){err.textContent=L.cs_err;return}
clearTimers();build(nums);phase='ready';opened=false;res.textContent='';setup.hidden=true;play.hidden=false;layout(true);ui();bShuf.focus()}
function backToSetup(){clearTimers();phase='setup';play.hidden=true;setup.hidden=false;res.textContent='';stage.querySelectorAll('.cs-cup').forEach(function(e){e.remove()});cups=[];slotCup=[];renderSetup()}
function hop(c,dy,dur){if(c.hop.animate)c.hop.animate([{transform:'translateY(0)'},{transform:'translateY('+dy+'px)',offset:.5},{transform:'translateY(0)'}],{duration:dur,easing:'ease-in-out'})}
function swapSlots(a,b,dur){var ca=cups[slotCup[a]],cb=cups[slotCup[b]],t=slotCup[a];slotCup[a]=slotCup[b];slotCup[b]=t;
stage.style.setProperty('--mv',dur+'ms');ca.el.style.zIndex=3;cb.el.style.zIndex=2;place();
if(!rm&&dur>0){hop(ca,-Math.round(ch*.3),dur);hop(cb,Math.round(ch*.14),dur)}
later(function(){ca.el.style.zIndex='';cb.el.style.zIndex=''},dur+20)}
function closeAll(){cups.forEach(function(c){c.el.classList.remove('open')});if(opened){later(function(){cups.forEach(function(c){c.numEl.textContent=''})},560)}}
function shuffle(){if(phase!=='ready'&&phase!=='done')return;var wasOpen=opened;closeAll();opened=false;phase='shuffling';res.textContent='';
cups.forEach(function(c){c.el.disabled=true});ui();
var total=n===3?9:n===5?13:17,k=0,la=-1,lb=-1;
function step(){if(k>=total){finish();return}
var a,b;do{a=rnd(n);b=rnd(n-1);if(b>=a)b++}while((a===la&&b===lb)||(a===lb&&b===la));la=a;lb=b;
var dur=rm?0:Math.round(400-(k/total)*150);swapSlots(a,b,dur);k++;later(step,rm?40:dur+50)}
later(step,wasOpen&&!rm?640:(rm?20:250))}
function finish(){phase='pick';
for(var s=0;s<n;s++){var c=cups[slotCup[s]];stage.appendChild(c.el);c.el.setAttribute('aria-label',L.cs_cup+' '+(s+1));c.el.disabled=false}
ui();var f=cups[slotCup[0]];if(f)f.el.focus({preventScroll:true})}
function pickCup(i){if(phase!=='pick')return;phase='done';var c=cups[i];c.numEl.textContent=String(c.num);fit(c);c.el.classList.add('open');opened=true;
cups.forEach(function(x){x.el.disabled=true});ui();
later(function(){res.innerHTML='';var s=document.createElement('span');s.textContent=L.cs_result+': ';var st=document.createElement('strong');st.textContent=String(c.num);res.appendChild(s);res.appendChild(st);bShuf.focus({preventScroll:true})},rm?0:520)}
document.querySelectorAll('input[name=cscount],input[name=csmode]').forEach(function(r){r.addEventListener('change',renderSetup)});
bStart.addEventListener('click',start);bShuf.addEventListener('click',shuffle);bBack.addEventListener('click',backToSetup);
window.addEventListener('resize',function(){if(!play.hidden)layout(true)});
renderSetup();
"""


def ui(lab):
    e = lambda s: html.escape(s, quote=False)
    chips = lambda name, items, checked: "".join(
        '<label class="cs-chip"><input type="radio" name="%s" value="%s"%s><span>%s</span></label>'
        % (name, v, " checked" if v == checked else "", t) for v, t in items)
    return (
        '<div class="tl cs" id="cs">'
        '<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>'
        '<linearGradient id="csg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" style="stop-color:var(--brand)"/>'
        '<stop offset="1" style="stop-color:var(--brand2)"/></linearGradient></defs></svg>'
        '<div class="cs-setup" id="cssetup">'
        '<div class="cs-grp"><div class="cs-lbl" id="cs-l1">%s</div>'
        '<div class="cs-chips" role="radiogroup" aria-labelledby="cs-l1">%s</div></div>'
        '<div class="cs-grp"><div class="cs-lbl" id="cs-l2">%s</div>'
        '<div class="cs-chips" role="radiogroup" aria-labelledby="cs-l2">%s</div>'
        '<p class="cs-hint" id="cshint"></p><div class="cs-inputs" id="csinputs" hidden></div>'
        '<p class="cs-err" id="cserr" role="alert"></p></div>'
        '<button class="tl-btn" id="csstart" type="button">%s</button></div>'
        '<div class="cs-play" id="csplay" hidden>'
        '<div class="cs-stage" id="csstage"></div>'
        '<p class="cs-prompt" id="csprompt" aria-live="polite"></p>'
        '<p class="cs-res" id="csres" aria-live="polite"></p>'
        '<div class="tl-row"><button class="tl-btn" id="csshuf" type="button"></button>'
        '<button class="tl-btn ghost" id="csback" type="button"></button></div></div></div>'
    ) % (
        e(lab["cs_cups"]), chips("cscount", [("3", "3"), ("5", "5"), ("7", "7"), ("10", "10")], "3"),
        e(lab["cs_mode"]), chips("csmode", [("quick", e(lab["cs_quick"])), ("custom", e(lab["cs_custom"]))], "quick"),
        e(lab["cs_start"]))


for _k, _v in T.items():
    assert len(_v) == 11, _k
for _k, _v in list(L.items()) + list(HOME.items()):
    assert len(_v) == 11, _k
