randomlynumber.com - one page per language, plus separate About / Guide / Privacy / Terms pages
================================================================================================

site/    UPLOAD the contents of this folder to your GitHub repo root (not the "site" folder itself).
         - index.html and sitemap.xml replace the current ones
         - NEW folders: about, guide, privacy, terms  (English pages), plus es pt id ar
         - fr ru ja fil hi de es pt id ar each also contain about, guide, privacy, terms
         (es = Spanish, pt = Brazilian Portuguese, id = Indonesian, ar = Arabic, right-to-left)
         Your favicon, icons, og-image.png, manifest, CNAME, ads.txt and robots.txt stay where they are.

         Page addresses, e.g.:  /terms/   /de/terms/   /ja/privacy/   /fr/about/   /hi/guide/

tools/   KEEP LOCAL (don't upload).
         template.html   = the home page (edit this for changes to the main page)
         pages_text.py   = Terms text in 7 languages + page descriptions
         build_pages.py  = builds the About / Guide / Privacy / Terms pages
         build.py        = run  python3 tools/build.py  to rebuild everything in site/

Contact stays a popup on every page.

Test locally with a server (file:// won't work because links start with "/"):
         cd site && python3 -m http.server 8000   ->  http://localhost:8000

SEO copy (v7):
         seo_a.py / seo_b.py / seo_c.py = homepage intro, FAQ (16 questions), range cards, Guide page text in all 11 languages
         seo_apply.py = one-time script that merged that copy into template.html (already run, safe to re-run)
         The FAQ shows 5 questions; "Show All FAQs" reveals the rest and collapses them again.
         To change FAQ / guide wording later, edit the dictionary D inside template.html (keys q1-q16, a1-a16,
         faq_all, faq_less, about_p, about_p2, guide_b), then run  python3 tools/build.py

v9 - keyword pass (tools/seo_d.py, already run): new copy in intro, use-case line, range cards 1-10, 1-50, 1-10,000 and FAQ q17-q18 (inside "Show All FAQs"), in all 11 languages.

v11 - wheel redesign; mobile header + long-word overflow fixes; wheel now stops on a wedge centre.

v8 - collapsible sections:
         Every info section on the home page (About, How to Generate a Random Number, Uses, the three range
         cards and the FAQ) is now a click-to-expand / click-to-collapse block, in all 11 languages.
         All start collapsed. To make one start open, add the word  open  to its <details class="sec"> tag in tools/template.html, then run  python3 tools/build.py

v12 - "Help shape Randomly" box: now uses the primary colour (--brand to --brand2, follows light/dark automatically)
         and a new original effect: a soft dot-grid that swells and ripples around the cursor (replaces the flowing
         liquid gradient). Edit the shader in tools/template.html (search for  var FS=[ ), then run  python3 tools/build.py

v13 - "More tools" section on the home page (2 cards, no categories) + new pages /dice/ and /coin-flip/ in all 11 languages
         (e.g. /de/dice/, /ar/coin-flip/), linked from the footer and added to sitemap.xml (77 URLs).
         Texts + page builder: tools/tools_text.py. To add a tool: add its slug to TOOLS, its texts to T and a body in tools_text.py,
         add a card in template.html, then run  python3 tools/build.py

v14 - "Number Cup Shuffle" tool (/cup-shuffle/ and /de/cup-shuffle/, /ar/cup-shuffle/ ... in all 11 languages).
         Pick 3 / 5 / 7 cups, Quick Pick (1..N) or Custom Numbers (one box per cup), numbers are hidden under the cups,
         Shuffle really swaps the cups (each number travels with its cup, swaps chosen with crypto random), pick a cup to
         lift it and reveal "Your Number". Shuffle Again / Play Again. Narrow phones show 5 and 7 cups in two rows.
         Texts, CSS and game code: tools/cup_text.py (imported by tools_text.py). Card + footer link are in tools/template.html.
         Sitemap is now 88 URLs. Upload the contents of site/ as before (new folder: cup-shuffle, plus <lang>/cup-shuffle).

v30 - the three tool pages (Dice Roller, Coin Flip, Number Cup Shuffle) now use the same layout and feel as the main number generator:
         hero -> result card (animated stage, big gradient result, big GO button, Skip / Reveal now, recent draws with copy)
         -> settings card (chip groups + Options: Skip animation, Sound) -> FAQ text.
         Dice: real 3D cubes that are tossed, tumble and bounce (pips on D6, numbers on other dice), shadows, flash/ring/sparks, sounds.
         Coin: 3D coin with a thick rim, tossed and spun, running Heads / Tails / Flips tiles, Reset chip in Options.
         Cups: settings (cups 3/5/7, Quick Pick / Custom numbers) rebuild the cups right away, one big SHUFFLE button, Skip.
         Sound uses the same on/off setting as the home page ("randomly-sound"). The animated background is also on these pages now.
         Code: tools/tool_ui.py (shared CSS, JS and markup). tools_text.py and build_pages.py call it. Run  python3 tools/build.py  as before.
         Upload the contents of site/ as usual (only the dice, coin-flip, cup-shuffle pages in all 11 languages, plus the legal pages
         which now also show the soft background, changed).

v31 - Coin Flip upgraded: thicker ridged 3D coin with metal faces, milled edge, live lighting + glint, real toss physics (arc, spin, two bounces, settle wobble), height-reactive shadow, clink sounds. Code: COIN_JS / coin CSS in tools/tool_ui.py. Only the coin-flip pages (all 11 languages) changed.

v32 - Dice Roller upgraded: every die type is now a true 3D solid (D4 tetrahedron, D6 cube with pips, D8 octahedron, D10 trapezohedron, D12 dodecahedron, D20 icosahedron), live lighting + glints per face, real tumble physics (arc, two-axis spin, bounces, settle wobble), shadows that follow the height, clack sounds. The rolled number is the face that really ends up facing you. Code: DICE_JS + dice CSS in tools/tool_ui.py. Includes the v31 coin.

v33 - Dice Roller simplified: the "how many dice" and "how many sides" settings are gone. It always rolls two standard six-sided dice (D6). Options (Skip animation, Sound) stay. Page texts and the home-page card were reworded in all 11 languages. To change the fixed dice later, edit N=2;S=6 in setup() inside DICE_JS in tools/tool_ui.py.

v34 - Cup Shuffle flow changed: the cups start lifted so you can see the number under each one (Custom mode updates live as you type). Press Shuffle and the cups cover the numbers, shuffle, then you pick one to reveal. Page hint, intro and FAQ text updated in all 11 languages.

v35 - Coin Flip and Dice Roller look upgraded; dice is now a single die.
         Coin: polished gold coin - bright raised rim with a milled beaded ring, recessed centre field, embossed star (Heads)
         and laurel wreath (Tails) with engraved labels, reeded gold edge, slightly thinner body. Code: coin CSS + faces() in tools/tool_ui.py.
         Dice: one ivory die with bevelled edges, rounded face corners, dark recessed pips and a red 1 (like a real die). Bigger on screen.
         Texts (home card, page description, intro, FAQ) reworded from "two dice" to "a die" in all 11 languages (tools/tools_text.py).
         Only the dice and coin-flip pages (all languages) and the home page "Dice Roller" card text changed.

v36 - Dice look reverted to the v34 purple-gradient cube (still a single die). Coin now lands facing straight at the viewer: the tilt, sideways sway and drift are gone, it just flips vertically and settles flat. Code: tools/tool_ui.py.

v37 - Cup Shuffle is now provably untrackable: the cups still swap visibly, but when they stop the numbers are secretly re-dealt at random (crypto random, Fisher-Yates) under the cups, so following a cup cannot help. Every cup is equally likely to hide every number. Intro, FAQ answer 1 and the "ready" hint reworded in all 11 languages (tools/cup_text.py). Code: finish() in CUPS_JS, tools/tool_ui.py.

v38 - Cup Shuffle is now very fast: 24 / 36 / 48 swaps (3 / 5 / 7 cups) at about 45-28 ms each, so the cups are a blur and cannot be followed. Edit total and dur in shuffle() in CUPS_JS (tools/tool_ui.py).

v39 - Coin Flip: removed the Heads / Tails / Flips tally tiles, the Reset chip and the flip number under the result. FAQ q2/a2, page description and home card text reworded in all 11 languages (tools/tools_text.py).

v40 - Coin Flip now spins sideways (around the vertical axis, like turning left/right) instead of end-over-end. Code: draw() in COIN_JS and .kf.t in tools/tool_ui.py.

v41 - Dice Roller: the rolled number is now on the TOP face of the die (not the face pointing at you), and the die leans further toward the viewer (54 deg instead of 22 deg) so the top face is clearly visible. Code: TILT / UP / restM() in DICE_JS in tools/tool_ui.py. To adjust the lean, change Rx(-54) (bigger = top more toward you). Only the dice pages (all 11 languages) changed.

v42 - Cup Shuffle: after you pick a cup and your number is revealed, the other cups now lift too and show their numbers in grey and faded (about 40% opacity), so you can see what was under each one. They cover again on the next Shuffle. Code: .cs-cup.ghost CSS and pickCup() in tools/tool_ui.py. Only the cup-shuffle pages (all 11 languages) changed.

v43 - Cup Shuffle: the grey numbers under the other cups now appear about 0.9 s after your number is revealed (was at the same moment). Change the 900 in pickCup() in tools/tool_ui.py to make it sooner or later (milliseconds).

v44 - "Help shape Randomly" box: new background style. The dot grid is replaced by soft, slowly flowing contour lines (like a topographic map) drawn over the same primary-colour gradient (--brand to --brand2, follows light/dark). The lines drift on their own and bend and ripple around the cursor / finger. Edit the shader in tools/template.html (search for  var FS=[ ): line density is  h*3.4,  line thickness is  lw,  speed is the T multipliers. Then run  python3 tools/build.py. Home pages (all 11 languages) changed.

v45 - "Help shape Randomly": the contour lines are now pure white and stronger (about 46% opacity at rest, more near the cursor). In the shader in tools/template.html, change .46 in the  col=mix(base,lc,ln*(.46+...  line to make them fainter or brighter.

v46 - "More tools" cards: the icon now plays a short animation when you hover (or keyboard-focus) a card. Dice icon hops and tumbles, coin icon flips twice, cup icon lifts and tilts then drops back. Disabled if the visitor prefers reduced motion. CSS: tcDice / tcCoin / tcCup keyframes in tools/template.html. Home pages (all 11 languages) changed.

v47 - "More tools" cards redesigned like the reference: each card is now vertical - a wide preview panel on top with a larger illustration, then the bold title, then the description. Three new original illustrations: a purple-gradient die with white pips, a gold coin with an embossed star, a lifted purple cup over a number 7. They use the site's primary colour (light/dark aware). Hover (or keyboard focus): the die hops and tumbles, the coin flips twice, the cup lifts and tilts while the 7 pops; the floor shadow reacts. Disabled for reduced motion. Code: .toolcard / .toolic / tcDice, tcCoin, tcCup keyframes and the three <svg> icons in tools/template.html. Home pages (all 11 languages) changed.

v54 - SEO pass from Google's SEO Starter Guide (tools/seo_e.py + tools/build_pages.py, rebuilt with build.py):
         - Dice, Coin Flip and Cup Shuffle: new descriptive titles + 120-170 character descriptions in all 11 languages
           (fixes the Filipino cup-shuffle title that duplicated the English one, and the very short ja descriptions)
         - Guide pages: longer descriptions in es fr fil hi pt ru
         - All sub-pages (About, Guide, Privacy, Terms and the 3 tools): BreadcrumbList structured data
         - 3 tool pages: WebApplication structured data
         - 3 tool pages: short "secure random generator" paragraph with a link to the Guide
         Edit the wording in tools/seo_e.py, then run  python3 tools/build.py


v55 - AdSense approval fixes (content + trust pages):
         NEW  site/articles/            Articles index + 11 original English articles (about 6,400 words in total), e.g.
                                        /articles/how-random-number-generators-work/  /articles/dice-probability-explained/
         NEW  site/contact/             real Contact page with a visible email address (the popup form still works everywhere)
         EDIT site/about/               About page expanded to about 850 words (English)
         EDIT home page                 the About, How-to, Uses and FAQ sections now start OPEN (they used to start collapsed, so
                                        most of the text was hidden); new "Articles and guides" block above the feedback box
         EDIT every page (11 languages) footer now has "Articles" and "Contact details" links
         sitemap.xml now lists 101 URLs (13 new)
         Texts live in tools/articles_text.py (articles) and tools/add_articles.py (About / Contact text + the page builder).
         IMPORTANT: rebuild with BOTH commands, in this order:
                python3 tools/build.py && python3 tools/add_articles.py
         (build.py alone would remove the new footer links, the About text and the home-page articles block.)
         Upload the contents of site/ as before. New folders: articles, contact. Changed: about, home page, sitemap.xml,
         and the footer of every language page.

v56 - tool pages:
         * "Help shape Randomly" box (same as the home page, translated) added to ALL tool pages in all 11 languages
           (/dice/ /coin-flip/ /cup-shuffle/ and /fr/dice/ ... /ar/cup-shuffle/ = 33 pages)
         * English Dice Roller, Coin Flip and Number Cup Shuffle pages: text grew from about 150-270 words to about 770-830 words
           (how to use, how the result is chosen, ideas, games, more questions, links to articles)
         Text is in tools/tools_extra_text.py. Rebuild with:  python3 tools/build.py && python3 tools/add_articles.py

v58 - NEW SOUND ENGINE for Dice Roller, Coin Flip and Number Cup Shuffle (all 11 languages; only those 33 pages changed).
         Same studio-style engine as the main page: compressor + room reverb, layered voices, stereo panning. Code: LIB / DICE_JS / COIN_JS / CUPS_JS in tools/tool_ui.py.
         Dice: toss flick, whoosh that rises and falls, sub swell, then ivory-on-wood impacts (thud + tock + click), settling ticks, deep drum + sparkle reveal.
         Coin: thumb "ting", fluttering spin whirr that drops in pitch, ringing metal clinks on every bounce, speeding-up spin-down rattle, golden bell shimmer reveal.
         Cups: cups slam down, tension riser through the whole shuffle, every swap slides + tocks panned to the cups' positions, thud + "pick one" bell, lift/rush/magic burst on reveal, soft chimes as the other cups show.
         Skip button cuts the sound cleanly. Same Sound on/off option as before.
         Rebuild: python3 tools/build.py  (note: the shipped v57 site had the add_articles.py step NOT applied to the home pages, so only run build.py and copy the 33 tool pages, or patch like this release did).

v59 - Dice Roller animation rebuilt (all 11 languages; only the /dice/ pages changed, e.g. /dice/ /de/dice/ /ar/dice/).
         * The die now flies in from the side, lands, bounces three times with shrinking height and skids to a stop (before it only hopped up and down in place).
         * Spin and sideways speed fade out smoothly instead of running at a constant speed and braking suddenly; each landing rocks the die slightly.
         * No more jump at the end (the die used to snap back to the centre when the result appeared); the shadow now stays on the floor under the die.
         * Taller stage so the throw is not clipped and the Skip / Reveal now button no longer sits on the die; the grey flash disc on reveal was removed (ring + sparks stay).
         * Impact sounds are now triggered at the real bounce moments.
         Code: roll() in DICE_JS and the dice CSS in tools/tool_ui.py. Tune: TF / B / TS (timings), PH (throw height), sw (side distance), SPIN (spin time).
         Rebuild with BOTH commands:  python3 tools/build.py && python3 tools/add_articles.py

v59b - Dice Roller: the die no longer flies in from the side. It is thrown straight up in the centre, lands, bounces three times and settles in the same spot (only a few pixels of random drift). Code: x0 in roll() in tools/tool_ui.py (raise rr(-12,12) for more sideways drift).

v61 - Settings moved between the animation and the main button, on the generator and on every tool page.
         * Generator: Minimum / Maximum, then ONE row with a "Reveal mode" dropdown (Wheel, Mystery Crate, Number Machine, Card Draw, Cloud Rain) + No repeats + Skip animation, then the REVEAL button. The separate settings card is gone.
         * The chosen reveal mode is remembered in the browser (localStorage key randomly-mode). The dropdown is greyed out while Skip animation is on and while a reveal is running.
         * Dice, Coin Flip and Cup Shuffle: their options (cups, numbers, Skip animation, Sound) now sit between the animation and the ROLL / FLIP / SHUFFLE button instead of in a separate card below.
         * On phones the dropdown is full width and the two chips sit under it in one row.
         Code: markup + CSS (.setbox, .orow, select.msel) in tools/template.html; tool pages use _box() in tools/tool_ui.py. The mode radios (input[name=mode]) no longer exist: mode() reads #modesel.
         Rebuild with BOTH commands:  python3 tools/build.py && python3 tools/add_articles.py

v62 - Settings box: "Reveal mode" dropdown is now on its own full-width row, No repeats + Skip animation share the row below it, and the Minimum / Maximum / Reveal mode labels (and the option labels on the tool pages) are aligned to the start (left; right in Arabic). CSS: .setbox / .orow in tools/template.html.

v63 - Reverted v62's layout: Reveal mode dropdown sits next to the options again (same row on desktop; stacked on phones). Kept the left-aligned labels. Added an "Options" text label above No repeats / Skip animation (uses the existing translated "opts" string). CSS: .orow / .optw in tools/template.html.

v64 - Settings box: Reveal mode dropdown and Options chips are now a 50/50 grid with the same 16px gap as Minimum / Maximum, so the columns line up with the two number inputs (stacked on phones). The two chips split their half evenly. CSS: .orow in tools/template.html.

v65 - Settings are now their own card UNDER the animation card (generator: Minimum / Maximum, Reveal mode, Options; Dice, Coin Flip and Cup Shuffle: their options). The animation card above now holds only the animation, the big result, the main button and Recent draws. No functional change. Code: <section class="card setcard"> in tools/template.html, _box() / _result() in tools/tool_ui.py.
         Rebuild with BOTH commands:  python3 tools/build.py && python3 tools/add_articles.py

v70 - Cup Shuffle text + SEO brought in line with the tool (it now offers 2 to 10 cups and a "No repeats" option; the old text said 3, 5, 7 or 10 cups).
         Changed (all 11 languages): meta / OG / Twitter / WebApplication description, page intro (now also explains No repeats), home-page "More tools" cup card.
         Only the 11 cup-shuffle pages and the 11 home pages changed. Rebuild: python3 tools/build.py
         (English long text in tools_extra_text.py and the articles block in add_articles.py were updated too, for when add_articles.py is run.)

v71 - Cup Shuffle: "Number of cups" is now a dropdown (2 to 10, default 3) instead of nine chips. Same style as the Reveal mode dropdown; it is locked while the cups shuffle.
         Code: select#cscount in card_ui() and rad() / lockSet() / the change listener in CUPS_JS, tools/tool_ui.py.
         All 11 cup-shuffle pages changed. The Dice and Coin Flip pages also changed slightly (the shared rad() / lockSet() helpers now handle dropdowns); their look and behaviour are the same.
         Rebuild: python3 tools/build.py

v72 - Cup Shuffle: the "Number of cups" dropdown now fills the full width of the settings card (same width as the chips and buttons below it). The 260px max-width was removed. Only the 11 cup-shuffle pages changed.

v73 - Cup Shuffle: removed the "Numbers under the cups: 1, 2, 3" line in Quick Pick mode. The "Enter a number for each cup." line still shows in Custom Numbers mode. Code: renderMode() in CUPS_JS, tools/tool_ui.py. Only the 11 cup-shuffle pages changed.

v74 - Home page: the subtitle under the title ("Free online random number picker. Pick a range and let chance choose.") is smaller on phones (0.9rem instead of 1.1rem, max width 600px). CSS: .hero p in tools/template.html. The CSS rule is shared, so every page was rebuilt, but only the home page has this subtitle.

v75 - SEO titles/descriptions rewritten in all 11 languages (home, Dice, Coin Flip, Cup Shuffle); every title now ends with | RandomlyNumber.
         Home: D["title"] / D["desc"] in tools/template.html. Tool pages: TITLE / DESC in tools/seo_e.py. Run  python3 tools/build.py  after editing.

v76 - Cup Shuffle, No repeats: the "Number of cups" dropdown and the "Number of cups: N" label now follow the cups left on the table (they used to stay on the starting count). After the last cup the next round restarts with the original count. Code: dropPicked(), setup() and the Go click handler in CUPS_JS, tools/tool_ui.py. Only the 11 cup-shuffle pages changed.

v77 - Wheel reveal: the wheel is now drawn for the chosen range (purple and white, same look) and always stops with the winning number under the pointer.
         1-12 every number large | 13-24 every number, smaller | 25-100 one segment per number, labels on every 2nd (up to 40) or 5th number | 101-1,000 120 fine segments + about 8-10 reference labels | above 1,000 180 fine segments, no labels.
         Winner segment is highlighted gold (up to 100 numbers); Skip / quick / reduced-motion also land on the winner. Random pick logic unchanged (the wheel is aimed at the already-picked number).
         Code: wheelDraw / wheelAim / wheelFinish before runWheel() in tools/template.html (CSS block "WHEEL v5"). Rebuild BOTH: python3 tools/build.py && python3 tools/add_articles.py

v78 - Wheel segments reworked (replaces the v77 table): 1-12 every number large on its own segment | 13-50 every number on its own segment, label size shrinks as the wheel fills (about 6.5 at 50) | above 50: 60 segments with about 8-10 reference labels at round numbers (also for huge ranges).
         Winner segment turns gold up to 50 numbers. Pointer lands on the picked number in every path (animation, Skip, quick, reduced motion). Code: wheelSegs / wheelDraw in tools/template.html. Rebuild BOTH: python3 tools/build.py && python3 tools/add_articles.py

v79 - Wheel spin feel: the wheel now bursts away at full speed (~3000 deg/s) and slows down more and more for about 5.8s, with 8-10 full turns, then crawls onto the winner. Pointer flicks over pegs as it slows; the peg-click sound uses the same curve.
         Tune it with WDUR (ms) and WEASE (cubic-bezier) next to wheelSegs() in tools/template.html; turns in wheelAim(). Rebuild BOTH: python3 tools/build.py && python3 tools/add_articles.py

v80 - Wheel spin is 1 second longer (WDUR 6800 ms, was 5800): the slow final crawl lasts longer for more suspense; one more pointer flick near the end. Sound follows automatically.

v81 - FULL SCREEN mode for the reveal animation (home page + Dice Roller, Coin Flip, Cup Shuffle; all 11 languages = 44 pages).
         * New button (expand icon) in the top corner of the animation. Click it, or press F, to fill the whole screen with the animation,
           the big result and the main button (REVEAL / ROLL / FLIP / SHUFFLE). Exit with the same button (now a "collapse" icon), Esc, or F.
         * Uses the browser's real full screen where available; on iPhone Safari (no element full screen) it falls back to a full-window overlay.
         * The animation grows to fit: wheel, crate, machine, card, dice and coin are scaled to the screen (portrait, landscape, desktop);
           the cups get bigger; Cloud Rain already fills the stage. Layout stays steady when the result appears (no jump).
         * Works with light/dark theme and Arabic (RTL: the button moves to the left corner). Button label is translated in all 11 languages.
         * The Skip / Reveal now button, sound and all reveal logic are unchanged. Settings and Recent draws are hidden while in full screen.
         Code: tools/fullscreen.py (CSS + JS + labels) and tools/add_fullscreen.py (adds them to every built page that has the animation card;
         safe to re-run). tools/tool_ui.py: cup size cap now follows window.FSK so the cups grow in full screen.
         Rebuild with ALL THREE, in this order:
                python3 tools/build.py && python3 tools/add_articles.py && python3 tools/add_fullscreen.py
         Tune sizes: the D table in fit() inside tools/fullscreen.py (design width/height per animation; smaller number = bigger animation).
         Upload the contents of site/ as usual. Changed: home page and the dice, coin-flip, cup-shuffle pages in all 11 languages.

v81b - full screen animation now truly fills the screen (it was too small on 1080p/large monitors): scale limit raised (up to 6x), per-animation sizes retuned, the cups stage is no longer capped at 640px wide so cups grow. Tune in the D table in fit() in tools/fullscreen.py.

v81c - full screen wheel (and the other animations) are now sharp: they are enlarged with CSS zoom, which redraws them at the big size, instead of stretching a small picture with transform: scale (that looked pixelated). Code: the "zoom:var(--fsk,1)" rule in tools/fullscreen.py.

v82 - Default range is now 1 to 50 (was 1 to 100): Minimum 1, Maximum 50 on the home page in all 11 languages, so the wheel opens with 50 numbered segments. Code: value="50" on input#max in tools/template.html (rebuilt pages patched too). Users can still type any range up to 1,000,000.

v83 - Default range is now 1 to 12 (was 1 to 50): the wheel opens with 12 large numbered segments. Code: value="12" on input#max in tools/template.html (rebuilt pages patched too).


v83: Dice and Coin Flip animations made longer and more dramatic (dice ~4s, coin ~3.3s; sounds re-timed). Edit COIN_JS / DICE_JS in tools/tool_ui.py.
         NOTE: don't re-run build.py to apply this - the shipped site/ pages carry later edits; the changes were patched straight into site/**/dice and site/**/coin-flip pages.

v89 - Dice Roller no longer lags on phones + Coin Flip is easier to find (all 11 languages).
         DICE (11 /dice/ pages):
         * The sound engine used to build a brand-new compressor + reverb bus every time a sound started: when ROLL was tapped, and again at the
           exact moment the number should appear. On phones that froze the screen for a moment (the "half-second lag"). It now builds ONE bus per
           AudioContext, warms it up on the first touch / key press, and makes the reverb tail with a cheaper loop. Code: sfxKit() / sfxBuild() / sfxWarm() in the dice script.
         * The reveal sound and the toss sound now start AFTER the frame is painted (after() helper), so the number and the throw show first.
         * The big result number used to fade in from invisible + blurred over ~0.5 s; on the dice page it now pops in at once (0.3 s, no blur). CSS: <style id="dice-fast">.
         * sparks() no longer resizes the effects canvas every time (fit() only resizes when the size changed).
         COIN FLIP placement:
         * Home page: small "Coin Flip" pill right under the subtitle (above the generator), Coin Flip is now the FIRST card in "More tools". CSS: <style id="coin-pill">.
         * Footer "Explore" on every page: Home, Coin Flip, Dice Roller, Number Cup Shuffle, then About, Guide, Articles.
         NOTE: like v83, these were patched straight into the site/ pages (patch script not included). Do NOT re-run build.py: it would undo them.
         The Coin Flip and Cup Shuffle pages share the same sound engine and were left untouched; the same sfxKit fix can be applied there if they feel slow.

v90 - "half-second lag before the number shows" fixed on ALL animations (home generator + Dice, Coin Flip, Cup Shuffle; 44 pages, all 11 languages).
         Causes found and fixed:
         * Sound engine (home + Coin Flip + Cup Shuffle; Dice got it in v89): one shared compressor/reverb bus per AudioContext instead of a new one per
           sound, warmed up on the first touch, cheaper reverb tail. Start / reveal sounds now fire right after the frame is painted (after() helper).
           Home: sfxKit() / BUS / sfxWarm(); tool pages: sfxKit() / sfxBuild() / sfxWarm().
         * Closing holds: the big number used to wait for the end of each animation's last pause. Removed on the home page: Wheel 650 ms, Number Machine 550 ms,
           Mystery Crate 450 ms, Card Draw 700 ms, Cloud Rain 700 ms (tails of runWheel / runMachine / runCrate / runCard / runRain in the home script; the Wheel hub light now
           switches off on a timer instead).
         * Cup Shuffle: the big number appeared 520 ms after the pick; now 220 ms (the reveal sound moved with it: d in cupPick()).
         * Dice: the die is already still while the result waited 1.0 s; TS 1.0 -> .5 in roll(). Coin: SET 1150 -> 800 in flip().
         * All pages: the big result number used to fade in from invisible + blurred over ~0.5 s; it now pops in at once (0.3 s). CSS: <style id="pop-fast">.
         Patched straight into the site/ pages again (patch script not included). Do NOT re-run build.py: it would undo v83 / v89 / v90.

v91 - Coin Flip placement from v89 REVERTED to the original (home-page pill removed, "More tools" cards back to Dice / Coin Flip / Cup Shuffle,
         footer "Explore" back to Home, About, Guide, Articles, Dice Roller, Coin Flip, Cup Shuffle). The lag fixes from v89 / v90 are kept.
         (Ignore the "COIN FLIP placement" bullets in the v89 note above.)

v92 - smoother animations on phones (all 101 pages; DPR cap on the 44 animation pages). Static analysis only (no device profiling), so check on a phone.
         * Background orbs (.bgfx .orb): were blurred 28-40px AND animated forever, so the GPU re-blurred three huge layers every frame under the
           reveal. Blur removed (their gradients already fade out) and the orbs + rising digits now PAUSE while a reveal runs (body:has(.stage.focus)).
         * Wheel: the blur on the spinning wheel (.wspin.blur) and the double glow filters on the 24 blinking bulbs are off on phones/tablets
           (the bulbs blink by repainting the wheel, and those filters made each repaint expensive). Bulbs get a cheap stroke glow instead.
         * Number reveals on phones: the animated blur / glow filters on the big result, the Card Draw number and the Cloud Rain number are off.
         * The reveal ring ("wave") and flash layers, and the stage shake, get will-change while they play.
         * Effect/rain canvases are capped to 1.5x pixel ratio on touch devices (was 2x).
         CSS: <style id="perf92">. Patched straight into the pages; do NOT re-run build.py.

v93 - lag fixes on ALL animations (home generator, Dice, Coin Flip, Cup Shuffle; all 11 languages). Script: tools/patch_v93.py (already run; safe to re-run).
         Measured on an emulated phone (Pixel 5, CPU slowed 6x), before -> after:
         * Dice: number shows 2.79 s -> 2.31 s after the tap (it now appears when the die lands, not after the last wobble). Coin: 3.14 s -> 2.72 s.
         * First tap no longer freezes (100-300 ms before): the sound engine is built while the page is idle after loading.
         * Skip no longer rebuilds the sound engine (it froze right at the reveal).
         * Home: the reveal sound used to rebuild a 3.4 s reverb on EVERY reveal; it is now built once. Rain sound buffers are made in advance.
         * Cup Shuffle: number 220 ms -> 120 ms after the pick. Recent-draws list is drawn after the number is painted.
         * CSS <style id="perf93">: vignette layer promoted (halves rendering cost on Dice), touch-action:manipulation.
         * Feedback-banner WebGL shader: ~30 fps and paused while a reveal runs.
         Patched straight into the pages again; do NOT re-run build.py. Layout was not changed.

v94 - mobile layout (tools/patch_v94.py, already run, safe to re-run; patched straight into the pages, do NOT re-run build.py).
         * Tap targets: header buttons (theme, sound, language), full-screen button, option chips, selects, FAQ toggle, footer links,
           "Back to the generator", "Back to top" and stand-alone links are at least 44 px (phones / touch screens only).
         * "Settings" button on top of the settings card on phones (max-width 560px): Dice / Coin / Cup start closed, Home starts open.
           It opens by itself on an error message (e.g. empty custom number). Desktop is unchanged.
         CSS: <style id="ux94">, JS: <script id="sc94">.

v95 - SEO: home page search description (meta / Open Graph / Twitter) rewritten to be about the number generator, in all 11 languages (tools/patch_v95.py, already run).
         Title and everything else unchanged. Patched straight into the pages; do NOT re-run build.py.

v96 - smoother reveal "wave" on phones (tools/patch_v96.py, already run, safe to re-run; patched straight into the pages, do NOT re-run build.py).
         All 44 animation pages (home + Dice, Coin Flip, Cup Shuffle, 11 languages). Checked in an emulated phone: the wave still plays, no script errors.
         Why it stuttered: at the moment of the reveal the flash, the wave ring, the sparks and the stage shake all started in the SAME frame, each one
         forcing a layout read, and the browser only created the graphics layers for the ring / flash at that instant.
         * Ring ("wave") and flash layers are now promoted once, up front (CSS <style id="perf96">), and play through the Web Animations API (no forced layout).
           The wave now grows to 2x (was 2.4x), so it is a smaller layer to draw.
         * Sparks start on the next frame (sparks() -> sparks0() inside rAF), so the first reveal frame is lighter.
         * The 3 px stage shake is off on touch screens (desktop unchanged).

v97 - mobile performance optimization across all 101 pages with 100% identical visuals/animations + continuous background animation
         (tools/patch_v97.py, already run, safe to re-run; patched straight into site/, do NOT re-run build.py).
         What changed:
         * Background animation no longer freezes ("gets stuck") when a reveal starts:
           - Overrides v92's `body:has(.stage.focus) .bgfx .orb, body:has(.stage.focus) .bgfx .dg { animation-play-state: paused }`
             with `animation-play-state: running !important`, and removes v93's `.stage.focus` pause check in the `.fbgl` WebGL
             contour banner so the background icons, orbs, and contour lines keep flowing smoothly during reveals.
         * Wheel (home page): `wheelWin(n)` / `wheelDraw()` now highlights the winning wedge and label in O(1) by toggling `.sw`/`.tw`
           on the existing SVG nodes instead of rebuilding ~200 SVG DOM nodes with `svg.innerHTML` on the reveal frame.
         * Particle canvas (`#fx` on home + tools): caches stage dimensions in `fit()` (invalidated on resize) instead of calling
           `cv.getBoundingClientRect()` right after DOM mutations. All `dust()` and `sparks()` particles remain 100% intact.
         * Number Machine: `@keyframes scan` now animates `transform: translate3d(0,-40px,0) -> translate3d(0,148px,0)` instead of
           layout property `top: -40px -> 100%`.
         * Dice Roller, Coin Flip & Cup Shuffle:
           - Dice: quantizes `<svg class="dpf">` face shading steps slightly while high in flight on touch screens so identical frames
             skip redundant SVG attribute writes, snapping to full precision on landing.
           - Coin Flip: caches `faces()` state and `draw()` opacity/transform strings so unchanged values are not rewritten every frame.
           - Cup Shuffle: `swapSlots()` updates `transitionDuration` and `translate3d` only on the 2 swapping cups instead of
             invalidating `--mv` across `.cs-stage` and looping all cups.
         * Mobile scroll / paint: sets `body { background-attachment: scroll !important }` on mobile/touch screens while keeping all
           3D `preserve-3d` hierarchies (Mystery Crate, Card Draw, Wheel, Dice, Coin) 100% untouched.

v98 - Google AdSense approval & site quality pass across all 101 pages (tools/patch_v98_adsense.py, already run, safe to re-run;
         patched straight into site/, do NOT re-run build.py).
         What changed for Google AdSense approval:
         * Added site/ads.txt (`google.com, pub-2141350926310990, DIRECT, f08c47fec0942fa0`) and site/robots.txt (allowing
           Mediapartners-Google and all crawlers, plus Sitemap URL) inside site/ so uploading site/ to the repo root publishes both.
         * Clean AdSense tag placement & policy compliance:
           - Added `<meta name="google-adsense-account" content="ca-pub-2141350926310990">` and moved `adsbygoogle.js` cleanly into
             `<head>` (instead of between `<style>` tags) on all 78 content, tool, guide, article and about pages.
           - Removed `adsbygoogle.js` from pure legal and contact pages (`/privacy/`, `/terms/`, `/contact/` across all 11 languages =
             23 pages) so Auto Ads never serve on legal/contact screens (preventing "ads on screens without publisher content" rejections).
         * Expanded thin localized content across all 10 non-English languages (`fr`, `es`, `pt`, `de`, `id`, `fil`, `ru`, `ja`, `hi`, `ar`):
           - Added comprehensive native-language how-to guides, mathematical fairness explanations, practical use cases and probability
             sections to all 40 localized `/<lang>/dice/`, `/<lang>/coin-flip/`, `/<lang>/cup-shuffle/` and `/<lang>/about/` pages.
           - Added the translated "Articles and guides" card to all 10 non-English home pages (`/<lang>/index.html`).
         * Un-collapsed hidden home-page content & fixed meta description overwrite:
           - Opened the 6 Range Guide `<details class="sec" open>` blocks (`1-10` through `1-1,000,000`) and top 5 FAQ `<details open>`
             items by default on all 11 home pages so crawlers immediately see >1,050 words of visible editorial text on load.
           - Synced `D["desc"]` inside `window.RL` on all 11 home pages so `apply()` no longer overwrites the v95 meta descriptions on load.
         * Added top-level site navigation (`<nav class="topnav">`) across all 101 pages:
           - Every page now has a responsive top navigation bar beneath `<header>` linking to Number Generator, Dice Roller, Coin Flip,
             Cup Shuffle, Guide, Articles, About and Contact (translated in all 11 languages), and the home-page brand logo is now a link.
         * Added Cookie & Privacy Consent banner + footer "Cookie settings" link on all 101 pages:
           - The Privacy Policy explicitly states that visitors can change or withdraw their choice using the privacy settings link/message
             shown on the site; added `#cookie-banner` (Accept all / Essential only, stored in `randomly-consent`) and a `#ck-open`
             "Cookie settings" link in the Legal footer column of every page.
         * Fixed outdated UI descriptions in English copy (`/about/`, `/coin-flip/`, `/cup-shuffle/`) that still mentioned removed
           v31-v38 features ("several dice types", "running totals / Heads & Tails tiles / Reset", and "Hide numbers under cups").

v99 - Proper full-width responsive site header (`<header class="site-header">`) across all 101 pages
         (tools/patch_v99_header.py, already run, safe to re-run; patched straight into site/, do NOT re-run build.py).
         What changed:
         * Full-width sticky header bar (`header.site-header`) with a centered `.hdr-bar` container:
           - Left: Custom 32x32 purple-gradient SVG die badge (`.brand-ic`) + `Randomly` wordmark link.
           - Center (desktop >960px): Integrated navigation bar (`.hdr-nav`) with pill active state (`aria-current="page"`)
             for Number Generator, Dice Roller, Coin Flip, Cup Shuffle, a subtle divider, and Guide, Articles, About, Contact.
           - Right: Language selector (`#lang`), Sound toggle (`#snd`), Light/Dark theme switch (`#theme`), and on mobile/tablet
             (<=960px) a 44x44 hamburger/close menu button (`#hdr-menu-btn`).
           - Mobile Navigation Drawer (`#hdr-drawer`): Tapping the menu button opens a clean dropdown panel with a 2x2 interactive
             Tools grid (with custom SVG icons) and Resources pills (Guide, Articles, About, Contact), closing automatically on
             Escape or outside tap.
