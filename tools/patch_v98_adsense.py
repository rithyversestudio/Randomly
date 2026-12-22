#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
v98 - Google AdSense approval & site quality pass across all 101 pages (11 languages),
plus site/ads.txt and site/robots.txt.

Run after patch_v97.py (do NOT re-run build.py). Safe to run twice.
    python3 tools/patch_v98_adsense.py
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
PUB_ID = "ca-pub-2141350926310990"
ADSENSE_SCRIPT = (
    '<meta name="google-adsense-account" content="ca-pub-2141350926310990">\n'
    '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-2141350926310990" crossorigin="anonymous"></script>'
)

# v95 descriptions in LS order: ['en','fr','ru','ja','fil','hi','de','es','pt','id','ar']
V95_DESC = [
    "Free random number generator. Pick a range, then reveal a fair random number with a wheel, crate, card draw or cloud rain. No sign-up.",
    "Générateur de nombres aléatoires gratuit. Choisissez une plage, puis découvrez un nombre équitable avec une roue, une caisse, un tirage de carte ou la pluie. Sans inscription.",
    "Бесплатный генератор случайных чисел. Выберите диапазон и узнайте честное число с помощью колеса, ящика, карты или дождя. Без регистрации.",
    "無料のランダム数字ジェネレーター。範囲を選んで、ルーレット、クレート、カード、雨雲の演出で公平な乱数を発表。登録不要。",
    "Libreng random number generator. Pumili ng saklaw, saka ibunyag ang patas na numero gamit ang gulong, crate, card draw o ulan. Walang sign-up.",
    "मुफ़्त रैंडम नंबर जनरेटर। रेंज चुनें और व्हील, क्रेट, कार्ड ड्रा या क्लाउड रेन से एक निष्पक्ष संख्या जानें। साइन-अप की ज़रूरत नहीं।",
    "Kostenloser Zufallszahlengenerator. Wähle einen Bereich und enthülle eine faire Zufallszahl mit Rad, Kiste, Kartenzug oder Wolkenregen. Ohne Anmeldung.",
    "Generador de números aleatorios gratis. Elige un rango y descubre un número justo con ruleta, caja, carta o lluvia. Sin registro.",
    "Gerador de números aleatórios grátis. Escolha um intervalo e revele um número justo com roleta, caixa, carta ou chuva. Sem cadastro.",
    "Generator angka acak gratis. Pilih rentang, lalu ungkap angka yang adil dengan roda, peti, kartu, atau hujan awan. Tanpa daftar.",
    "مولد أرقام عشوائية مجاني. اختر نطاقًا ثم اكشف رقمًا عادلًا بعجلة أو صندوق أو سحب بطاقة أو مطر الغيوم. بدون تسجيل.",
]

# Top navigation & Cookie consent translations for all 11 languages
UI_I18N = {
    "en": {
        "nav_aria": "Main navigation",
        "home": "Number Generator",
        "dice": "Dice Roller",
        "coin": "Coin Flip",
        "cups": "Cup Shuffle",
        "guide": "Guide",
        "articles": "Articles",
        "about": "About",
        "contact": "Contact",
        "cookie_link": "Cookie settings",
        "ck_text": "We use local storage to remember your preferences (theme, language, sound) and cookies from Google AdSense to serve and measure ads. See our",
        "ck_priv": "Privacy Policy",
        "ck_accept": "Accept all",
        "ck_ess": "Essential only",
        "art_h": "Articles and guides",
        "art_p": "Learn how random numbers work, how to run a fair draw, and how to use chance in the classroom and in games.",
        "art_all": "See all articles →",
    },
    "fr": {
        "nav_aria": "Navigation principale",
        "home": "Générateur",
        "dice": "Lanceur de dés",
        "coin": "Pile ou face",
        "cups": "Gobelets",
        "guide": "Guide",
        "articles": "Articles",
        "about": "À propos",
        "contact": "Contact",
        "cookie_link": "Paramètres des cookies",
        "ck_text": "Nous utilisons le stockage local pour mémoriser vos préférences (thème, langue, son) et des cookies Google AdSense pour afficher et mesurer les annonces. Consultez notre",
        "ck_priv": "Politique de confidentialité",
        "ck_accept": "Tout accepter",
        "ck_ess": "Essentiels uniquement",
        "art_h": "Articles et guides",
        "art_p": "Découvrez comment fonctionnent les nombres aléatoires, comment organiser un tirage équitable et comment utiliser le hasard en classe et dans les jeux.",
        "art_all": "Voir tous les articles →",
    },
    "ru": {
        "nav_aria": "Основная навигация",
        "home": "Генератор чисел",
        "dice": "Бросок кубика",
        "coin": "Монетка",
        "cups": "Стаканчики",
        "guide": "Руководство",
        "articles": "Статьи",
        "about": "О сайте",
        "contact": "Контакты",
        "cookie_link": "Настройки cookie",
        "ck_text": "Мы используем локальное хранилище для сохранения ваших настроек (тема, язык, звук) и файлы cookie Google AdSense для показа и измерения рекламы. Подробнее в",
        "ck_priv": "Политике конфиденциальности",
        "ck_accept": "Принять все",
        "ck_ess": "Только необходимые",
        "art_h": "Статьи и руководства",
        "art_p": "Узнайте, как работают генераторы случайных чисел, как провести честный розыгрыш и как использовать случайность на уроках и в играх.",
        "art_all": "Все статьи →",
    },
    "ja": {
        "nav_aria": "メインナビゲーション",
        "home": "乱数ジェネレーター",
        "dice": "サイコロ",
        "coin": "コイントス",
        "cups": "カップシャッフル",
        "guide": "ガイド",
        "articles": "記事一覧",
        "about": "当サイトについて",
        "contact": "お問い合わせ",
        "cookie_link": "Cookie設定",
        "ck_text": "当サイトでは設定（テーマ・言語・音量）の保存にローカルストレージを使用し、広告配信と測定のためにGoogle AdSenseのCookieを使用します。詳細は",
        "ck_priv": "プライバシーポリシー",
        "ck_accept": "すべて同意する",
        "ck_ess": "必須のみ",
        "art_h": "記事とガイド",
        "art_p": "乱数の仕組みや公平な抽選の方法、授業やゲームでの活用アイデアをわかりやすく解説しています。",
        "art_all": "すべての記事を見る →",
    },
    "fil": {
        "nav_aria": "Pangunahing nabigasyon",
        "home": "Random Generator",
        "dice": "Dice Roller",
        "coin": "Coin Flip",
        "cups": "Cup Shuffle",
        "guide": "Gabay",
        "articles": "Mga Artikulo",
        "about": "Tungkol sa amin",
        "contact": "Makipag-ugnayan",
        "cookie_link": "Mga setting ng cookie",
        "ck_text": "Gumagamit kami ng local storage para tandaan ang iyong mga kagustuhan (tema, wika, tunog) at cookies mula sa Google AdSense para sa mga ad. Tingnan ang aming",
        "ck_priv": "Patakaran sa Privacy",
        "ck_accept": "Tanggapin lahat",
        "ck_ess": "Mahahalaga lang",
        "art_h": "Mga artikulo at gabay",
        "art_p": "Alamin kung paano gumagana ang mga random number, paano magsagawa ng patas na bunutan, at paano ito gamitin sa klase at laro.",
        "art_all": "Tingnan lahat ng artikulo →",
    },
    "hi": {
        "nav_aria": "मुख्य नेविगेशन",
        "home": "नंबर जनरेटर",
        "dice": "पासा रोलर",
        "coin": "सिक्का उछालें",
        "cups": "कप शफल",
        "guide": "गाइड",
        "articles": "लेख",
        "about": "हमारे बारे में",
        "contact": "संपर्क करें",
        "cookie_link": "कुकी सेटिंग्स",
        "ck_text": "हम आपकी पसंद (थीम, भाषा, ध्वनि) याद रखने के लिए लोकल स्टोरेज और विज्ञापन दिखाने व मापने के लिए Google AdSense कुकीज़ का उपयोग करते हैं। हमारी",
        "ck_priv": "गोपनीयता नीति देखें",
        "ck_accept": "सभी स्वीकार करें",
        "ck_ess": "केवल आवश्यक",
        "art_h": "लेख और मार्गदर्शिकाएँ",
        "art_p": "जानें कि रैंडम नंबर कैसे काम करते हैं, निष्पक्ष लकी ड्रा कैसे करें, और कक्षा व खेलों में इनका उपयोग कैसे करें।",
        "art_all": "सभी लेख देखें →",
    },
    "de": {
        "nav_aria": "Hauptnavigation",
        "home": "Zufallsgenerator",
        "dice": "Würfel",
        "coin": "Münzwurf",
        "cups": "Becherspiel",
        "guide": "Anleitung",
        "articles": "Artikel",
        "about": "Über uns",
        "contact": "Kontakt",
        "cookie_link": "Cookie-Einstellungen",
        "ck_text": "Wir nutzen den lokalen Speicher für Ihre Einstellungen (Design, Sprache, Ton) sowie Google AdSense-Cookies zur Auslieferung und Messung von Anzeigen. Siehe unsere",
        "ck_priv": "Datenschutzerklärung",
        "ck_accept": "Alle akzeptieren",
        "ck_ess": "Nur notwendige",
        "art_h": "Artikel und Ratgeber",
        "art_p": "Erfahre, wie Zufallszahlen funktionieren, wie man faire Auslosungen durchführt und wie man Zufall im Unterricht und bei Spielen nutzt.",
        "art_all": "Alle Artikel ansehen →",
    },
    "es": {
        "nav_aria": "Navegación principal",
        "home": "Generador",
        "dice": "Dados",
        "coin": "Lanzar moneda",
        "cups": "Vasos",
        "guide": "Guía",
        "articles": "Artículos",
        "about": "Acerca de",
        "contact": "Contacto",
        "cookie_link": "Configuración de cookies",
        "ck_text": "Usamos almacenamiento local para recordar tus preferencias (tema, idioma, sonido) y cookies de Google AdSense para mostrar y medir anuncios. Consulta nuestra",
        "ck_priv": "Política de privacidad",
        "ck_accept": "Aceptar todo",
        "ck_ess": "Solo esenciales",
        "art_h": "Artículos y guías",
        "art_p": "Aprende cómo funcionan los números aleatorios, cómo hacer sorteos justos y cómo usar el azar en clase y en juegos.",
        "art_all": "Ver todos los artículos →",
    },
    "pt": {
        "nav_aria": "Navegação principal",
        "home": "Gerador",
        "dice": "Dados",
        "coin": "Cara ou coroa",
        "cups": "Copos",
        "guide": "Guia",
        "articles": "Artigos",
        "about": "Sobre",
        "contact": "Contato",
        "cookie_link": "Configurações de cookies",
        "ck_text": "Usamos armazenamento local para lembrar suas preferências (tema, idioma, som) e cookies do Google AdSense para exibir e medir anúncios. Veja nossa",
        "ck_priv": "Política de Privacidade",
        "ck_accept": "Aceitar tudo",
        "ck_ess": "Apenas essenciais",
        "art_h": "Artigos e guias",
        "art_p": "Saiba como funcionam os números aleatórios, como fazer sorteios justos e como usar o acaso na sala de aula e em jogos.",
        "art_all": "Ver todos os artigos →",
    },
    "id": {
        "nav_aria": "Navigasi utama",
        "home": "Generator Angka",
        "dice": "Lempar Dadu",
        "coin": "Lempar Koin",
        "cups": "Acak Gelas",
        "guide": "Panduan",
        "articles": "Artikel",
        "about": "Tentang",
        "contact": "Kontak",
        "cookie_link": "Pengaturan cookie",
        "ck_text": "Kami menggunakan penyimpanan lokal untuk mengingat preferensi Anda (tema, bahasa, suara) dan cookie Google AdSense untuk menampilkan serta mengukur iklan. Lihat",
        "ck_priv": "Kebijakan Privasi kami",
        "ck_accept": "Terima semua",
        "ck_ess": "Hanya esensial",
        "art_h": "Artikel dan panduan",
        "art_p": "Pelajari cara kerja angka acak, cara mengadakan undian yang adil, serta ide penggunaan di kelas dan permainan.",
        "art_all": "Lihat semua artikel →",
    },
    "ar": {
        "nav_aria": "التنقل الرئيسي",
        "home": "مولد الأرقام",
        "dice": "رمي النرد",
        "coin": "رمي العملة",
        "cups": "خلط الأكواب",
        "guide": "الدليل",
        "articles": "مقالات",
        "about": "حول الموقع",
        "contact": "اتصل بنا",
        "cookie_link": "إعدادات ملفات تعريف الارتباط",
        "ck_text": "نستخدم التخزين المحلي لحفظ تفضيلاتك (المظهر، اللغة، الصوت) وملفات تعريف الارتباط من Google AdSense لعرض الإعلانات وقياسها. راجع",
        "ck_priv": "سياسة الخصوصية",
        "ck_accept": "قبول الكل",
        "ck_ess": "الضرورية فقط",
        "art_h": "مقالات وأدلة",
        "art_p": "تعرّف على كيفية عمل الأرقام العشوائية، وكيفية إجراء سحب عادل، وأفكار لاستخدام المصادفة في الفصل الدراسي والألعاب.",
        "art_all": "عرض جميع المقالات ←",
    },
}

# Rich localized content blocks for non-English About, Dice, Coin Flip, and Cup Shuffle pages
# so every localized page has 500-800+ words of genuine, helpful editorial text (no thin pages in sitemap.xml).
LOCAL_EXTRA = {
    "fr": {
        "about": """
<h3>Pourquoi nous avons créé Randomly</h3>
<p>Beaucoup de sites affichent simplement un chiffre brut sans explication. Nous voulions un outil à la fois rigoureusement équitable, rapide sur mobile comme sur ordinateur, et agréable à utiliser en groupe. Que ce soit pour désigner le premier joueur d'une partie, interroger un élève au hasard en classe, organiser un tirage au sort transparent ou départager deux options, le résultat doit être instantané et incontestable. Randomly associe donc un tirage cryptographique sans biais à cinq animations visuelles claires : la roue, la caisse mystère, la machine à nombres, le tirage de carte et la pluie des nuages.</p>
<h3>Comment l'équité mathématique est garantie</h3>
<p>Chaque nombre est tiré directement dans votre navigateur grâce à l'interface standard <code>crypto.getRandomValues</code> (Web Crypto API), qui s'appuie sur le générateur d'entropie du système d'exploitation. Pour convertir ces bits aléatoires en un entier compris dans votre intervalle sans favoriser les petites valeurs, nous appliquons un échantillonnage par rejet (<em>rejection sampling</em>). Cela élimine totalement le biais de modulo : chaque nombre entre votre minimum et votre maximum possède exactement la même probabilité de sortir. De plus, le nombre gagnant est déterminé avant le début de l'animation ; l'animation ne fait que mettre en scène ce résultat déjà fixé.</p>
<h3>Tous les outils disponibles sur Randomly</h3>
<ul>
<li><strong><a href="/fr/">Générateur de nombres aléatoires :</a></strong> choisissez n'importe quelle plage de 1 à 1 000 000, activez l'option « Sans répétition » pour tirer sans remise et copiez l'historique de vos tirages récents.</li>
<li><strong><a href="/fr/dice/">Lanceur de dés 3D :</a></strong> lancez un véritable dé cubique à six faces avec physique de rebond et probabilité exacte de 1 sur 6 par face.</li>
<li><strong><a href="/fr/coin-flip/">Pile ou face 3D :</a></strong> faites tourner une pièce dorée en 3D pour trancher n'importe quelle décision à 50/50.</li>
<li><strong><a href="/fr/cup-shuffle/">Gobelets à nombres :</a></strong> cachez des nombres personnalisés ou de 1 à N sous 2 à 10 gobelets, mélangez-les et soulevez un gobelet.</li>
<li><strong><a href="/fr/guide/">Guide complet</a> et <a href="/articles/">Articles spécialisés :</a></strong> comprenez la différence entre hasard vrai et pseudo-hasard, les probabilités aux dés et les bonnes pratiques d'échantillonnage.</li>
</ul>
<h3>Respect de la vie privée et financement</h3>
<p>Vos plages de nombres et vos résultats restent intégralement sur votre appareil : aucune donnée de tirage n'est transmise à nos serveurs. Seuls vos réglages d'interface (langue, thème clair ou sombre, son et mode choisi) sont conservés dans le stockage local de votre navigateur. Pour maintenir le site gratuit et sans inscription, Randomly peut afficher des annonces via Google AdSense, conformément à notre <a href="/fr/privacy/">Politique de confidentialité</a>. Pour toute suggestion ou signalement de bug, écrivez-nous via la <a href="/contact/">page de contact</a>.</p>""",
        "dice": """
<h3>Comment utiliser le lanceur de dés en ligne</h3>
<ol>
<li>Ouvrez la page et appuyez sur <strong>Lancer</strong>. Le dé 3D est projeté en l'air, rebondit sur le tapis et s'immobilise.</li>
<li>Lisez le résultat sur la face supérieure du dé ainsi qu'en grands caractères sous la scène.</li>
<li>Appuyez sur <strong>Passer / Révéler maintenant</strong> pendant le lancer pour afficher la face immédiatement, ou cochez <strong>Passer l'animation</strong> dans les options pour des lancers instantanés.</li>
<li>Consultez la liste <strong>Tirages récents</strong> pour vérifier vos dix derniers lancers, copier un résultat ou copier toute la série en un clic.</li>
</ol>
<h3>Pourquoi ce dé virtuel est parfaitement équilibré</h3>
<p>Un dé physique en plastique ou en résine présente souvent de légères imperfections de moulage, des arêtes usées ou des cavités de points qui déplacent son centre de gravité. Sur Randomly, chaque lancer fait appel à la source aléatoire cryptographique de votre navigateur (Web Crypto API) avec rejet des valeurs hors plage. Chacune des six faces (1, 2, 3, 4, 5 et 6) possède ainsi une probabilité stricte de 1/6 (environ 16,67 %) à chaque jet. Le résultat est arrêté avant le départ de l'animation 3D, et chaque lancer est mathématiquement indépendant des précédents.</p>
<h3>Quand utiliser un dé en ligne et idées de jeux rapides</h3>
<ul>
<li><strong>Jeux de société en déplacement :</strong> remplacez immédiatement un dé perdu sans interrompre votre partie.</li>
<li><strong>Le plus grand score gagne :</strong> chaque joueur lance une fois, le chiffre le plus élevé remporte la manche (relancez en cas d'égalité).</li>
<li><strong>Course à 20 :</strong> additionnez vos lancers successifs pour atteindre exactement 20 ; si vous dépassez 20, vous passez votre tour.</li>
<li><strong>Jeu du Cochon (Pig) :</strong> relancez autant de fois que vous l'osez pour cumuler des points durant votre tour, mais si vous faites un 1, les points du tour sont perdus.</li>
<li><strong>Ateliers de probabilités en classe :</strong> réalisez 60 lancers, notez la fréquence de chaque face et observez comment la répartition se rapproche d'un sixième à mesure que l'échantillon grandit.</li>
</ul>
<p>Pour approfondir les probabilités, consultez notre <a href="/fr/guide/">Guide du générateur aléatoire</a> ou essayez le <a href="/fr/coin-flip/">Pile ou face</a> et les <a href="/fr/cup-shuffle/">Gobelets à nombres</a>.</p>""",
        "coin-flip": """
<h3>Comment utiliser le pile ou face 3D</h3>
<ol>
<li>Annoncez clairement avant le lancer quelle option correspond à <strong>Pile</strong> et laquelle correspond à <strong>Face</strong>.</li>
<li>Appuyez sur <strong>Lancer</strong>. La pièce dorée s'élève, tournoie rapidement et retombe à plat.</li>
<li>Découvrez le résultat affiché sur la pièce et en grand sous l'animation, puis retrouvez vos essais précédents dans <strong>Tirages récents</strong>.</li>
<li>Utilisez <strong>Passer / Révéler maintenant</strong> ou l'option <strong>Passer l'animation</strong> lorsque vous avez besoin d'une série de tirages rapides.</li>
</ol>
<h3>Une probabilité exacte de 50 / 50 sans biais physique</h3>
<p>Lorsqu'on lance une vraie pièce de monnaie avec le pouce, la physique montre qu'elle conserve une très légère tendance (autour de 50,8 %) à retomber du côté qui était tourné vers le haut au départ, en raison de la précession en vol. Notre pièce virtuelle élimine ce biais mécanique : l'issue est choisie par le générateur cryptographique du navigateur avant même le mouvement de la pièce. Pile et Face ont chacun exactement 50 % de chances à chaque lancer, quelle que soit la série qui vient de sortir.</p>
<h3>Comprendre les séries et éviter le sophisme du joueur</h3>
<p>Sur 20 ou 50 lancers, il est tout à fait normal d'observer quatre, cinq ou six résultats identiques d'affilée. Beaucoup de personnes pensent qu'après cinq « Face » consécutifs, « Pile » aurait plus de chances de sortir au coup suivant : c'est le <em>sophisme du joueur</em>. La pièce n'a aucune mémoire ; au sixième lancer, la probabilité reste exactement de 1 sur 2. Pour trancher entre plus de deux choix, utilisez notre <a href="/fr/">générateur de nombres aléatoires</a> ou les <a href="/fr/cup-shuffle/">gobelets à nombres</a>.</p>""",
        "cup-shuffle": """
<h3>Comment jouer aux gobelets à nombres</h3>
<ol>
<li>Sélectionnez le <strong>nombre de gobelets</strong> (de 2 à 10) dans le menu déroulant des réglages.</li>
<li>Choisissez <strong>Sélection rapide</strong> pour numéroter automatiquement les gobelets de 1 à N, ou <strong>Nombres personnalisés</strong> pour saisir vos propres valeurs (jusqu'à six chiffres, nombres négatifs inclus).</li>
<li>Au départ, les gobelets sont soulevés afin que tout le monde puisse vérifier les nombres en jeu.</li>
<li>Appuyez sur <strong>Mélanger</strong> : les gobelets s'abaissent, permutent à grande vitesse, puis s'arrêtent.</li>
<li>Touchez ou cliquez sur un gobelet pour le soulever et révéler votre numéro. Les autres gobelets se soulèvent ensuite en grisé pour montrer où se trouvaient les autres valeurs.</li>
<li>Activez l'option <strong>Sans répétition</strong> si vous souhaitez que chaque gobelet choisi soit retiré de la table aux tours suivants jusqu'au dernier.</li>
</ol>
<h3>Pourquoi il est impossible de tricher en suivant un gobelet des yeux</h3>
<p>Dans un jeu de bonneteau classique, un observateur attentif ou une caméra au ralenti peut suivre le déplacement d'un gobelet. Ici, dès que le mélange visuel s'arrête, l'algorithme redistribue secrètement les nombres sous les gobelets selon le mélange équitable de Fisher-Yates alimenté par la source cryptographique du navigateur (<code>crypto.getRandomValues</code>). Chaque gobelet a donc exactement la même probabilité (1 sur N) de cacher n'importe quel nombre, ce qui garantit une équité parfaite pour déterminer un ordre de passage, attribuer des lots ou animer un jeu en classe.</p>""",
    },
    "es": {
        "about": """
<h3>Por qué creamos Randomly</h3>
<p>Existen muchas páginas que muestran un número al azar en texto plano, pero queríamos construir una herramienta que fuera matemáticamente justa, rápida en teléfonos móviles y entretenida para compartir en grupo. Elegir quién empieza en un juego de mesa, seleccionar a un estudiante en clase, realizar un sorteo rápido o decidir entre varias opciones debe llevar solo unos segundos y no dejar dudas sobre su imparcialidad. Por eso Randomly combina generación aleatoria criptográfica con cinco modos de revelación visuales: ruleta, caja misteriosa, máquina de números, robo de cartas y lluvia de nubes.</p>
<h3>Cómo garantizamos resultados 100 % imparciales</h3>
<p>Todos los números se generan directamente en tu navegador mediante la API Web Crypto (<code>crypto.getRandomValues</code>), que obtiene entropía real del sistema operativo de tu dispositivo. Para transformar esos bits aleatorios en un número dentro de tu rango sin favorecer ningún valor, utilizamos muestreo por rechazo (<em>rejection sampling</em>). Esto elimina el llamado sesgo de módulo y asegura que cada número entero entre el mínimo y el máximo (ambos incluidos) tenga exactamente la misma probabilidad de salir. Además, el número ganador se decide antes de que empiece la animación visual.</p>
<h3>Herramientas incluidas en Randomly</h3>
<ul>
<li><strong><a href="/es/">Generador de números aleatorios:</a></strong> cualquier rango de 1 a 1.000.000, con modo «Sin repeticiones» e historial de sorteos recientes listo para copiar.</li>
<li><strong><a href="/es/dice/">Lanzador de dados 3D:</a></strong> un dado clásico de seis caras con física realista y probabilidad exacta de 1/6 por cara.</li>
<li><strong><a href="/es/coin-flip/">Cara o cruz 3D:</a></strong> lanza una moneda dorada en 3D con probabilidad exacta del 50 % para cada lado.</li>
<li><strong><a href="/es/cup-shuffle/">Vasos con números:</a></strong> esconde de 2 a 10 números (rápidos o personalizados), mézclalos a toda velocidad y levanta un vaso.</li>
<li><strong><a href="/es/guide/">Guía práctica</a> y <a href="/articles/">Artículos:</a></strong> explicaciones claras sobre azar, probabilidad y usos educativos.</li>
</ul>
<h3>Privacidad y sostenibilidad del sitio</h3>
<p>Los rangos que introduces y los números generados nunca salen de tu dispositivo ni se guardan en ningún servidor. Solo recordamos tus preferencias visuales (idioma, modo claro u oscuro y sonido) en el almacenamiento local del navegador. Para mantener el sitio gratuito y sin registro, podemos mostrar anuncios de Google AdSense conforme a nuestra <a href="/es/privacy/">Política de privacidad</a>. Si tienes sugerencias o encuentras algún error, escríbenos desde la <a href="/contact/">página de contacto</a>.</p>""",
        "dice": """
<h3>Cómo usar el lanzador de dados online</h3>
<ol>
<li>Abre la página y pulsa <strong>Lanzar</strong>. El dado 3D salta al aire, rebota sobre el tablero y se detiene mostrando el resultado en su cara superior.</li>
<li>El número obtenido aparece también en tamaño grande debajo del escenario y se añade automáticamente a <strong>Sorteos recientes</strong>.</li>
<li>Pulsa <strong>Saltar / Revelar ahora</strong> durante el vuelo para ver el resultado al instante, o activa <strong>Saltar animación</strong> en Opciones.</li>
<li>Usa los botones de <strong>Sorteos recientes</strong> para copiar todos tus resultados o limpiar la lista cuando empieces una partida nueva.</li>
</ol>
<h3>Por qué este dado virtual es más justo que uno físico</h3>
<p>Los dados físicos pueden tener pequeñas burbujas internas, bordes desgastados o diferencias de peso por los puntos grabados. Nuestro dado en línea utiliza la fuente criptográfica del navegador con muestreo por rechazo: cada una de las seis caras (del 1 al 6) tiene exactamente un 16,67 % (1 de 6) de probabilidad en cada tirada, sin memoria de las tiradas anteriores y sin enviar datos a ningún servidor.</p>
<h3>Usos prácticos y juegos rápidos con un dado</h3>
<ul>
<li><strong>Partidas de juegos de mesa:</strong> sustituye al instante un dado perdido desde cualquier móvil.</li>
<li><strong>Tirada más alta gana:</strong> cada jugador lanza una vez para decidir quién sale primero o resolver un empate.</li>
<li><strong>Carrera hasta 20:</strong> suma tus tiradas turno tras turno hasta llegar exactamente a 20 sin pasarte.</li>
<li><strong>El juego del Cerdo (Pig):</strong> tira tantas veces como quieras en tu turno sumando puntos, pero si sale un 1 pierdes los puntos acumulados en ese turno.</li>
<li><strong>Experimentos de probabilidad en el aula:</strong> realiza 60 tiradas con tus alumnos y comprueba cómo cada número tiende a aparecer unas diez veces.</li>
</ul>""",
        "coin-flip": """
<h3>Cómo lanzar una moneda virtual en 3D</h3>
<ol>
<li>Acuerda antes de lanzar qué opción corresponde a <strong>Cara</strong> y cuál a <strong>Cruz</strong>.</li>
<li>Pulsa <strong>Lanzar</strong>. La moneda dorada gira en el aire, rebota y se posa mostrando el lado ganador.</li>
<li>Consulta tus lanzamientos anteriores en la lista <strong>Sorteos recientes</strong> o activa <strong>Saltar animación</strong> para obtener respuestas instantáneas.</li>
</ol>
<h3>Un 50 / 50 real y el mito de las rachas</h3>
<p>Cada lanzamiento se decide con el generador criptográfico de tu navegador antes de que empiece el giro 3D, garantizando un 50 % exacto para Cara y un 50 % para Cruz. En secuencias de 20 o 50 lanzamientos es totalmente normal ver rachas de cuatro o cinco resultados iguales seguidos. Creer que después de varias Caras seguidas «toca» salir Cruz se conoce como la <em>falacia del apostador</em>: la moneda no tiene memoria y el siguiente lanzamiento sigue siendo exactamente 50/50.</p>""",
        "cup-shuffle": """
<h3>Cómo jugar a los vasos con números</h3>
<ol>
<li>Elige entre <strong>2 y 10 vasos</strong> en el selector de configuración.</li>
<li>Usa <strong>Selección rápida</strong> (números del 1 al N) o <strong>Números personalizados</strong> para escribir el valor de cada vaso.</li>
<li>Al inicio los vasos están levantados para que todos vean qué números participan en la ronda.</li>
<li>Pulsa <strong>Mezclar</strong>: los vasos cubren los números y se intercambian a gran velocidad.</li>
<li>Toca cualquier vaso para levantarlo y descubrir tu número; un instante después, los demás vasos se levantan atenuados para mostrar dónde estaba cada valor.</li>
<li>Activa <strong>Sin repeticiones</strong> para que cada vaso elegido se retire de la mesa en las rondas siguientes hasta que solo quede uno.</li>
</ol>
<h3>Imposible seguir con la vista: sorteo criptográfico al detenerse</h3>
<p>Aunque los vasos se cruzan visiblemente en pantalla, al detenerse los números se vuelven a repartir bajo ellos mediante el algoritmo de Fisher-Yates con aleatoriedad criptográfica. Así nadie puede hacer trampa grabando la pantalla a cámara lenta ni siguiendo un vaso con la mirada: cada vaso tiene exactamente la misma probabilidad de esconder cualquier número.</p>""",
    },
    "pt": {
        "about": """
<h3>Por que criamos o Randomly</h3>
<p>Muitos sites apenas exibem um número aleatório sem contexto. Criamos o Randomly para oferecer um sorteador matematicamente justo, rápido no celular e divertido para usar em grupo. Seja para decidir quem começa um jogo, sortear um aluno em sala de aula, realizar um sorteio rápido ou desempatar uma escolha, o resultado leva poucos segundos e é totalmente transparente. O site combina geração criptográfica imparcial com cinco animações: roleta, caixa misteriosa, máquina de números, sorteio de cartas e chuva.</p>
<h3>Como garantimos a justiça matemática</h3>
<p>Os números são gerados diretamente no seu navegador usando a Web Crypto API (<code>crypto.getRandomValues</code>) com amostragem por rejeição (<em>rejection sampling</em>). Isso elimina o viés de módulo e garante que todos os números inteiros entre o mínimo e o máximo escolhidos tenham exatamente a mesma probabilidade de sair. O número vencedor é definido antes do início da animação, que apenas revela o resultado.</p>
<h3>Ferramentas disponíveis</h3>
<ul>
<li><strong><a href="/pt/">Gerador de números aleatórios:</a></strong> intervalos de 1 a 1.000.000, opção «Sem repetições» e histórico de sorteios recentes.</li>
<li><strong><a href="/pt/dice/">Rolador de dados 3D:</a></strong> um dado clássico de seis faces com física de quique e chance exata de 1/6 por face.</li>
<li><strong><a href="/pt/coin-flip/">Cara ou coroa 3D:</a></strong> moeda dourada 3D com probabilidade exata de 50/50.</li>
<li><strong><a href="/pt/cup-shuffle/">Copos com números:</a></strong> esconda números sob 2 a 10 copos, embaralhe e escolha um copo para revelar.</li>
<li><strong><a href="/pt/guide/">Guia</a> e <a href="/articles/">Artigos:</a></strong> explicações claras sobre probabilidade, sorteios justos e atividades escolares.</li>
</ul>
<h3>Privacidade e funcionamento gratuito</h3>
<p>Os valores digitados e os números sorteados permanecem apenas no seu dispositivo e nunca são enviados aos nossos servidores. O site salva apenas preferências de idioma, tema e som no armazenamento local do navegador. Para manter o acesso gratuito, exibimos anúncios pelo Google AdSense conforme explicado em nossa <a href="/pt/privacy/">Política de Privacidade</a>. Dúvidas ou sugestões podem ser enviadas pela <a href="/contact/">página de contato</a>.</p>""",
        "dice": """
<h3>Como usar o rolador de dados online</h3>
<ol>
<li>Abra a página e toque em <strong>Rolar</strong>. O dado 3D é lançado, quica sobre a mesa e para mostrando o resultado na face superior.</li>
<li>O número sorteado também aparece em destaque abaixo da animação e fica registrado em <strong>Sorteios recentes</strong>.</li>
<li>Use <strong>Pular / Revelar agora</strong> durante o giro ou marque <strong>Pular animação</strong> nas opções para resultados instantâneos.</li>
</ol>
<h3>Por que este dado virtual é totalmente imparcial</h3>
<p>Dados físicos podem apresentar pequenas diferenças de peso ou desgaste nas bordas. Aqui, cada rolagem usa a fonte aleatória criptográfica do navegador sem viés de módulo: cada face de 1 a 6 tem exatamente 16,67 % (1 em 6) de chance em todos os lançamentos, sem influência de resultados anteriores. Ideal para jogos de tabuleiro, RPG, aulas de matemática e decisões rápidas.</p>""",
        "coin-flip": """
<h3>Como usar o cara ou coroa 3D</h3>
<ol>
<li>Defina antes do lançamento o que significa <strong>Cara</strong> e o que significa <strong>Coroa</strong>.</li>
<li>Toque em <strong>Lançar</strong> para ver a moeda dourada 3D girar e pousar na mesa.</li>
<li>Confira o histórico em <strong>Sorteios recentes</strong> ou ative <strong>Pular animação</strong> quando precisar de respostas imediatas.</li>
</ol>
<h3>Probabilidade exata de 50 / 50 em cada jogada</h3>
<p>O resultado é escolhido pela fonte criptográfica do seu navegador antes do início do giro. Mesmo que saiam quatro ou cinco Caras seguidas, a próxima jogada continua tendo exatamente 50 % de chance para cada lado — a moeda não tem memória.</p>""",
        "cup-shuffle": """
<h3>Como jogar os copos com números</h3>
<ol>
<li>Escolha de <strong>2 a 10 copos</strong> no menu de configurações.</li>
<li>Selecione <strong>Escolha rápida</strong> (1 até N) ou <strong>Números personalizados</strong> para digitar valores próprios em cada copo.</li>
<li>Toque em <strong>Embaralhar</strong>: os copos cobrem os números e trocam de lugar rapidamente.</li>
<li>Toque em um copo para levantá-lo e revelar seu número. Ative <strong>Sem repetições</strong> para remover cada copo já escolhido nas rodadas seguintes.</li>
</ol>
<h3>Sorteio criptográfico impossível de rastrear</h3>
<p>Quando os copos param de se mover, os números são redistribuídos sob eles com o algoritmo de Fisher-Yates usando aleatoriedade criptográfica. Assim, seguir um copo com os olhos não dá vantagem a ninguém: todos os copos têm a mesma chance de esconder qualquer número.</p>""",
    },
    "de": {
        "about": """
<h3>Warum wir Randomly entwickelt haben</h3>
<p>Viele Webseiten geben einfach nur eine nackte Zahl aus. Wir wollten einen Zufallszahlengenerator schaffen, der mathematisch absolut fair ist, auf Smartphones wie auf Desktop-PCs sofort reagiert und beim gemeinsamen Nutzen Spaß macht. Ob im Unterricht, beim Spieleabend, bei einer Auslosung oder einer schnellen Alltagsentscheidung: Randomly verbindet kryptografisch faire Zufallswerte mit fünf klaren Enthüllungsanimationen (Glücksrad, Geheimkiste, Zahlenmaschine, Kartenzug und Wolkenregen).</p>
<h3>Wie echte Chancengleichheit sichergestellt wird</h3>
<p>Alle Zahlen werden direkt in deinem Browser über die Web Crypto API (<code>crypto.getRandomValues</code>) erzeugt. Um die Zufallsbits ohne Verzerrung auf deinen gewählten Bereich abzubilden, nutzt Randomly das sogenannte Verwerfungsverfahren (<em>Rejection Sampling</em>). Dadurch wird der Modulo-Bias vollständig vermieden, sodass jede ganze Zahl zwischen Minimum und Maximum exakt dieselbe Wahrscheinlichkeit besitzt. Das Ergebnis steht bereits fest, bevor die Animation startet.</p>
<h3>Werkzeuge auf Randomly</h3>
<ul>
<li><strong><a href="/de/">Zufallszahlengenerator:</a></strong> beliebige Bereiche von 1 bis 1.000.000, Option „Ohne Wiederholung“ und Verlauf der letzten Ziehungen.</li>
<li><strong><a href="/de/dice/">3D-Würfel:</a></strong> ein klassischer sechsseitiger Würfel mit realistischer Wurfphysik und exakter 1/6-Chance pro Seite.</li>
<li><strong><a href="/de/coin-flip/">3D-Münzwurf:</a></strong> wirf eine goldene 3D-Münze für eine faire 50/50-Entscheidung zwischen Kopf und Zahl.</li>
<li><strong><a href="/de/cup-shuffle/">Zahlen-Becherspiel:</a></strong> verstecke Zahlen unter 2 bis 10 Bechern, lass sie mischen und decke einen Becher auf.</li>
<li><strong><a href="/de/guide/">Anleitung</a> und <a href="/articles/">Fachartikel:</a></strong> verständliche Beiträge über Wahrscheinlichkeit, Zufall und Unterrichtsideen.</li>
</ul>
<h3>Datenschutz und Finanzierung</h3>
<p>Deine eingegebenen Bereiche und gezogenen Zahlen verlassen niemals dein Gerät. Lediglich Einstellungen wie Sprache, helles/dunkles Design und Ton werden lokal im Browser gespeichert. Um das Angebot kostenlos bereitzustellen, können Anzeigen über Google AdSense eingeblendet werden (Details in unserer <a href="/de/privacy/">Datenschutzerklärung</a>). Feedback kannst du jederzeit über die <a href="/contact/">Kontaktseite</a> senden.</p>""",
        "dice": """
<h3>So nutzt du den Online-Würfel</h3>
<ol>
<li>Öffne die Seite und tippe auf <strong>Würfeln</strong>. Der 3D-Würfel fliegt hoch, prallt ab und bleibt mit der gewürfelten Augenzahl nach oben liegen.</li>
<li>Unter der Animation erscheint das Ergebnis groß lesbar und wird in den <strong>Letzten Ziehungen</strong> gespeichert.</li>
<li>Mit <strong>Überspringen / Jetzt zeigen</strong> oder der Option <strong>Animation überspringen</strong> erhältst du das Ergebnis sofort ohne Wartezeit.</li>
</ol>
<h3>Warum dieser digitale Würfel vollkommen fair ist</h3>
<p>Echte Würfel haben durch abgerundete Kanten oder ausgefräste Augen oft minimale Schwerpunktabweichungen. Unser Online-Würfel nutzt den kryptografischen Zufallsgenerator deines Browsers: Jede der sechs Seiten (1 bis 6) hat bei jedem Wurf exakt die Wahrscheinlichkeit 1/6 (ca. 16,67 %), völlig unabhängig von vorherigen Würfen. Ideal für Gesellschaftsspiele unterwegs, den Mathematikunterricht oder schnelle Entscheidungsrunden.</p>""",
        "coin-flip": """
<h3>So funktioniert der 3D-Münzwurf</h3>
<ol>
<li>Lege vor dem Wurf fest, wofür <strong>Kopf</strong> und wofür <strong>Zahl</strong> steht.</li>
<li>Tippe auf <strong>Werfen</strong>: Die goldene 3D-Münze wirbelt durch die Luft und landet flach auf dem Tisch.</li>
<li>In den <strong>Letzten Ziehungen</strong> kannst du frühere Würfe jederzeit nachsehen oder kopieren.</li>
</ol>
<h3>Exakte 50/50-Wahrscheinlichkeit ohne Serien-Trugschluss</h3>
<p>Das Ergebnis wird vor dem Start der Animation kryptografisch im Browser bestimmt. Auch nach mehreren gleichen Ergebnissen hintereinander bleibt die Chance beim nächsten Wurf exakt 50 % für Kopf und 50 % für Zahl – eine Münze hat kein Gedächtnis.</p>""",
        "cup-shuffle": """
<h3>So spielst du das Zahlen-Becherspiel</h3>
<ol>
<li>Wähle in den Einstellungen zwischen <strong>2 und 10 Bechern</strong>.</li>
<li>Nutze <strong>Schnellauswahl</strong> (1 bis N) oder <strong>Eigene Zahlen</strong>, um für jeden Becher einen eigenen Wert einzutragen.</li>
<li>Tippe auf <strong>Mischen</strong>: Die Becher senken sich über die Zahlen und tauschen blitzschnell ihre Plätze.</li>
<li>Tippe auf einen Becher, um ihn anzuheben und deine Zahl zu enthüllen. Mit <strong>Ohne Wiederholung</strong> scheidet jeder gezogene Becher für die nächste Runde aus.</li>
</ol>
<h3>Unmöglich mit den Augen zu verfolgen</h3>
<p>Sobald die Becher zum Stillstand kommen, werden die Zahlen darunter per kryptografischem Fisher-Yates-Verfahren neu verteilt. Selbst Zeitlupenaufnahmen helfen nicht – jeder Becher birgt mit exakt gleicher Wahrscheinlichkeit jede Zahl.</p>""",
    },
    "id": {
        "about": """
<h3>Mengapa Kami Membuat Randomly</h3>
<p>Banyak situs hanya menampilkan angka acak tanpa penjelasan. Kami membangun Randomly agar adil secara matematis, cepat di ponsel maupun komputer, dan menyenangkan saat digunakan bersama. Baik untuk menentukan giliran pertama dalam permainan, menunjuk siswa di kelas, mengadakan undian sederhana, maupun mengambil keputusan cepat, Randomly menggabungkan generator acak kriptografis dengan lima animasi: roda putar, peti misteri, mesin angka, ambil kartu, dan hujan awan.</p>
<h3>Cara Kami Menjaga Keadilan Hasil</h3>
<p>Setiap angka dibuat langsung di browser Anda menggunakan Web Crypto API (<code>crypto.getRandomValues</code>) dengan metode <em>rejection sampling</em>. Metode ini menghilangkan bias modulo sehingga setiap bilangan bulat dari nilai minimum hingga maksimum memiliki peluang yang persis sama. Angka pemenang ditentukan sebelum animasi dimulai, sehingga animasi hanya menampilkan hasil yang sudah ditetapkan.</p>
<h3>Alat yang Tersedia di Randomly</h3>
<ul>
<li><strong><a href="/id/">Generator angka acak:</a></strong> rentang 1 hingga 1.000.000 dengan opsi Tanpa pengulangan dan daftar riwayat undian.</li>
<li><strong><a href="/id/dice/">Pelempar dadu 3D:</a></strong> dadu enam sisi 3D dengan fisika pantulan nyata dan peluang 1/6 yang setara.</li>
<li><strong><a href="/id/coin-flip/">Lempar koin 3D:</a></strong> koin emas 3D dengan peluang 50/50 yang adil antara Sisi Gambar dan Sisi Angka.</li>
<li><strong><a href="/id/cup-shuffle/">Acak gelas angka:</a></strong> sembunyikan angka di bawah 2 hingga 10 gelas, acak, lalu pilih satu gelas.</li>
<li><strong><a href="/id/guide/">Panduan</a> dan <a href="/articles/">Artikel:</a></strong> penjelasan mudah tentang probabilitas, keacakan, dan ide kegiatan kelas.</li>
</ul>
<h3>Privasi dan Dukungan</h3>
<p>Rentang angka dan hasil undian Anda diproses sepenuhnya di perangkat Anda dan tidak pernah dikirim ke server kami. Kami hanya menyimpan pengaturan tampilan (bahasa, tema terang/gelap, dan suara) di penyimpanan lokal browser. Untuk menjaga layanan tetap gratis, situs ini dapat menampilkan iklan Google AdSense sesuai <a href="/id/privacy/">Kebijakan Privasi</a> kami. Hubungi kami kapan saja melalui <a href="/contact/">halaman kontak</a>.</p>""",
        "dice": """
<h3>Cara Menggunakan Pelempar Dadu Online</h3>
<ol>
<li>Buka halaman dan tekan <strong>Lempar</strong>. Dadu 3D akan terlempar, memantul di lantai, lalu berhenti.</li>
<li>Lihat angka yang muncul di sisi atas dadu serta pada kartu hasil di bawahnya.</li>
<li>Gunakan tombol <strong>Lewati / Ungkap sekarang</strong> atau aktifkan <strong>Lewati animasi</strong> di Pengaturan jika ingin hasil instan.</li>
</ol>
<h3>Mengapa Dadu Virtual Ini Benar-Benar Adil</h3>
<p>Dadu fisik sering kali memiliki sedikit ketidakseimbangan akibat cetakan atau sudut yang aus. Pelempar dadu ini menggunakan sumber acak kriptografis browser Anda sehingga keenam sisi (1 sampai 6) memiliki peluang tepat 1/6 (sekitar 16,67 %) pada setiap lemparan, cocok untuk permainan papan, kegiatan belajar probabilitas di kelas, maupun penentuan giliran cepat.</p>""",
        "coin-flip": """
<h3>Cara Menggunakan Lempar Koin 3D</h3>
<ol>
<li>Tentukan terlebih dahulu pilihan untuk masing-masing sisi koin sebelum melempar.</li>
<li>Tekan <strong>Lempar</strong> untuk melihat koin emas 3D berputar di udara dan mendarat.</li>
<li>Periksa hasil sebelumnya di daftar <strong>Undian terbaru</strong> atau aktifkan <strong>Lewati animasi</strong> untuk keputusan cepat.</li>
</ol>
<h3>Peluang 50 / 50 Murni di Setiap Lemparan</h3>
<p>Hasil ditentukan oleh sumber acak kriptografis browser sebelum koin berputar. Setiap lemparan bersifat independen: meskipun sisi yang sama muncul beberapa kali berturut-turut, peluang lemparan berikutnya tetap tepat 50 % untuk masing-masing sisi.</p>""",
        "cup-shuffle": """
<h3>Cara Bermain Acak Gelas Angka</h3>
<ol>
<li>Pilih jumlah gelas antara <strong>2 hingga 10</strong> pada menu pengaturan.</li>
<li>Gunakan <strong>Pilihan Cepat</strong> (angka 1 sampai N) atau <strong>Angka Kustom</strong> untuk mengisi angka sendiri di setiap gelas.</li>
<li>Tekan <strong>Acak</strong>: gelas akan menutup angka dan bertukar posisi dengan cepat.</li>
<li>Ketuk salah satu gelas untuk mengangkatnya dan melihat angka Anda. Aktifkan <strong>Tanpa pengulangan</strong> jika ingin gelas yang sudah dipilih dikeluarkan pada putaran berikutnya.</li>
</ol>
<h3>Tidak Bisa Dilacak dengan Mata</h3>
<p>Saat gelas berhenti bergerak, angka di bawahnyaجدی-acak ulang menggunakan algoritma Fisher-Yates berbasis kriptografi browser. Mengikuti gerakan gelas dengan mata atau rekaman gerak lambat tidak akan memberi keuntungan, sehingga setiap gelas memiliki peluang yang sama.</p>""",
    },
    "fil": {
        "about": """
<h3>Bakit Namin Ginawa ang Randomly</h3>
<p>Maraming website ang naglalabas lang ng numero nang walang paliwanag. Ginawa namin ang Randomly upang maging patas sa matematika, mabilis sa cellphone at computer, at masayang gamitin kasama ng klase o barkada. Sa pagpili kung sino ang mauuna sa laro, pagtawag ng estudyante, paggawa ng patas na raffle o pagdedesisyon, pinagsasama ng Randomly ang cryptographic random generation at limang reveal animations: gulong, mystery crate, number machine, card draw at cloud rain.</p>
<h3>Paano Namin Tinitiyak ang Patas na Resulta</h3>
<p>Lahat ng numero ay binubuo mismo sa iyong browser gamit ang Web Crypto API (<code>crypto.getRandomValues</code>) na may <em>rejection sampling</em>. Tinatanggal nito ang modulo bias kaya bawat buong numero mula minimum hanggang maximum ay may pantay na tsansang lumabas. Pinipili na ang nanalong numero bago pa magsimula ang animation.</p>
<h3>Mga Tool sa Randomly</h3>
<ul>
<li><strong><a href="/fil/">Random number generator:</a></strong> pumili ng saklaw mula 1 hanggang 1,000,000, gamitin ang Walang ulit, at kopyahin ang kamakailang bunot.</li>
<li><strong><a href="/fil/dice/">3D Dice roller:</a></strong> isang standard na anim-na-mukhang dice na may makatotohanang talbog at eksaktong 1/6 na tsansa bawat mukha.</li>
<li><strong><a href="/fil/coin-flip/">3D Coin flip:</a></strong> maghagis ng gintong 3D na barya para sa patas na 50/50 na desisyon.</li>
<li><strong><a href="/fil/cup-shuffle/">Number cup shuffle:</a></strong> magtago ng mga numero sa ilalim ng 2 hanggang 10 baso, balasahin, at pumili ng isa.</li>
<li><strong><a href="/fil/guide/">Gabay</a> at <a href="/articles/">Mga Artikulo:</a></strong> malinaw na paliwanag tungkol sa probabilidad at mga laro sa klase.</li>
</ul>
<h3>Privacy at Suporta</h3>
<p>Ang mga numerong inilalagay at binubunot mo ay nananatili sa iyong device at hindi ipinapadala sa aming server. Tanging ang wika, tema at tunog lamang ang sine-save sa local storage ng browser. Upang mapanatiling libre ang site, maaaring magpakita ng mga ad mula sa Google AdSense alinsunod sa aming <a href="/fil/privacy/">Patakaran sa Privacy</a>. Maaari kang magpadala ng mensahe sa <a href="/contact/">pahina ng contact</a>.</p>""",
        "dice": """
<h3>Paano Gamitin ang Online Dice Roller</h3>
<ol>
<li>Buksan ang pahina at pindutin ang <strong>Ihagis</strong>. Ang 3D dice ay ihahagis, tatalbog at hihinto nang nakaharap sa itaas ang nanalong numero.</li>
<li>Makikita rin ang resulta sa malaking numero sa ibaba at sa listahan ng <strong>Kamakailang bunot</strong>.</li>
<li>Pindutin ang <strong>Laktawan / Ibunyag ngayon</strong> o lagyan ng tsek ang <strong>Laktawan ang animation</strong> sa Mga Opsyon kung gusto mo ng agarang resulta.</li>
</ol>
<h3>Bakit Patas ang Virtual Dice na Ito</h3>
<p>Ang pisikal na dice ay maaaring magkaroon ng bahagyang hindi pagkakapantay dahil sa hugis o gasgas. Ang online roller na ito ay gumagamit ng cryptographic random source ng iyong browser kaya bawat isa sa anim na mukha (1 hanggang 6) ay may eksaktong 1/6 (16.67 %) na tsansa sa bawat hagis—angkop para sa board games, klase sa matematika at mabilisang pagpapasya.</p>""",
        "coin-flip": """
<h3>Paano Gamitin ang 3D Coin Flip</h3>
<ol>
<li>Magkasundo muna kung ano ang ibig sabihin ng <strong>Harap (Heads)</strong> at <strong>Likod (Tails)</strong> bago maghagis.</li>
<li>Pindutin ang <strong>Ihagis</strong> upang makitang umikot at lumapag ang 3D na barya.</li>
<li>Tingnan ang iyong mga nakaraang hagis sa <strong>Kamakailang bunot</strong> o gamitin ang <strong>Laktawan ang animation</strong> para sa mabilisang resulta.</li>
</ol>
<h3>Eksaktong 50 / 50 sa Bawat Hagis</h3>
<p>Ang resulta ay pinipili ng cryptographic generator ng browser bago pa umikot ang barya. Kahit lumabas nang ilang beses na sunod-sunod ang parehong panig, nananatiling eksaktong 50 % ang tsansa ng bawat panig sa susunod na hagis.</p>""",
        "cup-shuffle": """
<h3>Paano Laruin ang Number Cup Shuffle</h3>
<ol>
<li>Pumili ng <strong>2 hanggang 10 baso</strong> sa dropdown ng mga setting.</li>
<li>Gamitin ang <strong>Mabilisang Pili</strong> (1 hanggang N) o <strong>Custom na Numero</strong> upang maglagay ng sarili mong numero sa bawat baso.</li>
<li>Pindutin ang <strong>Balasahin</strong>: tatakpan ng mga baso ang mga numero at mabilis na magpapalit-palit ng puwesto.</li>
<li>Pumili ng isang baso upang iangat ito at makita ang iyong numero. I-on ang <strong>Walang ulit</strong> kung gusto mong alisin sa mesa ang bawat nabunot na baso sa susunod na round.</li>
</ol>
<h3>Hindi Kayang Sundan ng Mata</h3>
<p>Pagkahinto ng mga baso, muling ipinamamahagi nang palihim ang mga numero sa ilalim gamit ang cryptographic Fisher-Yates shuffle. Kaya kahit sundan mo ng tingin ang isang baso, bawat baso ay may pantay na tsansang magtago ng anumang numero.</p>""",
    },
    "ru": {
        "about": """
<h3>Зачем мы создали Randomly</h3>
<p>Многие сайты просто выводят случайную цифру на пустом экране. Мы хотели создать бесплатный генератор случайных чисел, который сочетает математическую честность, мгновенную работу на телефонах и компьютерах и приятную визуальную подачу. Когда нужно определить первого игрока в настольной игре, вызвать ученика к доске, провести честный розыгрыш или быстро принять решение, Randomly предлагает пять режимов открытия числа: колесо фортуны, таинственный ящик, числовую машину, вытягивание карты и грозовое облако.</p>
<h3>Как обеспечивается честность каждого результата</h3>
<p>Числа генерируются прямо в вашем браузере с помощью криптографического интерфейса Web Crypto API (<code>crypto.getRandomValues</code>). Чтобы перевести случайные биты в заданный диапазон без смещения вероятностей, используется метод отбраковки (<em>rejection sampling</em>). Это полностью исключает модульное смещение: каждое целое число от минимума до максимума включительно выпадает с абсолютно одинаковой вероятностью. Выигрышное число определяется до запуска анимации, поэтому визуальный эффект лишь раскрывает уже готовый результат.</p>
<h3>Все инструменты на сайте Randomly</h3>
<ul>
<li><strong><a href="/ru/">Генератор случайных чисел:</a></strong> любой диапазон от 1 до 1 000 000, режим «Без повторов» и список последних результатов с копированием.</li>
<li><strong><a href="/ru/dice/">3D-бросок кубика:</a></strong> классический шестигранный кубик с реалистичной физикой отскока и точной вероятностью 1/6 для каждой грани.</li>
<li><strong><a href="/ru/coin-flip/">3D-монетка (Орёл или решка):</a></strong> вращающаяся золотая монета с честным шансом 50 на 50.</li>
<li><strong><a href="/ru/cup-shuffle/">Стаканчики с числами:</a></strong> спрячьте числа под 2–10 стаканчиками, перемешайте их и откройте один.</li>
<li><strong><a href="/ru/guide/">Руководство</a> и <a href="/articles/">Статьи:</a></strong> понятные материалы о теории вероятностей, случайной выборке и играх.</li>
</ul>
<h3>Конфиденциальность и поддержка проекта</h3>
<p>Введённые вами диапазоны и выпавшие числа обрабатываются только на вашем устройстве и никогда не отправляются на сервер. В локальном хранилище браузера сохраняются лишь настройки интерфейса (язык, светлая или тёмная тема и звук). Чтобы сайт оставался бесплатным, на страницах могут показываться объявления Google AdSense в соответствии с нашей <a href="/ru/privacy/">Политикой конфиденциальности</a>. Связаться с нами можно через <a href="/contact/">страницу контактов</a>.</p>""",
        "dice": """
<h3>Как пользоваться онлайн-кубиком</h3>
<ol>
<li>Откройте страницу и нажмите <strong>Бросить</strong>. Трёхмерный кубик подлетает, несколько раз отскакивает от поверхности и останавливается выигрышной гранью вверх.</li>
<li>Выпавшее число также крупно отображается под сценой и сохраняется в списке <strong>Последние результаты</strong>.</li>
<li>Нажмите <strong>Пропустить / Показать сразу</strong> во время броска или включите опцию <strong>Без анимации</strong> в настройках для мгновенного ответа.</li>
</ol>
<h3>Почему виртуальный кубик точнее обычного</h3>
<p>У пластиковых кубиков нередко бывают микропустоты, скруглённые края или смещение центра тяжести из-за высверленных точек. Онлайн-кубик Randomly использует криптографический генератор браузера: каждая из шести граней (от 1 до 6) выпадает с точной вероятностью 1/6 (около 16,67 %) при каждом броске, независимо от предыдущих результатов. Отлично подходит для настольных игр, уроков вероятности и быстрых споров.</p>""",
        "coin-flip": """
<h3>Как подбросить 3D-монетку онлайн</h3>
<ol>
<li>Заранее договоритесь, какой вариант означает <strong>Орёл</strong>, а какой — <strong>Решка</strong>.</li>
<li>Нажмите <strong>Подбросить</strong>: золотая 3D-монета взлетит, закрутится и упадёт на стол.</li>
<li>Просматривайте историю бросков в разделе <strong>Последние результаты</strong> или включите <strong>Без анимации</strong> для быстрых серий.</li>
</ol>
<h3>Честные 50 / 50 и миф о затянувшихся сериях</h3>
<p>Результат каждого броска выбирается криптографическим генератором браузера до начала вращения монеты. Даже если Орёл выпал пять раз подряд, при следующем броске вероятность Орла и Решки остаётся ровно по 50 % — у монеты нет памяти.</p>""",
        "cup-shuffle": """
<h3>Как играть в стаканчики с числами</h3>
<ol>
<li>Выберите количество стаканчиков — от <strong>2 до 10</strong> — в выпадающем списке настроек.</li>
<li>Используйте <strong>Быстрый выбор</strong> (числа от 1 до N) или <strong>Свои числа</strong>, чтобы вписать собственное значение под каждый стаканчик.</li>
<li>Нажмите <strong>Перемешать</strong>: стаканчики накроют числа и стремительно поменяются местами.</li>
<li>Нажмите на любой стаканчик, чтобы поднять его и узнать своё число. Опция <strong>Без повторов</strong> убирает уже выбранный стаканчик перед следующим раундом.</li>
</ol>
<h3>Почему стаканчик невозможно отследить глазами</h3>
<p>Когда стаканчики останавливаются, числа под ними тайно перераспределяются по криптографическому алгоритму Фишера — Йейтса. Поэтому следить за стаканчиком бесполезно: под каждым из них с абсолютно равной вероятностью может оказаться любое число.</p>""",
    },
    "ja": {
        "about": """
<h3>Randomly（ランダムリー）を作った理由</h3>
<p>単に数字だけを表示するサイトは数多くありますが、私たちは「数学的に完全に公平であること」「スマートフォンでもパソコンでも軽快に動くこと」「みんなで画面を見たときにワクワクすること」を兼ね備えた無料の乱数ジェネレーターを作りたいと考えました。ゲームの順番決めや授業での指名、抽選会、日常のちょっとした選択まで、Randomlyは暗号学的に安全な乱数生成と5つの演出（ルーレット、ミステリークレート、ナンバーマシン、カードドロー、雨雲）で楽しく公平に結果を発表します。</p>
<h3>公平性を保つ仕組み（Web Crypto APIと棄却サンプリング）</h3>
<p>すべての数値はお使いのブラウザ標準の暗号論的乱数生成器（<code>crypto.getRandomValues</code>）を使ってデバイス上で生成されます。さらに、乱数を指定範囲に当てはめる際に生じる「剰余バイアス（モジュロバイアス）」を防ぐため、棄却サンプリング（<em>rejection sampling</em>）を採用しています。これにより、最小値から最大値までのすべての整数が完全に同じ確率で選ばれます。また、当選番号はアニメーションが始まる前に確定しているため、演出によって結果が左右されることはありません。</p>
<h3>Randomlyで使えるツール一覧</h3>
<ul>
<li><strong><a href="/ja/">ランダム数字ジェネレーター：</a></strong> 1から1,000,000までの任意の範囲に対応。「重複なし」モードや結果履歴のコピー機能付き。</li>
<li><strong><a href="/ja/dice/">3Dサイコロ（ダイスローラー）：</a></strong> リアルな跳ね返りアニメーションで1〜6の目が正確に1/6ずつの確率で出る6面サイコロ。</li>
<li><strong><a href="/ja/coin-flip/">3Dコイントス：</a></strong> 表（Heads）と裏（Tails）が正確に50%ずつの確率で出る立体的な金貨スピン。</li>
<li><strong><a href="/ja/cup-shuffle/">ナンバーカップシャッフル：</a></strong> 2〜10個のカップの下に数字を隠して高速シャッフルし、1つを選んで開けるツール。</li>
<li><strong><a href="/ja/guide/">使い方ガイド</a>と<a href="/articles/">解説記事：</a></strong> 乱数の仕組みや確率の基礎、教育現場やゲームでの活用法を紹介。</li>
</ul>
<h3>プライバシー保護とサイト運営について</h3>
<p>入力した範囲や生成された数字はお使いの端末内でのみ処理され、外部サーバーへ送信・保存されることは一切ありません。言語・テーマ（ライト／ダーク）・音量の設定のみブラウザのローカルストレージに保存されます。サイトを無料で提供し続けるため、<a href="/ja/privacy/">プライバシーポリシー</a>に基づきGoogle AdSenseによる広告を表示する場合があります。ご意見や不具合のご報告は<a href="/contact/">お問い合わせページ</a>よりお寄せください。</p>""",
        "dice": """
<h3>オンライン3Dサイコロの使い方</h3>
<ol>
<li>ページを開いて<strong>「振る」</strong>ボタンを押します。3Dのサイコロが宙に投げられ、跳ね返って止まります。</li>
<li>サイコロの上面の目と、ステージ下の大きな数字で結果を確認できます。結果は<strong>「最近の結果」</strong>リストにも自動で記録されます。</li>
<li>演出を待たずにすぐ結果を見たいときは<strong>「スキップ / 今すぐ表示」</strong>を押すか、設定の<strong>「演出をスキップ」</strong>をオンにしてください。</li>
</ol>
<h3>物理的なサイコロよりも公平な理由</h3>
<p>プラスチック製のサイコロには、製造時のわずかな重心の偏りや角の摩耗、目のくぼみによる重量差が生じることがあります。Randomlyの3Dサイコロはブラウザの暗号論的乱数生成器（Web Crypto API）を使用しているため、1から6までのどの目も毎回正確に6分の1（約16.67%）の確率で出現します。ボードゲームでサイコロが見当たらないときや、算数・数学の確率実験、順番決めに最適です。</p>""",
        "coin-flip": """
<h3>3Dコイントスの使い方</h3>
<ol>
<li>コイントスを始める前に、<strong>表（Heads）</strong>と<strong>裏（Tails）</strong>がそれぞれ何を表すかを決めておきます。</li>
<li><strong>「投げる」</strong>ボタンを押すと、黄金の3Dコインが回転しながら跳ねて着地します。</li>
<li>過去の履歴は<strong>「最近の結果」</strong>で確認・コピーでき、設定で<strong>「演出をスキップ」</strong>を選べば即座に結果だけを表示できます。</li>
</ol>
<h3>毎回正確な50 / 50の確率と「ギャンブラーの誤謬」</h3>
<p>結果はコインが回転を始める前にブラウザの暗号論的乱数によって決定されます。何回か続けて「表」が出た後でも、次に「裏」が出やすくなることはありません。コインには記憶がないため、次の1回も表・裏ともにきっかり50%の確率です。</p>""",
        "cup-shuffle": """
<h3>ナンバーカップシャッフルの遊び方</h3>
<ol>
<li>設定のドロップダウンから<strong>カップの数（2〜10個）</strong>を選びます。</li>
<li><strong>「クイック選択」</strong>（1からNまでの連番）または<strong>「カスタム数字」</strong>（各カップに好きな整数を入力）を選びます。</li>
<li><strong>「シャッフル」</strong>を押すと、カップが数字を隠して超高速で入れ替わります。</li>
<li>止まったら好きなカップを1つタップして持ち上げ、数字を発表します。<strong>「重複なし」</strong>をオンにすると、選んだカップが次のラウンドから1つずつ減っていきます。</li>
</ol>
<h3>目で追っても絶対に分からない公平な仕組み</h3>
<p>カップの動きが止まった瞬間、内部では暗号論的乱数を用いたフィッシャー–イェーツのシャッフルによってカップの下の数字が秘密裏に再配置されます。そのため、動体視力やスローモーション撮影でカップを追跡しても有利にはならず、どのカップを選んでも完全に同じ確率で抽選が行われます。</p>""",
    },
    "hi": {
        "about": """
<h3>हमने Randomly क्यों बनाया</h3>
<p>इंटरनेट पर कई वेबसाइटें केवल एक साधारण संख्या दिखा देती हैं। हमने Randomly को इसलिए बनाया ताकि आपको एक ऐसा रैंडम नंबर जनरेटर मिले जो गणितीय रूप से पूरी तरह निष्पक्ष हो, मोबाइल और कंप्यूटर दोनों पर तेज़ी से चले, और समूह या कक्षा में उपयोग करने में मज़ेदार हो। चाहे खेल में पहली बारी तय करनी हो, कक्षा में किसी छात्र का नाम चुनना हो, लकी ड्रा निकालना हो या कोई त्वरित निर्णय लेना हो, Randomly सुरक्षित क्रिप्टोग्राफ़िक रैंडमनेस को पाँच आकर्षक एनिमेशन (व्हील, मिस्ट्री क्रेट, नंबर मशीन, कार्ड ड्रा और क्लाउड रेन) के साथ जोड़ता है।</p>
<h3>निष्पक्षता कैसे सुनिश्चित की जाती है</h3>
<p>सभी संख्याएँ आपके ब्राउज़र के Web Crypto API (<code>crypto.getRandomValues</code>) और <em>rejection sampling</em> विधि की मदद से सीधे आपके डिवाइस पर तैयार होती हैं। इससे मॉड्यूलो बायस समाप्त हो जाता है और आपके द्वारा चुनी गई न्यूनतम व अधिकतम सीमा के बीच की प्रत्येक पूर्ण संख्या के आने की संभावना बिल्कुल बराबर रहती है। एनिमेशन शुरू होने से पहले ही विजेता संख्या तय हो जाती है।</p>
<h3>Randomly पर उपलब्ध सभी टूल</h3>
<ul>
<li><strong><a href="/hi/">रैंडम नंबर जनरेटर:</a></strong> 1 से 1,000,000 तक की कोई भी रेंज, 'कोई दोहराव नहीं' विकल्प और हाल के परिणामों की सूची।</li>
<li><strong><a href="/hi/dice/">3D पासा रोलर (Dice Roller):</a></strong> यथार्थवादी उछाल के साथ छह पहलुओं वाला पासा जिसमें प्रत्येक अंक (1 से 6) की संभावना ठीक 1/6 है।</li>
<li><strong><a href="/hi/coin-flip/">3D सिक्का उछालें (Coin Flip):</a></strong> चित (Heads) या पट (Tails) के सटीक 50/50 निर्णय के लिए घूमता हुआ 3D सोने का सिक्का।</li>
<li><strong><a href="/hi/cup-shuffle/">नंबर कप शफल:</a></strong> 2 से 10 कपों के नीचे संख्याएँ छिपाएँ, उन्हें शफल करें और एक कप चुनें।</li>
<li><strong><a href="/hi/guide/">गाइड</a> और <a href="/articles/">लेख:</a></strong> प्रायिकता (probability), निष्पक्ष ड्रॉ और कक्षा की गतिविधियों पर सरल जानकारी।</li>
</ul>
<h3>गोपनीयता और मुफ़्त सेवा</h3>
<p>आपके द्वारा दर्ज की गई रेंज और निकाली गई संख्याएँ आपके डिवाइस पर ही रहती हैं और कभी किसी सर्वर पर नहीं भेजी जातीं। केवल आपकी भाषा, थीम और ध्वनि की पसंद ब्राउज़र के लोकल स्टोरेज में सहेजी जाती है। साइट को मुफ़्त रखने के लिए हमारी <a href="/hi/privacy/">गोपनीयता नीति</a> के अनुसार Google AdSense विज्ञापन दिखाए जा सकते हैं। किसी भी सुझाव के लिए <a href="/contact/">संपर्क पृष्ठ</a> का उपयोग करें।</p>""",
        "dice": """
<h3>ऑनलाइन पासा रोलर का उपयोग कैसे करें</h3>
<ol>
<li>पृष्ठ खोलें और <strong>रोल करें</strong> बटन दबाएँ। 3D पासा हवा में उछलेगा, टकराएगा और परिणाम दिखाते हुए रुक जाएगा।</li>
<li>पासे के ऊपरी हिस्से और नीचे बड़े अक्षरों में अपना परिणाम देखें। सभी रोल <strong>हाल के परिणाम</strong> सूची में भी जुड़ते जाते हैं।</li>
<li>तुरंत परिणाम देखने के लिए <strong>छोड़ें / अभी दिखाएँ</strong> दबाएँ या विकल्पों में <strong>एनिमेशन छोड़ें</strong> चुनें।</li>
</ol>
<h3>यह वर्चुअल पासा पूरी तरह निष्पक्ष क्यों है</h3>
<p>प्लास्टिक के साधारण पासे में घिसे हुए कोनों या बिंदुओं के कारण थोड़ा असंतुलन हो सकता है। यह ऑनलाइन पासा आपके ब्राउज़र के क्रिप्टोग्राफ़िक रैंडम स्रोत का उपयोग करता है, जिससे 1 से 6 तक प्रत्येक संख्या के आने की संभावना हर बार ठीक 1/6 (लगभग 16.67%) रहती है। लूडो व बोर्ड गेम, गणित की कक्षा और त्वरित फैसलों के लिए यह बेहद उपयोगी है।</p>""",
        "coin-flip": """
<h3>3D सिक्का उछालने वाले टूल का उपयोग कैसे करें</h3>
<ol>
<li>सिक्का उछालने से पहले तय कर लें कि <strong>चित (Heads)</strong> और <strong>पट (Tails)</strong> किस विकल्प के लिए हैं।</li>
<li><strong>उछालें</strong> पर टैप करें और सोने के 3D सिक्के को घूमकर गिरते हुए देखें।</li>
<li>अपने पिछले परिणाम <strong>हाल के परिणाम</strong> में देखें या तुरंत उत्तर के लिए <strong>एनिमेशन छोड़ें</strong> चालू करें।</li>
</ol>
<h3>हर बार सटीक 50 / 50 संभावना</h3>
<p>प्रत्येक उछाल का परिणाम सिक्के के घूमने से पहले ही ब्राउज़र के सुरक्षित क्रिप्टोग्राफ़िक स्रोत द्वारा तय किया जाता है। यदि लगातार कई बार चित आ भी जाए, तब भी अगली बार चित या पट आने की संभावना ठीक 50% ही रहती है।</p>""",
        "cup-shuffle": """
<h3>नंबर कप शफल कैसे खेलें</h3>
<ol>
<li>सेटिंग्स में जाकर <strong>2 से 10 कप</strong> चुनें।</li>
<li>1 से N तक की संख्याओं के लिए <strong>त्वरित चयन</strong> चुनें, या अपनी मनपसंद संख्याएँ लिखने के लिए <strong>कस्टम संख्याएँ</strong> चुनें।</li>
<li><strong>शफल करें</strong> दबाएँ: कप संख्याओं को ढक लेंगे और तेज़ी से अपनी जगह बदलेंगे।</li>
<li>जब कप रुक जाएँ, तो अपनी संख्या जानने के लिए किसी एक कप पर टैप करें। प्रत्येक चुने गए कप को अगले राउंड से हटाने के लिए <strong>कोई दोहराव नहीं</strong> विकल्प चालू करें।</li>
</ol>
<h3>आँखों से ट्रैक करना असंभव और पूरी तरह निष्पक्ष</h3>
<p>जैसे ही कप रुकते हैं, उनके नीचे की संख्याएँ क्रिप्टोग्राफ़िक फ़िशर-येट्स एल्गोरिदम द्वारा फिर से बांट दी जाती हैं। इसलिए किसी कप पर नज़र रखकर कोई भी अनुमान नहीं लगा सकता और हर कप में किसी भी संख्या के होने की संभावना बराबर होती है।</p>""",
    },
    "ar": {
        "about": """
<h3>لماذا صممنا موقع Randomly</h3>
<p>تكتفي الكثير من المواقع بإظهار رقم عشوائي مجرد دون أي توضيح. صممنا Randomly ليكون أداة مجانية تجمع بين العدالة الرياضية التامة، والسرعة العالية على الهواتف والحواسيب، والتجربة البصرية الممتعة عند الاستخدام الجماعي. سواء كنت معلماً يختار طالباً في الفصل، أو لاعباً يحدد من يبدأ الدور، أو منظماً لسحب ودي، يجمع الموقع بين التوليد العشوائي المشفر وخمسة عروض كشف مميزة: العجلة الدوارة، الصندوق الغامض، آلة الأرقام، سحب البطاقة، ومطر الغيوم.</p>
<h3>كيف نضمن نزاهة وعدالة النتائج</h3>
<p>تُولَّد جميع الأرقام مباشرة داخل متصفحك عبر واجهة Web Crypto API (<code>crypto.getRandomValues</code>) مع تطبيق خوارزمية أخذ العينات بالرفض (<em>Rejection Sampling</em>). هذا الأسلوب يلغي انحياز باقي القسمة تماماً، ما يضمن أن كل رقم صحيح بين الحد الأدنى والحد الأعلى يملك نفس الاحتمال بالضبط. كما يُحسم الرقم الفائز قبل بدء الحركة البصرية، بحيث تقتصر وظيفة الرسوم المتحركة على كشف النتيجة فقط.</p>
<h3>الأدوات المتوفرة على Randomly</h3>
<ul>
<li><strong><a href="/ar/">مولد الأرقام العشوائية:</a></strong> أي نطاق من 1 إلى 1,000,000 مع خيار «بدون تكرار» وسجل للنتائج الأخيرة قابل للنسخ.</li>
<li><strong><a href="/ar/dice/">رامي النرد ثلاثي الأبعاد:</a></strong> نرد سداسي الأوجه بفيزياء ارتداد واقعية واحتمال متساوٍ قدره 1/6 لكل وجه.</li>
<li><strong><a href="/ar/coin-flip/">رمي العملة ثلاثية الأبعاد:</a></strong> عملة ذهبية دوارة لقرارات 50/50 العادلة بين الوجه والكتابة.</li>
<li><strong><a href="/ar/cup-shuffle/">خلط أكواب الأرقام:</a></strong> أخفِ الأرقام تحت 2 إلى 10 أكواب، واخلطها بسرعة ثم اختر كوباً لكشف رقمك.</li>
<li><strong><a href="/ar/guide/">الدليل الشامل</a> و<a href="/articles/">المقالات التعليمية:</a></strong> شروحات مبسطة للاحتمالات والعشوائية وأفكار الأنشطة الصفية.</li>
</ul>
<h3>الخصوصية وتمويل الموقع</h3>
<p>تُعالَج النطاقات والأرقام التي تولدها على جهازك فقط ولا تُرسل إلى خوادمنا أبداً. يحتفظ المتصفح فقط بتفضيلات العرض (اللغة، الوضع الفاتح أو الداكن، والصوت) في التخزين المحلي. لإبقاء الموقع مجانياً للجميع، قد نعرض إعلانات عبر Google AdSense وفقاً لما هو موضح في <a href="/ar/privacy/">سياسة الخصوصية</a>. يسعدنا استقبال ملاحظاتك عبر <a href="/contact/">صفحة الاتصال</a>.</p>""",
        "dice": """
<h3>كيفية استخدام رامي النرد أونلاين</h3>
<ol>
<li>افتح الصفحة واضغط على <strong>ارمِ</strong>. سيُقذف النرد ثلاثي الأبعاد في الهواء ويرتد قبل أن يستقر معلناً النتيجة على وجهه العلوي.</li>
<li>يظهر الرقم أيضاً بخط كبير أسفل المنصة ويُحفظ تلقائياً في قائمة <strong>النتائج الأخيرة</strong>.</li>
<li>اضغط على <strong>تخطي / إظهار الآن</strong> أثناء الرمي أو فعّل خيار <strong>تخطي الحركة</strong> للحصول على نتائج فورية.</li>
</ol>
<h3>لماذا يُعد هذا النرد الرقمي أكثر عدلاً من النرد التقليدي</h3>
<p>قد يتأثر النرد البلاستيكي العادي بتآكل الحواف أو تفاوت الوزن الناتج عن حفر النقاط. أما النرد الرقمي هنا فيعتمد على المصدر العشوائي المشفر في متصفحك، ما يمنح كل وجه من الأوجه الستة (1 إلى 6) احتمالاً دقيقاً يبلغ 1 من 6 (نحو 16.67%) في كل رمية، دون أي تأثر بالرميات السابقة.</p>""",
        "coin-flip": """
<h3>كيفية استخدام أداة رمي العملة ثلاثية الأبعاد</h3>
<ol>
<li>حدد قبل الرمي ما الذي يمثله <strong>الوجه (Heads)</strong> وما الذي تمثله <strong>الكتابة (Tails)</strong>.</li>
<li>اضغط على <strong>ارمِ</strong> لمشاهدة العملة الذهبية وهي تدور في الهواء وتهبط على الطاولة.</li>
<li>راجع سجل رمياتك في قسم <strong>النتائج الأخيرة</strong> أو فعّل <strong>تخطي الحركة</strong> للقرارات السريعة.</li>
</ol>
<h3>احتمال 50 / 50 دقيق في كل رمية</h3>
<p>يُحسم الوجه الفائز بواسطة المولد العشوائي المشفر في المتصفح قبل بدء دوران العملة. حتى لو ظهر نفس الوجه عدة مرات متتالية، تظل فرصة الرمية التالية 50% بالضبط لكل جانب لأن العملة لا تملك ذاكرة.</p>""",
        "cup-shuffle": """
<h3>كيفية لعب خلط أكواب الأرقام</h3>
<ol>
<li>اختر عدد الأكواب من <strong>2 إلى 10</strong> من القائمة المنسدلة في الإعدادات.</li>
<li>استخدم <strong>الاختيار السريع</strong> (الأرقام من 1 إلى N) أو <strong>أرقام مخصصة</strong> لإدخال قيمة خاصة تحت كل كوب.</li>
<li>اضغط على <strong>اخلط</strong>: ستغطي الأكواب الأرقام وتتبادل مواقعها بسرعة فائقة.</li>
<li>انقر على أي كوب لرفعه وكشف رقمك، وفعّل خيار <strong>بدون تكرار</strong> إذا أردت استبعاد كل كوب يتم اختياره في الجولات التالية.</li>
</ol>
<h3>استحالة التتبع بالعين وعدالة كاملة</h3>
<p>عند توقف الأكواب عن الحركة، يُعاد توزيع الأرقام تحتها سراً باستخدام خوارزمية فيشر–ييتس المعتمدة على التشفير. لذلك لا يمنح تتبع الكوب بالعين أو بالتصوير البطيء أي أفضلية، ويحمل كل كوب نفس الاحتمال تماماً.</p>""",
    },
}

CSS_V98 = """<style id="adsense98">/* v98: Top navigation bar + Cookie consent banner for AdSense compliance */
.topnav{display:flex;align-items:center;gap:6px;overflow-x:auto;scrollbar-width:none;-ms-overflow-style:none;padding:4px 0 12px;margin:-6px 0 6px;border-bottom:1px solid var(--line)}
.topnav::-webkit-scrollbar{display:none}
.topnav a{flex:none;display:inline-flex;align-items:center;min-height:36px;padding:0 12px;border-radius:999px;font-size:.86rem;font-weight:700;color:var(--mute);text-decoration:none;background:transparent;border:1px solid transparent;transition:color .15s,background .15s,border-color .15s;white-space:nowrap}
.topnav a:hover{color:var(--brand);background:var(--field)}
.topnav a[aria-current="page"]{color:var(--ink);background:var(--field);border-color:var(--line)}
@media (hover:none),(max-width:820px){.topnav a{min-height:40px;padding:0 13px}}
.ck-bar{position:fixed;left:16px;right:16px;bottom:16px;z-index:990;max-width:780px;margin:0 auto;padding:14px 18px;border-radius:18px;background:var(--card);border:1px solid var(--line);box-shadow:var(--shadow),0 14px 40px rgba(0,0,0,.28);display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px 18px;font-size:.88rem;line-height:1.45;color:var(--mute)}
.ck-bar[hidden]{display:none!important}
.ck-bar p{margin:0;flex:1 1 320px}
.ck-bar a{color:var(--ink);font-weight:700;text-decoration:underline}
.ck-acts{display:flex;gap:8px;flex-wrap:wrap;flex:none}
.ck-btn{min-height:38px;padding:0 16px;border-radius:999px;font:inherit;font-size:.85rem;font-weight:700;cursor:pointer;border:1px solid var(--line);background:var(--field);color:var(--ink);transition:transform .15s,border-color .15s}
.ck-btn.pri{background:linear-gradient(135deg,var(--brand),var(--brand2));color:#fff;border-color:transparent}
.ck-btn:hover{border-color:var(--brand)}
@media(max-width:560px){.ck-bar{left:10px;right:10px;bottom:10px;padding:12px 14px}.ck-acts{width:100%}.ck-btn{flex:1 1 auto;text-align:center;min-height:42px}}
</style>"""

FEATURED_ARTICLES = [
    ("true-random-vs-pseudo-random", "True Random vs. Pseudo-Random: What Is the Difference?"),
    ("how-random-number-generators-work", "How Random Number Generators Work in Your Browser"),
    ("pick-a-fair-winner-for-a-giveaway", "How to Pick a Fair Winner for a Giveaway or Raffle"),
    ("random-number-ideas-for-teachers", "10 Ways Teachers Use a Random Number Generator in the Classroom"),
    ("dice-probability-explained", "Dice Probability Explained: Odds for One, Two and Three Dice"),
    ("coin-flip-odds-and-myths", "Coin Flip Odds: Fairness, Streaks and the Gambler's Fallacy"),
]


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


def build_topnav(lang, kind):
    tr = UI_I18N.get(lang, UI_I18N["en"])
    pfx = "" if lang == "en" else "/" + lang
    home_href = "/" if lang == "en" else f"/{lang}/"
    links = [
        ("home", home_href, tr["home"]),
        ("dice", f"{pfx}/dice/", tr["dice"]),
        ("coin-flip", f"{pfx}/coin-flip/", tr["coin"]),
        ("cup-shuffle", f"{pfx}/cup-shuffle/", tr["cups"]),
        ("guide", f"{pfx}/guide/", tr["guide"]),
        ("articles", "/articles/", tr["articles"]),
        ("about", f"{pfx}/about/", tr["about"]),
        ("contact", "/contact/", tr["contact"]),
    ]
    items = []
    for k, href, label in links:
        cur = ' aria-current="page"' if k == kind else ""
        items.append(f'<a href="{href}"{cur}>{label}</a>')
    return f'<nav class="topnav" aria-label="{tr["nav_aria"]}">' + "".join(items) + "</nav>"


def build_cookie_banner(lang):
    tr = UI_I18N.get(lang, UI_I18N["en"])
    pfx = "" if lang == "en" else "/" + lang
    priv_href = f"{pfx}/privacy/"
    return (
        f'<div class="ck-bar" id="cookie-banner" role="region" aria-label="{tr["cookie_link"]}" hidden>'
        f'<p>{tr["ck_text"]} <a href="{priv_href}">{tr["ck_priv"]}</a>.</p>'
        f'<div class="ck-acts">'
        f'<button type="button" class="ck-btn" id="ck-ess">{tr["ck_ess"]}</button>'
        f'<button type="button" class="ck-btn pri" id="ck-acc">{tr["ck_accept"]}</button>'
        f'</div></div>'
        f'<script id="ck-js">(function(){{'
        f'var b=document.getElementById("cookie-banner"),a=document.getElementById("ck-acc"),e=document.getElementById("ck-ess"),o=document.getElementById("ck-open");'
        f'if(!b)return;'
        f'function set(v){{try{{localStorage.setItem("randomly-consent",v)}}catch(x){{}}b.hidden=true}}'
        f'var c=null;try{{c=localStorage.getItem("randomly-consent")}}catch(x){{}}'
        f'if(!c)b.hidden=false;'
        f'if(a)a.addEventListener("click",function(){{set("all")}});'
        f'if(e)e.addEventListener("click",function(){{set("essential")}});'
        f'if(o)o.addEventListener("click",function(ev){{ev.preventDefault();b.hidden=false}});'
        f'}})();</script>'
    )


def patch_home_page(s, lang):
    # 1. Sync D["desc"] inside window.RL so apply() doesn't overwrite v95 meta descriptions
    s = re.sub(
        r'"desc":\[[^\]]+\]',
        lambda m: '"desc":' + json.dumps(V95_DESC, ensure_ascii=False),
        s,
        count=1,
    )
    # 2. Make brand logo on home page a link like subpages
    home_href = "/" if lang == "en" else f"/{lang}/"
    s = s.replace(
        '<header><div class="brand"><span class="logo">Randomly</span></div>',
        f'<header><a class="brand" href="{home_href}"><span class="logo">Randomly</span></a>',
        1,
    )
    # 3. Open the 6 range guide <details class="sec"> blocks and the first 5 FAQ <details> items
    #    so Google AdSense crawler sees all educational copy immediately without clicking
    s = s.replace('<details class="sec"><summary>', '<details class="sec" open><summary>')
    for qk in ("q1", "q7", "q8", "q6", "q4"):
        s = s.replace(f'<details><summary data-tr="{qk}">', f'<details open><summary data-tr="{qk}">')
    # 4. Add translated "Articles and guides" block to localized home pages (English already has id="art-h")
    if 'id="art-h"' not in s:
        tr = UI_I18N.get(lang, UI_I18N["en"])
        li = "".join(f'<li><a href="/articles/{slug}/">{title}</a></li>' for slug, title in FEATURED_ARTICLES)
        block = (
            '<section class="card" aria-labelledby="art-h" style="margin-top:18px">\n'
            f'<h2 id="art-h">{tr["art_h"]}</h2>\n'
            f'<p>{tr["art_p"]}</p>\n'
            f'<ul style="margin:8px 0 0;padding-left:1.2rem;line-height:1.7">{li}</ul>\n'
            f'<p style="margin-top:10px"><a href="/articles/">{tr["art_all"]}</a></p>\n</section>\n\n'
        )
        marker = '<section class="card fbcta"'
        if marker in s:
            s = s.replace(marker, block + marker, 1)
    return s


def patch_english_inaccuracies(s, kind):
    if kind == "about":
        s = s.replace(
            "realistic 3D dice that tumble and land, with several dice types.",
            "a realistic 3D six-sided die that tumbles, bounces and lands flat.",
        )
        s = s.replace(
            "a spinning 3D coin with a fair 50/50 result and running totals.",
            "a spinning 3D gold coin with a fair 50/50 Heads or Tails result and recent-draws history.",
        )
    elif kind == "coin-flip":
        s = s.replace(
            "Read the result on the coin and in the result card. The tiles keep a running count of <strong>Heads</strong>, <strong>Tails</strong> and total <strong>Flips</strong>.",
            "Read the result on the coin and in large type in the result card.",
        )
        s = s.replace(
            "Use <strong>Reset</strong> in Options to set the counters back to zero, and <strong>Recent draws</strong> to review your latest flips.",
            "Use <strong>Recent draws</strong> to review, copy or clear your latest flips, and toggle <strong>Sound</strong> in Options.",
        )
        s = s.replace(
            "For several coins, flip repeatedly and keep count with the Heads and Tails tiles.",
            "For several coins, flip repeatedly and track your results in the <strong>Recent draws</strong> list.",
        )
    elif kind == "cup-shuffle":
        s = s.replace(
            "<li>Press <strong>Hide numbers under cups</strong>. The numbers are shown under the cups first, so you can see what is in play.</li>",
            "<li>The cups start lifted so you can see the numbers in play under each cup (in Custom Numbers mode, they update live as you type).</li>",
        )
        s = s.replace(
            "<li>Use <strong>Shuffle Again</strong> or <strong>Play Again</strong> to start another round.</li>",
            "<li>Press <strong>Shuffle Again</strong> to start another round.</li>",
        )
    return s


def patch_localized_depth(s, lang, kind):
    if lang == "en" or lang not in LOCAL_EXTRA:
        return s
    extra_html = LOCAL_EXTRA[lang].get(kind)
    if not extra_html or 'data-adsense-extra="1"' in s:
        return s
    if kind == "about":
        # Append inside the existing <div class="modal-body">...</div> of the about article
        s = re.sub(
            r'(<article class="card doc">.*?)(</div>\s*</article>)',
            lambda m: m.group(1) + '\n<div data-adsense-extra="1">' + extra_html.strip() + "</div>\n" + m.group(2),
            s,
            count=1,
            flags=re.S,
        )
    elif kind in ("dice", "coin-flip", "cup-shuffle"):
        card = f'\n<article class="card doc" data-adsense-extra="1"><div class="modal-body">\n{extra_html.strip()}\n</div></article>'
        s = re.sub(
            r'(<article class="card doc"><div class="modal-body">.*?</div></article>)',
            lambda m: m.group(1) + card,
            s,
            count=1,
            flags=re.S,
        )
    return s


def patch_adsense_tag(s, kind):
    # Remove existing inline adsbygoogle script tag (which was placed between <style> tags)
    s = re.sub(
        r'<script async src="https://pagead2\.googlesyndication\.com/pagead/js/adsbygoogle\.js\?client=ca-pub-2141350926310990"\s*crossorigin="anonymous"></script>\n?',
        "",
        s,
    )
    s = re.sub(r'<meta name="google-adsense-account" content="[^"]*">\n?', "", s)
    # Only include AdSense script on content/tool/guide/article pages (NOT on pure legal/contact pages: privacy, terms, contact)
    if kind not in ("privacy", "terms", "contact"):
        s = s.replace("</title>\n", "</title>\n" + ADSENSE_SCRIPT + "\n", 1)
    return s


def main():
    files = sorted(SITE.rglob("index.html"))
    patched = skipped = 0
    for f in files:
        rel = f.relative_to(SITE).as_posix()
        s = f.read_text(encoding="utf-8")
        if 'id="adsense98"' in s:
            skipped += 1
            continue
        lang, kind = detect_lang_and_kind(rel)

        if kind == "home":
            s = patch_home_page(s, lang)
        if lang == "en":
            s = patch_english_inaccuracies(s, kind)
        else:
            s = patch_localized_depth(s, lang, kind)

        # Clean AdSense tag placement (and remove from legal/contact pages)
        s = patch_adsense_tag(s, kind)

        # Add CSS_V98 right after perf97
        anchor = 'id="perf97"'
        if anchor not in s:
            sys.exit(f"Run patch_v97.py first on {rel}")
        idx = s.index("</style>", s.index(anchor)) + len("</style>")
        s = s[:idx] + "\n" + CSS_V98 + s[idx:]

        # Add <nav class="topnav"> right after </header>
        topnav_html = build_topnav(lang, kind)
        s = s.replace("</header>", "</header>\n" + topnav_html, 1)

        # Add Cookie settings link in footer under Legal column
        tr = UI_I18N.get(lang, UI_I18N["en"])
        s = re.sub(
            r'(<a href="/(?:[a-z]+/)?privacy/"[^>]*>[^<]*</a>)',
            lambda m: m.group(1) + f'\n<a href="#" id="ck-open" role="button">{tr["cookie_link"]}</a>',
            s,
            count=1,
        )

        # Add Cookie Consent Banner before </body>
        s = s.replace("</body>", build_cookie_banner(lang) + "\n</body>", 1)

        f.write_text(s, encoding="utf-8")
        patched += 1

    # Write site/ads.txt and site/robots.txt
    (SITE / "ads.txt").write_text("google.com, pub-2141350926310990, DIRECT, f08c47fec0942fa0\n", encoding="utf-8")
    (SITE / "robots.txt").write_text(
        "User-agent: Mediapartners-Google\nAllow: /\n\nUser-agent: *\nAllow: /\n\nSitemap: https://randomlynumber.com/sitemap.xml\n",
        encoding="utf-8",
    )
    print(f"v98 done: {patched} pages patched, {skipped} skipped, plus site/ads.txt and site/robots.txt created.")


if __name__ == "__main__":
    main()
