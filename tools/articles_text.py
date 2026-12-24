# -*- coding: utf-8 -*-
"""English articles for randomlynumber.com (Articles section).
Each entry: slug -> dict(title, desc, body, related[list of slugs]).
Bodies use the same HTML as the Guide page (h3 / p / ul / ol)."""

ARTICLES = {}
ORDER = []


def add(slug, title, desc, body, related):
    ARTICLES[slug] = dict(title=title, desc=desc, body=body.strip(), related=related)
    ORDER.append(slug)


add(
    "true-random-vs-pseudo-random",
    "True Random vs Pseudo-Random Numbers: What's the Difference?",
    "Learn how true random and pseudo-random numbers differ, why computers usually fake randomness, and which kind you need for games, giveaways and security.",
    """
<p>When you ask a computer for a random number, you might assume it rolls a digital die somewhere inside. In reality, most software uses a clever formula that only looks random. Understanding the difference between true random and pseudo-random numbers helps you pick the right tool for the job, whether that is a board game, a classroom draw or something that must stay secret.</p>

<h3>What is a pseudo-random number?</h3>
<p>A pseudo-random number generator (PRNG) is an algorithm. You give it a starting value called a seed, and it produces a long sequence of numbers that pass many statistical tests for randomness. The catch is that the process is completely deterministic: start from the same seed and you get exactly the same sequence every time. If someone learns the seed, or enough of the output, they can predict what comes next.</p>
<p>PRNGs are fast, cheap and repeatable, which makes them ideal for simulations, video games and scientific experiments where you may want to replay the exact same run. Popular examples include the Mersenne Twister, which is the default in several programming languages, and simple formulas known as linear congruential generators.</p>

<h3>What is a true random number?</h3>
<p>A true random number generator (TRNG) collects unpredictability from the physical world. Common sources include electronic noise in a circuit, the exact timing of keystrokes or mouse movements, radioactive decay, and atmospheric noise. Because these events cannot be reproduced on demand, the output is not tied to a formula you could work out in advance.</p>
<p>True randomness is slower to collect and harder to scale, which is why it is used selectively. Dedicated hardware devices, lottery draws with physical machines and some online services rely on it directly.</p>

<h3>The middle ground: cryptographically secure generators</h3>
<p>Most modern operating systems combine both ideas. They gather unpredictable events (the physical entropy) and use them to seed a cryptographically secure pseudo-random number generator, often called a CSPRNG. The result is fast like a PRNG but extremely hard to predict, because an attacker would need to know the hidden internal state, which is constantly refreshed by new entropy.</p>
<p>In a web browser, this facility is exposed through the Web Crypto API. A call such as <code>crypto.getRandomValues()</code> returns values from the operating system's secure generator. This is what Randomly uses, rather than the simpler <code>Math.random()</code> function, which is not designed to be unpredictable.</p>

<h3>Which one do you need?</h3>
<ul>
<li><strong>Games, quizzes and classroom turns:</strong> any decent generator works, but a secure one removes any doubt about fairness.</li>
<li><strong>Simulations and testing:</strong> a seeded PRNG is often better, because you can reproduce a result when you need to debug.</li>
<li><strong>Passwords, keys and tokens:</strong> only a cryptographically secure generator is acceptable. A predictable generator here is a real security risk.</li>
<li><strong>Official lotteries and regulated prize draws:</strong> follow the rules of your jurisdiction. These often require certified equipment or auditing, which a free online tool cannot provide.</li>
</ul>

<h3>Can you tell the difference by looking?</h3>
<p>Not really. A good pseudo-random sequence is statistically indistinguishable from a true random one for everyday purposes. The difference matters mainly when someone has a reason to predict your numbers, or when you need to repeat a run exactly. For picking a winner among friends, the practical point is whether the process is fair and transparent, not whether the numbers came from a physical process.</p>

<h3>The takeaway</h3>
<p>Pseudo-random numbers are formulas that look random, true random numbers come from physical unpredictability, and modern computers blend the two to give you fast, secure results. For most everyday tasks, a cryptographically secure browser generator is an excellent choice, and you can try one on the <a href="/">Randomly home page</a>.</p>
""",
    ["how-random-number-generators-work", "history-of-random-numbers", "myths-about-randomness"],
)

add(
    "how-random-number-generators-work",
    "How Random Number Generators Work in Your Browser",
    "A plain-English look at how an online random number generator picks a fair number, including the Web Crypto API and why rejection sampling avoids bias.",
    """
<p>A random number generator looks simple from the outside: you type a minimum, a maximum, press a button, and a number appears. Behind that button there are a few important decisions that decide whether the result is genuinely fair. This article walks through how a good browser-based generator works, using the approach behind Randomly as an example.</p>

<h3>Step 1: get unpredictable bits</h3>
<p>Browsers expose a secure source of randomness through the Web Crypto API. When a page calls <code>crypto.getRandomValues()</code>, the browser asks the operating system for bytes taken from its cryptographically secure generator. That generator is seeded with unpredictable events from your device, so the output cannot be guessed from earlier results.</p>
<p>This is different from the older <code>Math.random()</code> function. It is fine for decoration, such as shuffling a background animation, but it was not designed to resist prediction and the quality can vary between browsers.</p>

<h3>Step 2: turn raw bits into a number in your range</h3>
<p>The secure source gives you big random numbers, for example a value between 0 and 4,294,967,295. You almost never want that range. You want something like 1 to 100. The obvious trick is to take the remainder after dividing by the size of your range. Unfortunately, that quietly introduces a small unfairness known as modulo bias.</p>

<h3>The problem with the remainder trick</h3>
<p>Imagine you want a number from 0 to 5 (a six-sided die, numbered 0 to 5), and your source produces values from 0 to 4,294,967,295. That is 4,294,967,296 possible values, and six does not divide it evenly. The leftover is 4, so the first four outcomes each appear one extra time. The bias for a die is incredibly small, but it grows when the range is large relative to the source, and a truly fair tool should not have it at all.</p>

<h3>The fix: rejection sampling</h3>
<p>Rejection sampling avoids the bias by throwing away the values that would cause it. The generator finds the largest multiple of your range size that fits inside the source's range. If a random value falls inside that safe zone, it is used. If it falls in the leftover sliver at the top, it is discarded and a new value is drawn. Because the accepted values divide evenly into your range, every number, including both endpoints, has exactly the same chance.</p>
<p>The loop almost always finishes on the first try, so you never notice the retry, but the fairness guarantee is real.</p>

<h3>Step 3: show the result</h3>
<p>Once the number is chosen, the interface displays it. In Randomly the number is selected first and the animation only reveals it, so the wheel, crate or cards can never change the outcome. Skipping the animation gives the same kind of result, just faster.</p>

<h3>Does it need a server?</h3>
<p>No. Everything above happens on your own device. The range you enter and the numbers you draw are not uploaded anywhere, which makes the tool quick and private. It also means the generator keeps working if your connection is slow after the page has loaded.</p>

<h3>What a fair generator should promise</h3>
<ul>
<li>Every whole number in the range, including both endpoints, is equally likely.</li>
<li>Past results do not influence future ones.</li>
<li>The method is unpredictable to outsiders.</li>
<li>Any visual effects do not alter the result.</li>
</ul>
<p>If you want to read more about the differences between the types of randomness, see <a href="/articles/true-random-vs-pseudo-random/">True Random vs Pseudo-Random Numbers</a>, or go straight to the <a href="/">random number generator</a> and try it.</p>
""",
    ["true-random-vs-pseudo-random", "myths-about-randomness", "random-sampling-for-beginners"],
)

add(
    "pick-a-fair-winner-for-a-giveaway",
    "How to Pick a Fair Winner for a Giveaway or Contest",
    "A practical guide to choosing a giveaway winner fairly: number your entries, fix the rules first, use a random number generator, and keep the process transparent.",
    """
<p>Whether you run a small online giveaway, a classroom raffle or a community contest, the hardest part is often not the prize but convincing everyone that the winner was chosen fairly. A clear process protects you from complaints and makes participants more likely to trust you next time. Here is a simple, repeatable way to do it with a random number generator.</p>

<h3>1. Write the rules before entries open</h3>
<p>State how people can enter, the deadline, how many winners there will be, and how the winner will be chosen. Changing rules after the fact is the fastest way to lose trust. If entries are limited to one per person, say so, and decide in advance how duplicates will be handled.</p>

<h3>2. Collect entries in a list you can number</h3>
<p>Put all valid entries in a single list, such as a spreadsheet, with one row per entry. Remove duplicates and anything that breaks the rules, and keep a note of why an entry was removed. Then number the rows from 1 to N, where N is the total count. If you have 137 valid entries, they are numbered 1 to 137.</p>

<h3>3. Set the range and draw once</h3>
<p>Open the <a href="/">Randomly generator</a>, set the minimum to 1 and the maximum to N, and reveal a number. The matching row is the winner. Both endpoints can be drawn, so the first and last entries have exactly the same chance as everyone else.</p>
<p>Decide the range before you draw and draw once per prize. Redrawing until you like the answer defeats the point and invites suspicion.</p>

<h3>4. Choosing several winners</h3>
<p>If you have more than one prize, turn on the No repeats option so the same number cannot come up twice, and draw one number per prize. Announce the order in advance, for example first prize first. The Recent draws list lets you show the sequence afterwards.</p>

<h3>5. Keep a backup winner</h3>
<p>Sometimes the winner cannot be reached or turns out to be ineligible. Draw an extra number before you announce, and keep it as a runner-up. State in your rules how long a winner has to respond before the prize moves to the next person.</p>

<h3>6. Make the process visible</h3>
<p>Transparency is what people remember. A screen recording of the draw, a screenshot of the range and result, or a live stream gives participants a way to see that nothing was rigged. Share the final entry count and the number that was drawn when you announce the winner.</p>

<h3>7. Know the legal limits</h3>
<p>A random number generator is perfect for friendly giveaways, school activities and club raffles. Prize draws that involve payment, high-value prizes or regulated promotions can be subject to local law, and some require registration or certified methods. Randomly is intended for everyday use, not lotteries or gambling, so check the rules that apply where you live and on the platform where you run the contest.</p>

<h3>A quick checklist</h3>
<ul>
<li>Rules published before entries open</li>
<li>Valid entries listed and numbered from 1 to N</li>
<li>Range fixed before the draw</li>
<li>One draw per prize, with No repeats for multiple winners</li>
<li>Backup winner drawn in advance</li>
<li>Draw recorded or shared publicly</li>
</ul>
<p>Follow these steps and your winner will be both random and believable. For more ideas on using numbers in group settings, see <a href="/articles/random-number-ideas-for-teachers/">Ways Teachers Use Random Numbers</a>.</p>
""",
    ["random-sampling-for-beginners", "random-number-ideas-for-teachers", "games-with-random-numbers"],
)

add(
    "random-number-ideas-for-teachers",
    "10 Ways Teachers Use a Random Number Generator in the Classroom",
    "Ten practical classroom uses for a random number generator, from calling on students fairly to math games, group work, quizzes and warm-up activities.",
    """
<p>A random number generator is one of the simplest tools a teacher can keep on the board. It saves time, removes any sense of favouritism and adds a little excitement to routine tasks. Here are ten ways teachers use one, along with tips for making each work smoothly.</p>

<h3>1. Calling on students fairly</h3>
<p>Give every student a number from the class list and draw one when you want an answer. Students quickly learn that anyone can be picked, so more of them stay engaged. Turn on No repeats if you want everyone to get a turn before anyone is picked twice.</p>

<h3>2. Forming groups</h3>
<p>Assign each student a number, then draw numbers in turn to fill each group. It is faster than arguing over teams, and it mixes friendship groups naturally.</p>

<h3>3. Choosing the order of presentations</h3>
<p>Instead of volunteers or alphabetical order, draw the running order. Students who dread going first are reassured that it is genuinely chance.</p>

<h3>4. Math practice with a twist</h3>
<p>Generate two numbers between 1 and 12 for multiplication practice, or two larger numbers for addition and subtraction. Ask students to estimate before the answer is revealed. Changing the range lets you match the difficulty to the class.</p>

<h3>5. Place value and number sense</h3>
<p>Draw a number between 1 and 1,000 and ask students to round it, write it in words, find the nearest ten, or say what is one more and one less. Younger students enjoy the reveal animation as a hook.</p>

<h3>6. Probability lessons</h3>
<p>Run an experiment: predict how often a number from 1 to 6 will appear, draw it fifty times, and compare the results with the prediction. Students see that random does not mean perfectly even, which is one of the most useful ideas in early statistics. The <a href="/dice/">dice roller</a> and <a href="/coin-flip/">coin flip</a> pages are handy for this.</p>

<h3>7. Quiz and review games</h3>
<p>Number the questions on a worksheet and draw which question the next team must answer. This keeps teams alert because they cannot predict what is coming, and it prevents you from always picking the easy ones.</p>

<h3>8. Choosing a topic or prompt</h3>
<p>For writing, discussion or debate, number a list of prompts and draw one. It saves time, and students often write more willingly when the prompt is the luck of the draw.</p>

<h3>9. Classroom jobs and rewards</h3>
<p>Choose the line leader, the helper of the day or the winner of a small reward by drawing a number. Everyone has the same chance, which supports a sense of fairness.</p>

<h3>10. Teaching about fairness itself</h3>
<p>Ask older students how a number generator can be made fair, then show them the ideas behind it in <a href="/articles/how-random-number-generators-work/">How Random Number Generators Work</a>. It connects mathematics, computing and everyday decision making.</p>

<h3>Tips for smooth use</h3>
<ul>
<li>Number students by roll order and keep the list visible so nobody is surprised.</li>
<li>Set the range to match your class size, for example 1 to 28.</li>
<li>Use the Skip animation option when time is short.</li>
<li>Draw once per question and resist the urge to redraw, so students trust the process.</li>
<li>Let a student operate the tool now and then to share ownership of the activity.</li>
</ul>
<p>Open the <a href="/">random number generator</a> and try it on your next lesson.</p>
""",
    ["games-with-random-numbers", "dice-probability-explained", "random-sampling-for-beginners"],
)

add(
    "dice-probability-explained",
    "Dice Probability Explained: Odds for One, Two and Three Dice",
    "A clear guide to dice probability: the chance of each result on one die, the odds of every total on two dice, and why some sums are more common than others.",
    """
<p>Dice are the classic randomness tool, and the maths behind them is a perfect first lesson in probability. Whether you are playing a board game, planning a tabletop adventure or helping a student with homework, these are the numbers worth knowing.</p>

<h3>One six-sided die</h3>
<p>A fair six-sided die has six equally likely faces, so each number from 1 to 6 comes up with a probability of 1 in 6, or about 16.7 percent. Rolling a particular number does not make it more or less likely next time. Every roll is independent.</p>
<p>The chance of an even number is 3 in 6, which is 50 percent. The chance of rolling 5 or more is 2 in 6, or about 33 percent.</p>

<h3>Two dice: why 7 is special</h3>
<p>With two dice the total ranges from 2 to 12, but the totals are not equally likely. There are 36 equally likely combinations of the two dice (6 times 6), and different totals can be made in different numbers of ways. A total of 7 can be made six ways, while a total of 2 can only be made one way (1 and 1).</p>
<ul>
<li>2 and 12: 1 way each, 1 in 36 (about 2.8 percent)</li>
<li>3 and 11: 2 ways each, 2 in 36 (about 5.6 percent)</li>
<li>4 and 10: 3 ways each, 3 in 36 (about 8.3 percent)</li>
<li>5 and 9: 4 ways each, 4 in 36 (about 11.1 percent)</li>
<li>6 and 8: 5 ways each, 5 in 36 (about 13.9 percent)</li>
<li>7: 6 ways, 6 in 36 (about 16.7 percent)</li>
</ul>
<p>This is why a 7 is the most common total in games that use two dice, and why board games such as Settlers of Catan give the most common totals (6 and 8) the best production odds.</p>

<h3>Rolling doubles</h3>
<p>A double means both dice show the same number. There are six doubles among the 36 combinations, so the chance is 1 in 6. Many games give a bonus for doubles, and it feels rarer than it is because people notice the streaks more than the misses.</p>

<h3>Three dice</h3>
<p>With three dice there are 216 combinations (6 times 6 times 6) and totals from 3 to 18. The most common totals are 10 and 11, each with 27 combinations, or 12.5 percent. The least common are 3 and 18, each with just one combination, about 0.46 percent. The shape of the distribution forms a bell curve: the more dice you add, the more the totals cluster around the middle.</p>

<h3>The chance of at least one six</h3>
<p>People often think that rolling six dice guarantees a six. It does not. The chance of getting no sixes on six dice is (5/6) to the power of six, about 33.5 percent, so the chance of at least one six is roughly 66.5 percent. It is a useful reminder that probabilities multiply rather than add.</p>

<h3>Other dice sizes</h3>
<p>Tabletop games use dice with 4, 8, 10, 12 and 20 sides. For any fair die with N sides, each face has a 1 in N chance. A twenty-sided die gives a 5 percent chance for each number, which is why rolling a natural 20 feels so special.</p>

<h3>Are real dice fair?</h3>
<p>Cheap or worn dice can have slight imperfections, such as rounded edges or off-centre pips, that nudge the odds. A digital roller does not have that problem, because the result is chosen by a random process and the animation simply shows it. Try the 3D <a href="/dice/">dice roller</a> and compare your results with the tables above after a few dozen rolls.</p>

<h3>Key takeaways</h3>
<ul>
<li>Each face of a fair die is equally likely, and rolls are independent.</li>
<li>With two dice, totals near 7 are far more common than 2 or 12.</li>
<li>The more dice you add, the more results bunch around the average.</li>
</ul>
<p>Next, read about the other classic randomiser in <a href="/articles/coin-flip-odds-and-myths/">Coin Flip Odds and Myths</a>.</p>
""",
    ["coin-flip-odds-and-myths", "myths-about-randomness", "random-number-ideas-for-teachers"],
)

add(
    "coin-flip-odds-and-myths",
    "Coin Flip Odds: Fairness, Streaks and the Gambler's Fallacy",
    "How fair is a coin flip? Explore the real odds of heads and tails, why streaks happen, and why the gambler's fallacy fools so many people.",
    """
<p>Flipping a coin is the oldest way to settle a decision between two options. It feels simple, but it hides some surprising ideas about chance. Here is what is actually true about coin flips, and which popular beliefs are myths.</p>

<h3>The basic odds</h3>
<p>A fair coin has two outcomes, heads and tails, each with a probability of one half. That is the idealised model. The result of one flip tells you nothing about the next, because the coin has no memory.</p>

<h3>Are real coins exactly 50/50?</h3>
<p>Close, but not perfectly. Researchers who studied coin tossing, including mathematician Persi Diaconis and colleagues, found that a coin tends to land on the same side it started on slightly more often than half the time, about 51 percent in their analysis. The effect is tiny and only matters over thousands of flips, and it depends on how the coin is tossed. For settling who pays for coffee, a real coin is perfectly fair enough. A digital flip that draws its result from a secure random source avoids even this small physical bias.</p>

<h3>Why streaks happen</h3>
<p>If you flip a coin 100 times, you should expect a run of five or six heads or tails in a row somewhere in the sequence. People tend to think a random sequence should alternate more than it does. In fact, a sequence with no long runs looks suspiciously regular to a statistician. Genuine randomness is clumpy.</p>
<p>To see how common streaks are, flip the coin repeatedly on the <a href="/coin-flip/">coin flip page</a> and watch the Heads, Tails and Flips tiles. Short runs will appear often, and longer ones turn up now and then.</p>

<h3>The gambler's fallacy</h3>
<p>The gambler's fallacy is the belief that after a run of heads, tails is now due. It feels logical because over a long series the counts even out in proportion. But the coin does not correct itself. After ten heads in a row, the next flip is still 50/50. What happens over time is that the early run becomes a smaller and smaller share of the total, not that the coin compensates.</p>

<h3>The hot hand and its mirror</h3>
<p>The opposite mistake is believing a streak will continue because the coin is hot. For a fair coin this is equally wrong. If you see a long streak and suspect that the coin is biased, the sensible approach is to gather more data, not to guess based on a feeling.</p>

<h3>Combining flips</h3>
<p>Two flips produce four equally likely sequences: HH, HT, TH and TT. That means a mixed result (one head and one tail) is twice as likely as two heads. With three flips there are eight sequences, and getting all three the same has a probability of 2 in 8, or 25 percent. These small calculations are the foundation of the binomial distribution that statisticians use everywhere.</p>

<h3>When a coin flip is a good decision tool</h3>
<ul>
<li>Choosing between two options you genuinely find equal</li>
<li>Deciding who goes first or who gets the first choice</li>
<li>Breaking a tie in a friendly game</li>
</ul>
<p>Many people also notice how they feel in the moment the coin is in the air. If you find yourself hoping for a particular side, that is useful information about what you wanted all along.</p>

<h3>Takeaways</h3>
<ul>
<li>Each flip is independent and close to 50/50.</li>
<li>Streaks are normal in random sequences.</li>
<li>No outcome is ever due.</li>
</ul>
<p>For more surprising facts about chance, read <a href="/articles/myths-about-randomness/">Common Myths About Randomness</a>.</p>
""",
    ["dice-probability-explained", "myths-about-randomness", "birthday-paradox-and-surprising-chance"],
)

add(
    "games-with-random-numbers",
    "Games and Activities You Can Play with a Random Number Generator",
    "Fun games for parties, classrooms and families that only need a random number generator: guessing games, bingo-style draws, scavenger hunts, challenges and more.",
    """
<p>You do not need cards, dice or fancy equipment to have a good time with friends. A random number generator on a phone or laptop can drive a surprising number of games. Here are some ideas that work for parties, classrooms, family evenings and online hangouts.</p>

<h3>1. Higher or lower</h3>
<p>One player draws a number from 1 to 100 and keeps it hidden. Everyone else takes turns guessing, and the keeper replies only with higher or lower. The first person to guess it wins the round. It is an excellent game for practising binary search, because the smartest first guess is always 50.</p>

<h3>2. Bingo-style number calling</h3>
<p>Print or draw bingo cards with numbers from 1 to 75, then use the generator with No repeats turned on to call each number once. Players mark their cards as numbers appear. The Recent draws list makes it easy to check which numbers have already been called if there is a dispute.</p>

<h3>3. Number scavenger hunt</h3>
<p>Prepare a list of tasks or objects, number them, and draw a number to decide what the next team must find or do. It works well at birthday parties and team events because the surprise keeps everyone alert.</p>

<h3>4. Truth or dare, numbered</h3>
<p>Write a numbered list of questions and dares. When it is your turn, draw a number to see what you get. Players cannot choose the easy option, and nobody can accuse the host of picking on them.</p>

<h3>5. Mystery number target</h3>
<p>Draw a secret number between 1 and 1,000 and challenge the group to get as close as possible using an estimate question, such as the height of a building or the number of marbles in a jar. The closest player wins. Alternatively, ask players to write down a guess and see who comes nearest to the drawn number.</p>

<h3>6. Order of play</h3>
<p>Give each player a number and draw to decide who goes first in a board game. It settles the age-old argument in seconds and keeps the mood friendly.</p>

<h3>7. Random chore wheel</h3>
<p>For households and shared flats, number the chores and the people, and draw to assign who does what each week. The roster feels fair because nobody chose it.</p>

<h3>8. Cup shuffle challenge</h3>
<p>Try the <a href="/cup-shuffle/">Number Cup Shuffle</a>: numbers are hidden under cups, the cups are shuffled, and you pick one to reveal. It is a quick game of memory and luck, and you can compete to see who finds the highest number in a round.</p>

<h3>9. Story starters</h3>
<p>Prepare three lists, for example characters, places and objects, and number each from 1 to 10. Draw a number from each list and challenge the group to tell a story that uses all three. It is a favourite for writers' groups and family storytelling nights.</p>

<h3>10. Exercise roulette</h3>
<p>Number a list of exercises, draw a number and do that exercise for thirty seconds. It adds variety to home workouts and keeps you from always avoiding the exercise you like least.</p>

<h3>Tips to keep games fun</h3>
<ul>
<li>Agree on the range before you start so nobody can argue afterwards.</li>
<li>Use No repeats when every item should come up once.</li>
<li>Pick a reveal animation that suits the mood, or skip it when you are in a hurry.</li>
<li>Take turns operating the generator so everyone feels involved.</li>
</ul>
<p>Open the <a href="/">random number generator</a> and start with one of these ideas tonight.</p>
""",
    ["random-number-ideas-for-teachers", "pick-a-fair-winner-for-a-giveaway", "dice-probability-explained"],
)

add(
    "birthday-paradox-and-surprising-chance",
    "The Birthday Paradox and Other Surprising Facts About Chance",
    "Why do just 23 people give a 50 percent chance of a shared birthday? Explore the birthday paradox and other counter-intuitive results from probability.",
    """
<p>Human intuition is not good at probability. Many results that seem impossible turn out to be routine, and many things we expect to be common are surprisingly rare. These classic examples show why careful maths beats gut feeling when you are dealing with chance.</p>

<h3>The birthday paradox</h3>
<p>How many people do you need in a room before there is a better than even chance that two of them share a birthday? Most people guess somewhere near 183, which is half of 365. The real answer is just 23. With 23 people the probability of at least one shared birthday is about 50.7 percent. With 57 people it rises to about 99 percent, and with 70 people it passes 99.9 percent.</p>
<p>The result is called a paradox only because it feels wrong. Nothing is actually inconsistent. The explanation is that you are not comparing each person with your own birthday, you are comparing every pair of people. Among 23 people there are 253 different pairs, and each pair has a small chance of matching. Those chances add up quickly.</p>

<h3>How to calculate it</h3>
<p>It is easier to work out the probability that nobody shares a birthday and subtract from one. The second person must avoid the first person's date (364 out of 365), the third must avoid both (363 out of 365), and so on. Multiply those fractions together for 23 people and you get about 0.493. The chance of at least one match is therefore about 0.507.</p>

<h3>Why it matters in computing</h3>
<p>The same idea shows up in computer science. When you generate random identifiers, collisions happen sooner than you expect, because the number of pairs grows much faster than the number of items. Engineers use this idea when deciding how long an ID or a hash needs to be.</p>

<h3>Winning streaks are normal</h3>
<p>If a thousand people flip a coin ten times, you should expect about one of them to flip ten heads in a row, since the chance for each person is 1 in 1,024. When that person is reported in the news as extraordinarily lucky, the story ignores the nine hundred and ninety-nine who did not. This is sometimes called the law of truly large numbers: with enough opportunities, rare events become likely somewhere.</p>

<h3>Random does not mean even</h3>
<p>If you draw numbers from 1 to 10 a hundred times, you will probably not see each number exactly ten times. Some will come up more than average and some less. This surprises people, who expect randomness to look neat. Real random data has clusters and gaps, and an overly even spread is actually a sign that something is not random.</p>

<h3>The Monty Hall problem</h3>
<p>You pick one of three doors, one of which hides a prize. The host, who knows where the prize is, opens another door to reveal a goat and offers you the chance to switch. Switching wins two thirds of the time, while staying wins only one third. The key is that the host's action gives you new information, because he never opens the prize door. Many mathematicians initially argued against this answer, which shows how easily intuition goes astray.</p>

<h3>Why these examples are useful</h3>
<ul>
<li>They train you to look at all the opportunities for an event to occur, not just one.</li>
<li>They remind you that rare events become likely when you have many chances.</li>
<li>They show that apparent patterns in random data are often just chance.</li>
</ul>
<p>You can test some of this yourself. Draw a few dozen numbers on the <a href="/">generator</a> with a small range and see how soon repeats appear. For a deeper look at common mistakes, read <a href="/articles/myths-about-randomness/">Common Myths About Randomness</a>.</p>
""",
    ["myths-about-randomness", "coin-flip-odds-and-myths", "dice-probability-explained"],
)

add(
    "random-sampling-for-beginners",
    "Random Sampling for Surveys and Experiments: A Beginner's Guide",
    "What random sampling is, why it matters, and how to draw a simple random sample from a numbered list using a random number generator.",
    """
<p>Whenever you want to learn something about a large group but cannot ask everybody, you take a sample. How you choose that sample decides whether your conclusions can be trusted. Random sampling is the most basic and most important technique for doing it well, and a random number generator makes it easy to do correctly.</p>

<h3>What is random sampling?</h3>
<p>In a simple random sample, every member of the population has the same chance of being chosen, and the choice of one member does not affect the choice of another. Because nobody decides who is included, personal preferences and convenience cannot bias the result.</p>

<h3>Why not just pick people who are easy to reach?</h3>
<p>Convenience samples, such as surveying friends or whoever walks past, tend to over-represent certain types of people. If you ask only the customers who are in your shop on a weekday morning, you hear mostly from people who can shop on weekday mornings. Random selection avoids this by giving everyone an equal opportunity.</p>

<h3>How to draw a simple random sample</h3>
<ol>
<li><strong>Define the population.</strong> Decide exactly who or what you want to learn about, for example all students in a school or all invoices from last month.</li>
<li><strong>Build the list.</strong> Create a complete list of the population, called the sampling frame. Number every item from 1 to N.</li>
<li><strong>Choose the sample size.</strong> Decide how many items you need, for example 30.</li>
<li><strong>Draw numbers.</strong> Set the generator range to 1 to N, turn on No repeats, and draw numbers until you have the sample size you need.</li>
<li><strong>Select the matching items.</strong> The items with the drawn numbers form your sample.</li>
</ol>
<p>You can do this with the <a href="/">Randomly generator</a> and a spreadsheet in a few minutes.</p>

<h3>Why no repeats matters</h3>
<p>Sampling without replacement means each item can be chosen at most once. This is what most surveys require, because you cannot interview the same person twice. The No repeats option does exactly that: each number is drawn only once until the range is used up.</p>

<h3>Other sampling methods</h3>
<ul>
<li><strong>Systematic sampling:</strong> choose a random starting point, then take every k-th item. It is simple but can be misleading if the list has a repeating pattern.</li>
<li><strong>Stratified sampling:</strong> split the population into groups (for example by year level), then sample randomly within each group to make sure all groups are represented.</li>
<li><strong>Cluster sampling:</strong> randomly select whole groups, such as classrooms, and survey everyone in them. It is cheaper but less precise.</li>
</ul>

<h3>How big should a sample be?</h3>
<p>Size matters, but it is a separate question from randomness. A large biased sample is still biased. Larger random samples reduce the margin of error, but the improvement slows down: going from 100 to 400 responses helps a lot, whereas going from 1,000 to 1,300 helps much less. For a serious study, use a sample-size calculator or consult a statistician.</p>

<h3>Common mistakes</h3>
<ul>
<li>Redrawing until the sample "looks right". This undoes the point of randomness.</li>
<li>Using an incomplete list, which leaves some people with no chance of being chosen.</li>
<li>Ignoring non-response. If many chosen people do not reply, the final results may still be biased.</li>
</ul>

<h3>When a quick draw is enough</h3>
<p>For informal tasks such as choosing which receipts to check or which students to interview, a simple random draw is plenty. For research that will be published, follow the standards of your field and document your method. Either way, the principle is the same: let chance, not preference, decide.</p>
<p>To understand what makes a generator fair in the first place, read <a href="/articles/how-random-number-generators-work/">How Random Number Generators Work</a>.</p>
""",
    ["how-random-number-generators-work", "pick-a-fair-winner-for-a-giveaway", "birthday-paradox-and-surprising-chance"],
)

add(
    "myths-about-randomness",
    "Common Myths About Randomness (and What Is Actually True)",
    "Seven popular myths about randomness, from lucky numbers to numbers being due, and the simple facts that explain why they are wrong.",
    """
<p>Randomness is easy to define and surprisingly hard to feel. Our brains are built to find patterns, so we see order in chance and expect chance to look orderly. Here are seven common beliefs about random numbers and the facts that correct them.</p>

<h3>Myth 1: A number that has not come up lately is due</h3>
<p>If you draw numbers from 1 to 100 and the number 42 has not appeared in fifty draws, it is no more likely to appear next. Each draw is independent. This is the gambler's fallacy, and it is true for dice, coins, roulette and random number generators alike.</p>

<h3>Myth 2: Random results should be evenly spread</h3>
<p>True random results contain streaks and clusters. If you draw ten numbers from 1 to 10, you will rarely get each number exactly once. Repeats are normal, and a sequence that looks too tidy is more suspicious than one that has bumps. Over a very large number of draws, the proportions approach the expected values, but individual short runs stay uneven.</p>

<h3>Myth 3: Some numbers are luckier than others</h3>
<p>Numbers such as 7 and 13 carry cultural meaning, but they have no special power in a fair generator. Every number in your range has exactly the same chance. People do tend to choose certain numbers more often when they pick by hand, which is why humans make poor random number generators. If you want a fair pick, let the tool decide.</p>

<h3>Myth 4: People can produce random sequences by themselves</h3>
<p>Try writing a "random" sequence of heads and tails from memory. Most people alternate too often and avoid long runs, which makes the sequence easy for a statistician to identify as human. We are not good at imitating chance, which is a good reason to use a generator for decisions where fairness matters.</p>

<h3>Myth 5: A generator can tell you the future</h3>
<p>Random numbers do not predict anything. Drawing 17 does not mean something good will happen on the 17th. A generator picks a number with no connection to the outside world, which is exactly why it is useful for settling choices without bias.</p>

<h3>Myth 6: The animation affects the result</h3>
<p>In many tools, including Randomly, the number is chosen before the animation begins. The wheel, crate, cards or rain only reveal an outcome that already exists. Skipping the animation does not change the odds, and neither does watching it closely. If a site claims you can influence the result by clicking at a particular moment, be sceptical.</p>

<h3>Myth 7: All random generators are equally good</h3>
<p>Quality varies. Simple generators can have patterns, short cycles or a small bias, and some are predictable if you know the start value. For everyday use, a cryptographically secure source with a method that avoids modulo bias is a strong choice. For anything involving security or money, you need properly audited tools. You can find more detail in <a href="/articles/true-random-vs-pseudo-random/">True Random vs Pseudo-Random Numbers</a>.</p>

<h3>How to think about randomness properly</h3>
<ul>
<li>Judge a process, not a single result. A fair method can produce any individual outcome.</li>
<li>Expect streaks, and be suspicious of results that look too regular.</li>
<li>Decide the rules before you draw, and avoid redrawing.</li>
<li>Remember that independent events have no memory.</li>
</ul>
<p>Try it out for yourself on the <a href="/">generator</a>. Draw a few dozen numbers in a small range and notice how uneven they look, even though every draw is perfectly fair.</p>
""",
    ["birthday-paradox-and-surprising-chance", "coin-flip-odds-and-myths", "true-random-vs-pseudo-random"],
)

add(
    "history-of-random-numbers",
    "A Short History of Random Numbers: From Knucklebones to Computers",
    "From ancient dice to the first printed tables of random digits and modern secure generators, a short tour of how people have created randomness.",
    """
<p>People have been using chance to make decisions for thousands of years. The tools have changed from animal bones to silicon chips, but the goal has stayed the same: to get an outcome that nobody can control. This short history shows how we got from ancient dice to the generator in your browser.</p>

<h3>Ancient dice and casting lots</h3>
<p>Among the earliest gaming pieces are knucklebones, the ankle bones of sheep and other animals, which were used in games and divination in the ancient world. Dice of various shapes have also been found at ancient sites in the Indus Valley, Mesopotamia and Egypt. Casting lots, which means drawing sticks, stones or marked objects, was used to divide land, choose leaders and settle disputes, because it was seen as a way to remove human bias.</p>

<h3>The birth of probability</h3>
<p>For centuries, gambling was a pastime without a theory. In the 17th century, correspondence between French mathematicians Blaise Pascal and Pierre de Fermat about a problem in dividing the stakes of an unfinished game of chance is often credited as the starting point of probability theory. From then on, randomness became something that could be studied with mathematics.</p>

<h3>Tables of random digits</h3>
<p>By the early 20th century, scientists needed unbiased numbers to choose samples and to run experiments. Early researchers produced tables of random digits by hand, drawing them from sources such as census figures or by using mechanical devices. The best-known is the RAND Corporation's book of one million random digits, published in 1955 and generated from electronic noise. It was widely used by statisticians and scientists for decades.</p>

<h3>Computers and the first formulas</h3>
<p>When electronic computers arrived, researchers wanted random numbers on demand. In the 1940s, John von Neumann proposed the middle-square method, which squares a number and takes the middle digits as the next value. It was simple but had weaknesses, including short cycles. Better methods followed, such as linear congruential generators in the 1950s and later the Mersenne Twister, published in 1997 by Makoto Matsumoto and Takuji Nishimura. It has an extremely long period and became the default in many programming languages, although it is not suitable for security.</p>

<h3>The security era</h3>
<p>As the internet grew, unpredictability became a matter of protecting secrets. Encryption keys, session tokens and passwords all depend on numbers that attackers cannot guess. Operating systems began gathering entropy from hardware events, such as timing between keystrokes, disk activity and dedicated hardware random sources, and feeding it into cryptographically secure generators. Weak randomness has been the cause of real security failures, which is why modern software relies on the operating system's secure source.</p>

<h3>Randomness in your browser</h3>
<p>Today, a web page can ask the browser for secure random values through the Web Crypto API. That is what Randomly uses, along with a technique called rejection sampling to ensure every number in your range has an equal chance. What once required a printed book of digits is now a single button on your phone. You can read how it works in <a href="/articles/how-random-number-generators-work/">How Random Number Generators Work</a>.</p>

<h3>Why the history matters</h3>
<ul>
<li>People have always wanted a fair way to settle choices without bias.</li>
<li>Good randomness has taken centuries of mathematics and engineering to achieve.</li>
<li>The tools keep evolving, but fairness, transparency and unpredictability remain the standards.</li>
</ul>
<p>Whenever you use chance to decide something, you are taking part in a very old tradition. Try the <a href="/">generator</a> yourself, or compare real dice with the <a href="/dice/">3D dice roller</a>.</p>
""",
    ["true-random-vs-pseudo-random", "how-random-number-generators-work", "dice-probability-explained"],
)
