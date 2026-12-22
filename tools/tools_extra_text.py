# -*- coding: utf-8 -*-
"""Extra English text for the tool pages (Dice Roller, Coin Flip, Number Cup Shuffle).
Added below the existing short text by tools/add_articles.py (English pages only)."""

EXTRA = {}

EXTRA["dice"] = """
<h3>How to use the dice roller</h3>
<ol>
<li>Open the page and press <strong>Roll</strong>. The die is tossed, tumbles across the floor and settles.</li>
<li>Read the number on the top face. It also appears in large type in the result card.</li>
<li>Press <strong>Skip / Reveal now</strong> if you do not want to wait for the animation, or tick <strong>Skip animation</strong> under Options to always get an instant result.</li>
<li>Use <strong>Recent draws</strong> to look back at your latest rolls. You can copy them all or clear the list.</li>
<li>Switch <strong>Sound</strong> on or off in Options.</li>
</ol>

<h3>How the result is chosen</h3>
<p>Every roll is drawn from your browser's cryptographic random source. The method avoids modulo bias, so each of the six faces has exactly the same chance, one in six or about 16.7 percent, on every roll. The number is decided first and the 3D animation only shows it, so how the die tumbles can never change the outcome. Earlier rolls have no influence on later ones, and nothing is sent to a server.</p>

<h3>What to expect</h3>
<p>Over a few rolls, anything can happen. Over 60 rolls you would expect each number to appear about ten times, but seeing a number six or fourteen times is perfectly normal. Short streaks, such as three sixes in a row, also happen far more often than most people expect. If you want to see the numbers behind it, read <a href="/articles/dice-probability-explained/">Dice Probability Explained</a>.</p>

<h3>When an online die is useful</h3>
<ul>
<li>You are playing a board game and the dice are missing.</li>
<li>You need to decide who goes first, or settle a tie quickly.</li>
<li>You are running a tabletop role-playing session and want a fast roll with no table clutter.</li>
<li>You are teaching probability and want a class to collect results together.</li>
<li>You want a fair, unbiased die with no wobble, sloped faces or worn edges.</li>
</ul>

<h3>Quick games to play with one die</h3>
<ul>
<li><strong>Highest roll wins:</strong> each player rolls once and the highest number takes the round. Re-roll ties.</li>
<li><strong>Race to 20:</strong> keep a running total over several rolls. The first player to reach exactly 20 wins, and going over means you lose your next turn.</li>
<li><strong>Pig:</strong> roll as many times as you dare and add up your total, but if you roll a 1 you lose everything you gained that turn.</li>
<li><strong>Predict the roll:</strong> everyone writes down a guess before the roll, and the closest guess scores a point.</li>
</ul>
<p>More game ideas are in <a href="/articles/games-with-random-numbers/">Games and Activities You Can Play with a Random Number Generator</a>.</p>

<h3>More questions</h3>
<h4>Can I roll more than one die?</h4>
<p>Each roll throws a single standard six-sided die. To roll several, simply roll again and add the results together. If you need a number from a different range, such as 1 to 20, use the <a href="/">random number generator</a>.</p>
<h4>Are online dice really random?</h4>
<p>This roller uses the secure random generator built into your browser, which is designed to be unpredictable. That makes it at least as fair as a physical die, and often fairer than a worn or cheap one.</p>
<h4>Are my rolls saved anywhere?</h4>
<p>No. Your rolls are shown on the page and nothing is sent to our servers.</p>
<h4>Can I use it for gambling?</h4>
<p>No. Randomly is made for everyday uses such as games, classrooms and simple decisions, and it is not intended for gambling, lotteries or prizes.</p>

<h3>Keep reading</h3>
<ul>
<li><a href="/articles/dice-probability-explained/">Dice Probability Explained: Odds for One, Two and Three Dice</a></li>
<li><a href="/articles/myths-about-randomness/">Common Myths About Randomness</a></li>
<li><a href="/coin-flip/">Coin Flip</a> and <a href="/cup-shuffle/">Number Cup Shuffle</a></li>
</ul>
"""

EXTRA["coin-flip"] = """
<h3>How to use the coin flip</h3>
<ol>
<li>Decide what heads and tails stand for before you flip, for example heads for pizza and tails for tacos.</li>
<li>Press <strong>Flip</strong>. The 3D coin is tossed into the air, spins and lands on one side.</li>
<li>Read the result on the coin and in the result card. The tiles keep a running count of <strong>Heads</strong>, <strong>Tails</strong> and total <strong>Flips</strong>.</li>
<li>Press <strong>Skip / Reveal now</strong> for an instant answer, or turn on <strong>Skip animation</strong> in Options.</li>
<li>Use <strong>Reset</strong> in Options to set the counters back to zero, and <strong>Recent draws</strong> to review your latest flips.</li>
</ol>

<h3>Why this coin flip is fair</h3>
<p>Each flip is decided by your browser's cryptographic random source. Heads and tails each have a 50 percent chance, every time. The result is picked before the coin starts to spin, so the animation only reveals it and cannot influence it. A real coin can have a very slight bias depending on how it is tossed and how it is weighted, but a digital flip does not have that physical effect. You can read more about this in <a href="/articles/coin-flip-odds-and-myths/">Coin Flip Odds: Fairness, Streaks and the Gambler's Fallacy</a>.</p>

<h3>Good uses for a coin flip</h3>
<ul>
<li>Choosing who goes first in a game or who kicks off a match.</li>
<li>Breaking a tie between two equally good options.</li>
<li>Making a small everyday decision, such as where to eat.</li>
<li>Teaching probability: flip fifty or a hundred times and compare the counts with what you predicted.</li>
<li>Settling a friendly disagreement without anyone feeling cheated.</li>
</ul>

<h3>Tips for a clean decision</h3>
<ul>
<li><strong>Call it first.</strong> Say which side means what before the flip so nobody changes the rules afterwards.</li>
<li><strong>Flip once.</strong> Repeating until you get the answer you want defeats the purpose.</li>
<li><strong>Notice your reaction.</strong> Many people discover what they really wanted by how they feel while the coin is in the air.</li>
<li><strong>For bigger choices,</strong> use the coin only to break a true tie. Important decisions deserve real thought.</li>
</ul>

<h3>Try these flip challenges</h3>
<ul>
<li><strong>Best of three or five:</strong> the first to win most flips takes the round, which makes the result feel more decisive.</li>
<li><strong>Streak hunt:</strong> flip 100 times and see how long your longest run of the same side is. Runs of five or six are common.</li>
<li><strong>Prediction game:</strong> each player guesses before every flip and scores a point for each correct call.</li>
</ul>

<h3>More questions</h3>
<h4>Can I flip several coins at once?</h4>
<p>The tool flips one coin at a time. For several coins, flip repeatedly and keep count with the Heads and Tails tiles.</p>
<h4>Why do I sometimes get many heads in a row?</h4>
<p>Streaks are a normal part of random sequences. In 100 fair flips you should expect a run of five or six identical results somewhere. A streak does not mean the coin is biased, and it does not make the other side due.</p>
<h4>Is my history stored?</h4>
<p>No. The counts and recent flips are shown on the page for your visit, and nothing is sent to a server.</p>
<h4>Can I use it to decide a prize winner?</h4>
<p>For friendly choices between two people, yes. For prize draws, read <a href="/articles/pick-a-fair-winner-for-a-giveaway/">How to Pick a Fair Winner for a Giveaway</a>. Randomly is not intended for gambling or regulated draws.</p>

<h3>Keep reading</h3>
<ul>
<li><a href="/articles/coin-flip-odds-and-myths/">Coin Flip Odds and Myths</a></li>
<li><a href="/articles/birthday-paradox-and-surprising-chance/">The Birthday Paradox and Other Surprising Facts About Chance</a></li>
<li><a href="/dice/">Dice Roller</a> and <a href="/cup-shuffle/">Number Cup Shuffle</a></li>
</ul>
"""

EXTRA["cup-shuffle"] = """
<h3>How to play</h3>
<ol>
<li>Choose how many cups you want, from <strong>2 to 10</strong>.</li>
<li>Pick <strong>Quick Pick</strong> to use the numbers 1, 2, 3 and so on, or <strong>Custom Numbers</strong> to type a number for each cup.</li>
<li>Press <strong>Hide numbers under cups</strong>. The numbers are shown under the cups first, so you can see what is in play.</li>
<li>Press <strong>Shuffle</strong>. The cups cover the numbers and swap places.</li>
<li>When the cups stop, <strong>pick a cup</strong> to lift it and reveal <strong>Your Number</strong>.</li>
<li>Turn on <strong>No repeats</strong> if you want each picked cup to leave the table. The remaining cups are shuffled again until only one is left.</li>
<li>Use <strong>Shuffle Again</strong> or <strong>Play Again</strong> to start another round.</li>
</ol>
<p>On narrow phone screens, larger sets of cups are arranged in two rows so they stay easy to tap.</p>

<h3>Why you cannot track the cups</h3>
<p>In a street game, a skilled eye might follow the right cup. Here, the cups really do swap places, and when they stop the numbers are re-dealt under them using your browser's cryptographic random source. Following a cup therefore tells you nothing, and every cup is equally likely to hide every number. After you pick, the other cups fade in with their numbers in grey so you can see what you missed.</p>

<h3>Using your own numbers</h3>
<p>With Custom Numbers, a box appears for each cup. You can enter whole numbers of up to six digits, and negative numbers are allowed. This opens up many uses beyond a simple game:</p>
<ul>
<li><strong>Prizes and points:</strong> hide 10, 20, 50 and 100 points under the cups and let each player pick one.</li>
<li><strong>Dares and rewards:</strong> number a list of dares or small rewards and let the cup decide which one you get.</li>
<li><strong>Classroom review:</strong> use question numbers so a student picks which question to answer.</li>
<li><strong>Chores or turn order:</strong> hide the numbers 1 to 5 and let everyone pick their position.</li>
</ul>

<h3>Game ideas</h3>
<ul>
<li><strong>Highest number wins:</strong> each player takes a turn picking a cup, and the highest number takes the round.</li>
<li><strong>Lucky cup:</strong> use negative numbers for bad luck and positive numbers for good luck, then play several rounds and add up your score.</li>
<li><strong>Team challenge:</strong> split into two teams, take turns shuffling and picking, and compare totals after five rounds.</li>
<li><strong>Memory warm-up:</strong> look carefully at the numbers before the shuffle and try to recall which numbers are in play.</li>
</ul>
<p>For more activities, see <a href="/articles/games-with-random-numbers/">Games and Activities You Can Play with a Random Number Generator</a>.</p>

<h3>More questions</h3>
<h4>Does the game cheat?</h4>
<p>No. The numbers are placed by a secure random draw after the shuffle, with no hidden pattern, and the result is never altered based on what you pick.</p>
<h4>Can I use the same number more than once?</h4>
<p>Yes. In Custom Numbers mode each box is independent, so you can repeat a number if you want to.</p>
<h4>What does No repeats do?</h4>
<p>When No repeats is on, the cup you pick is removed after its number is shown, and the remaining cups are shuffled again. Each number can therefore come up only once, which is handy for choosing turn order or giving every player a different prize. When one cup is left, shuffle again to start over.</p>
<h4>Does the tool store my numbers?</h4>
<p>No. Your numbers stay in your browser and nothing is sent to a server.</p>
<h4>Is this a gambling game?</h4>
<p>No. It is a simple game of luck for fun, classrooms and group activities, and it is not intended for gambling or prizes.</p>

<h3>Keep reading</h3>
<ul>
<li><a href="/articles/how-random-number-generators-work/">How Random Number Generators Work in Your Browser</a></li>
<li><a href="/articles/random-number-ideas-for-teachers/">10 Ways Teachers Use a Random Number Generator in the Classroom</a></li>
<li><a href="/dice/">Dice Roller</a> and <a href="/coin-flip/">Coin Flip</a></li>
</ul>
"""
