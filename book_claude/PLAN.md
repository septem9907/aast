# The Thin Edge: book plan

*Working subtitle: learning the art and science of trading by making decisions*

**Status:** plan only. No chapter is written yet. The next session writes the data file and Part One, then stops for feedback.

---

## 1. The book in one page

**What I believe.** Most trading books teach either stories (the art) or formulas (the science). Both skip the hardest fact. I tested it on 18 real markets, with up to 54 years of prices each:

| Situation | How often the price was higher one month later |
|---|---|
| Any month | 52 times in 100 |
| After the strongest six-month rises | 55 times in 100 |
| After the strongest six-month falls | 47 times in 100 |

That is what a *real* edge looks like. It is **thin**. Everything else in trading follows from this one fact:

- Because edges are thin, you must know **where to look** for them. That is the art.
- Because luck can hide or imitate a thin edge, you must **test** it. That is the science.
- Because you will be wrong almost half of the time, you must **bet** in a way that survives it.
- Because you need hundreds of decisions before a thin edge shows, you must **behave** the same way every time.

**How the book teaches it.** Science can be explained. Judgement cannot: it has to be *practised, with feedback*. So the reader makes a decision at the start of every chapter, before the explanation, and the book keeps score. The first chapter gives the reader ten real charts without names or dates. The last one gives ten more.

**An honest limit.** No book can teach *all* the art and science of trading. This one aims to make the reader able to form a view, test it, size it, manage it, and learn from the result. The last chapter lists what it leaves out and where to go for it.

## 2. How it differs from `book/`

| | `book/` (written already) | `book_claude/` (this plan) |
|---|---|---|
| Structure | Carver's 5 parts and 16 chapters | The path of one decision: view, test, bet, practice |
| The art | Three chapters touch it | Four full chapters, plus practice in every chapter |
| The reader | Reads, then runs code | Decides first, then reads |
| Data | Mostly simulated, one real year | 18 real markets, up to 54 years. Simulation only when we need to know the truth |
| Code | Uses `toolkit.py` | Each notebook stands alone. No helper module |
| Result for the reader | A trading plan | A personal playbook, one page from each chapter |

The two books can be read in either order. This one does not copy text from `book/`, and it does not claim to describe Carver's book.

## 3. Who it is for, and what they can do at the end

**The reader** knows some Python and is new to trading, or trades already without a method. English may be their second language. No statistics is assumed.

At the end the reader can:

1. Describe a market in plain words without predicting it
2. Write a trading idea on one page, including what would prove it wrong
3. Put an honest probability on an opinion, and measure how honest it was
4. Turn an idea into a rule, and test it without fooling themselves
5. Choose a bet size that survives bad luck, and an exit that fits the reason for the trade
6. Decide when to follow a rule and when to overrule it
7. Review their own record and tell skill, luck and mistakes apart

Each ability is checked in the final case in chapter 20.

## 4. What makes it work

**1. Decide first.** Every chapter opens with a real situation and a question. The reader changes one line, such as `my_answer = 0.5`, before reading on. A wrong answer given first is remembered much longer than a right answer that was only read. The notebook also runs with the default answers.

**2. Blind cases.** Real charts, scaled to start at 100, with names and dates hidden until the end. This is the closest thing to experience that a book can offer. Answers are scored with the **Brier score** (the average squared distance between your probability and what happened), so being *honestly unsure* beats being boldly wrong.

**3. Two voices.** Two invented traders share a desk. **Lena** is the artist: she reads, listens and senses when something has changed. **Omar** is the scientist: he counts. Each is sometimes right and sometimes badly wrong, and they need each other by the end. They get a short scene at the start of a chapter, never more than 150 words, and never deliver formulas.

**4. The playbook.** Every chapter ends with one page for the reader to fill in. Twenty pages make a complete personal playbook.

**5. Honest labels.** Every important claim is marked as one of these:

| Label | Meaning |
|---|---|
| **Shown here** | You can run the evidence in this notebook |
| **Widely found** | Many studies agree, with a source |
| **Disputed** | Serious people disagree |
| **My view** | The author's opinion |

## 5. A sample of the voice

> **Ten charts**
>
> Before I explain anything, please make ten decisions.
>
> Below are ten real markets. I have hidden their names and dates, and I will tell you later what they were. For each one, write down how likely you think it is that the price was higher one month later. Write 0.9 if you are nearly sure that it rose, 0.1 if you are nearly sure that it fell, and 0.5 if you have no idea.
>
> Take your time. There is no trick.
>
> *(ten charts, ten numbers to fill in)*
>
> Most people write numbers like 0.7 and 0.8. Some charts look so clear that 0.9 feels careful.
>
> Now the uncomfortable part. I took 18 markets and up to half a century of prices, and counted. A month later the price was higher 52 times out of 100. After the strongest rises, the kind of chart that made you write 0.9, it was 55 times.
>
> So the best honest answer to every one of those ten charts was somewhere between 0.47 and 0.55. Not because you are bad at this. Because that is all there is.
>
> This book is about what to do with that little bit.

## 6. The chapters

20 chapters in 6 parts. For each: the decision that opens it, the ideas, the evidence, and the playbook page.

### Part One: The Game
*Why is this so hard, and why might it be possible at all?*

**1. Ten Charts**
- *Decide:* the probability of a rise for ten blind charts
- *Ideas:* thin edges, base rates, the Brier score, trading against investing
- *Evidence:* the 52 / 55 / 47 table, built step by step. The reader's score against someone who always says 0.52
- *Playbook:* my first score, why I want to trade, and what I can afford to lose

**2. Who Is on the Other Side?**
- *Decide:* somebody is happy to sell you exactly what you want to buy. Why?
- *Ideas:* hedgers, investors, dealers and speculators. The three honest reasons to be paid: carrying a risk others do not want, their mistakes, and giving them a service. Why trading is worse than a zero-sum game after costs. The index fund as the opponent to beat
- *Evidence:* what simply holding each of the 18 markets paid. Some paid well, some nothing
- *Playbook:* "The person who pays me is …, because …"

**3. What Prices Really Do**
- *Decide:* how many days in 1,000 are "impossible" according to the bell curve?
- *Ideas:* returns, volatility, fat tails, calm and wild periods. Direction is nearly unpredictable, size is not
- *Evidence:* about 4 days in 1,000 go beyond four typical moves, where the bell curve allows 0.06. One day in October 1987
- *Playbook:* a character sheet for my market: typical day, typical month, worst day, longest wait

**4. The Price of Playing**
- *Decide:* three traders with equal skill and different speed. Who ends up richest?
- *Ideas:* spread, fees, tax and slippage. Edge per trade against cost per trade. Why the same small edge is worthless in a day and useful in a month
- *Evidence:* average gain of a trend signal over 1, 5, 21 and 63 days (0.03%, 0.14%, 0.53%, 1.42% for a market with 16% risk), next to realistic costs
- *Playbook:* my cost per trade, and the shortest holding time I can afford

### Part Two: The Art of Forming a View
*Where do good ideas come from, and how sure may I be?*

**5. Where Good Ideas Come From**
- *Decide:* six trading ideas in one line each. Which two deserve your time?
- *Ideas:* curiosity as a habit, observation before opinion, and "because … therefore … unless …". Four sources of edge: risk, behaviour, constraints and information. Why a good story is not yet a reason
- *Evidence:* two of the six ideas followed through on real data. One that sounds clever fails: betting against the last five days' move lost money in these markets
- *Playbook:* my first one-page thesis

**6. Reading a Market**
- *Decide:* describe three blind charts in three words each, before seeing how someone else does it
- *Ideas:* description before prediction. Three zooms: years, months, days. Trend, range, stretch, calm or wild, alone or with others. What charts can show and what we only imagine in them
- *Evidence:* real charts mixed with random ones. What followed calm periods and wild ones
- *Playbook:* my five-line market description

**7. Stories, News and Evidence**
- *Decide:* you are given a convincing story and its chart, from a famous moment. Buy, sell or wait?
- *Ideas:* what is already in the price. The outside view first ("how often does this work?"), then the inside view ("why is this time special?"). Looking for the best argument against yourself. The pre-mortem: "it is a year later and I was wrong. What happened?"
- *Evidence:* "It has gone up too much." After the largest one-year rises, prices were higher a year later 59 times in 100, against 53 after ordinary years. A fall larger than a typical year's move followed 17 times in 100, against 20 after ordinary years. So the popular warning is weak, but the danger never goes away
- *Playbook:* what would prove me wrong, written before I buy

**8. Putting a Number on Judgement**
- *Decide:* ten new blind charts, now with the base rate next to them
- *Ideas:* calibration. Moving from the base rate in small steps. Updating by hand with simple counting (Bayes without the formula first). From a probability to a forecast strength
- *Evidence:* the reader's own calibration chart. The cost of overconfidence, shown with two simulated forecasters of equal knowledge
- *Playbook:* my calibration log

### Part Three: The Science of Testing a View
*Is it true, or did I only want it to be true?*

**9. From Hunch to Rule**
- *Decide:* you have judged many charts by now. Write the rule you were secretly using
- *Ideas:* making a hunch precise. Trend, value and reversal as three families. Building one simple trend rule from nothing. What gets lost when a feeling becomes a rule
- *Evidence:* the six-month trend rule made money before costs in all 18 markets, but its average Sharpe ratio was only about 0.3
- *Playbook:* my rule in one sentence that a stranger could follow

**10. An Honest Test**
- *Decide:* twelve versions of a rule, tested on the first half of history. Which one do you take into the second half?
- *Ideas:* seeing the future by accident. Costs. Choosing the winner after the race. Markets that disappeared. Counting your attempts
- *Evidence:* the best of 12 versions scored 0.70 in the first half and 0.13 in the second. The average version scored 0.17. The book's own cheating is listed too: I chose these 18 markets knowing that they still exist
- *Playbook:* a test log with the number of attempts

**11. How Sure Can You Be?**
- *Decide:* a trader shows you three good years. Do you give them your savings?
- *Ideas:* luck shrinks with the square root of time. Bootstrapping, explained as "shuffling history". Edges that fade. Making decisions without certainty
- *Evidence:* you need roughly 2,900 blind charts to tell a true 54.7% from a base rate of 52.1%. The trend portfolio by decade: 1.5 in the 1970s, 0.5 to 0.6 since 2010
- *Playbook:* what evidence would change my mind, in both directions

### Part Four: The Bet
*I may be right. How do I survive being wrong?*

**12. How Much?**
- *Decide:* a coin lands heads 60% of the time. How much of your money do you bet on each throw?
- *Ideas:* the best bet size, volatility drag, and why half of the best is better. A good idea with a bad size
- *Evidence:* the coin game. Then the S&P 500 since 1982: 1× grew 7.5% a year, 2× grew 11.3%, 3× only 9.9%, and 4× lost everything on one day in 1987
- *Playbook:* my bet size, and the size that would ruin me

**13. A Risk You Can Live With**
- *Decide:* choose the worst fall you would accept. Then see how often it happens
- *Ideas:* choosing the risk first and letting it decide the money. Position size from volatility. Limits for what volatility cannot see. Falls in depth *and in time*
- *Evidence:* the yearly risk of a fixed position ranged from 5% to 35%, and of a sized one from 14% to 23%. The S&P 500 future once fell 63%, and its longest wait for a new high was more than 13 years
- *Playbook:* my risk target, my limits, and my sleep test

**14. Getting Out**
- *Decide:* you are in five blind trades. Hold or sell?
- *Ideas:* an exit must match the reason for entering: the reason has gone, the price proves me wrong, or time is up. Trailing stops. Why quick profits are expensive for trend followers
- *Evidence:* the same entries with different exits. Reason gone 0.33, very wide stop 0.31, tight stop 0.17, quick profit target 0.16 (Sharpe ratios before costs)
- *Playbook:* my exit, written next to my reason

**15. Many Small Edges**
- *Decide:* choose four of eight markets for one portfolio
- *Ideas:* diversification across markets, methods and speeds. Correlation, and what happens to it in a crisis. Why this is the nearest thing to a free lunch
- *Evidence:* one trend rule scored about 0.3 per market and about 1.0 across all 18, before costs. In the 2007 to 2009 crisis, the S&P 500 lost 53% while the trend portfolio gained
- *Playbook:* my list of markets, and why each one is different

### Part Five: The Practice
*I know what to do. Can I do it on a bad Tuesday?*

**16. Two Traders, One Desk**
- *Decide:* the rule says buy. Everything you feel says no. What now?
- *Ideas:* where judgement adds something (new facts, broken data, a changed world) and where it destroys (boredom, fear, a recent loss). Four ways to combine them: a vote, a veto, a size limit, or separate accounts. Overruling only in writing
- *Evidence:* how good your overrides must be. If the rule is right 55% of the time, overrides must beat 55%, or they cost you money
- *Playbook:* my rules for breaking my rules

**17. The Mind Under Pressure**
- *Decide:* a sequence of eight bets with wins and losses. What do you do after each?
- *Ideas:* loss aversion, overconfidence, revenge, fear of missing out, and stories we tell ourselves. Changing the surroundings instead of trusting willpower. "If … then …" plans
- *Evidence:* bad runs are normal. The trend portfolio, one of the best results in this book, lost money in 40% of all months, lost seven months in a row, and once needed almost four years to reach a new high
- *Playbook:* my three most likely mistakes, and an "if … then …" plan for each

**18. A Trading Day**
- *Decide:* the price is racing away from you. Which order do you send?
- *Ideas:* order types in plain words. A 15-minute routine. A checklist before every order. What to do with news, mistakes and broken connections. Doing nothing as a skill
- *Evidence:* the same rule followed daily, weekly and monthly, after costs
- *Playbook:* my routine and my checklist

**19. Learning From Your Own Record**
- *Decide:* twelve trades from a journal. Which was the *best decision*?
- *Ideas:* decision quality against result. A decision journal. Scoring forecasts, overrides and exits separately. When to change something, and when to stop
- *Evidence:* a small journal written by hand, reviewed step by step. A mistake that made money
- *Playbook:* my review dates and my stopping rule

### Part Six: The Whole
**20. The Final Case**
- *Decide:* one hidden market, twelve months, eight decisions: describe it, form a view, give a probability, test it, size it, manage it, close it, review it
- *Then:* ten last blind charts, scored next to the ten from chapter 1. The names and dates of all cases are revealed
- *What we compare:* not whether the reader became a prophet. Whether they became **honest about what they do not know**
- *Playbook:* all pages put together, a 90-day programme on paper, and what this book did not teach: options, short selling in practice, machine learning, company valuation, tax, and high-speed trading

## 7. Every chapter follows the same path

1. **A scene** with Lena and Omar, up to 150 words
2. **Your decision.** The reader answers before reading on
3. **The idea** in plain words, with an everyday picture
4. **By hand:** a small example with round numbers
5. **The evidence:** what real markets did, and how to read the chart
6. **Where it breaks:** the limits, and the best argument against it
7. **Art and science:** what each side adds to this topic
8. **Your playbook page**
9. **Practice:** three to five exercises with folded answers
10. **Sources:** where the idea comes from

## 8. Style rules

These include what we learned from your feedback on the first book.

- **Text leads.** 2,500 to 3,500 words a chapter, and at least 40 words for every line of code
- **Little code.** At most about 60 lines in a chapter, no cell longer than 12 lines, one step per cell, and a sentence before each cell that says what it does
- **Nothing hidden.** Each notebook needs only numpy, pandas, matplotlib and one data file. No helper module
- **Plain English.** Short sentences. Every technical word is explained at first use
- **Every chart** has a "how to read it" paragraph, and a title that says what it shows
- **Every number** in the text matches the output next to it
- **No promises.** Each result says whether costs are included, and whether it is real or simulated
- **Sources are checked** on the web before they are named. Nothing is cited from memory

## 9. The data

**Source.** Daily futures prices from the `pysystemtrade` project in the neighbouring folder, up to March 2024. A *future* is an exchange-traded contract on something like an index, gold or wheat. Its result is close to what you would earn above the interest rate by holding the thing itself. Chapter 2 explains this in one box.

**The 18 markets**, chosen for variety before any chapter was written:

| Group | Markets |
|---|---|
| Shares | S&P 500, Nikkei |
| Bonds | US 10-year, German Bund |
| Metals | Gold, silver, copper |
| Energy | Crude oil, US natural gas |
| Farm products | Corn, soybeans, coffee, sugar, live cattle |
| Currencies | Euro, yen, pound, Australian dollar |

**Files.** `data/make_data.py` reads the original files (from `../pysystemtrade` by default, or from a folder you name) and writes `data/markets.parquet`: one column per market, each starting at 100, about 1 MB. `data/cases.csv` holds the market and date of every blind case, chosen by a random draw with a fixed seed, so that nobody can pick flattering ones. The plan needs 39: ten in chapter 1, three in chapter 6, ten in chapter 8, five in chapter 14, and eleven in chapter 20.

**No spoilers.** A saved notebook shows its results, so a reader could see the answers before deciding. Cells that reveal a blind case are therefore saved **without** output, under the line "Run this cell only after you have decided". `cases.csv` starts with the same warning. All other cells are saved with their results.

**Rights.** `pysystemtrade` is shared under the GPL v3, but its documentation also warns that raw market prices can belong to someone else. So `markets.parquet` will be built on your computer and **ignored by git**. The notebooks are saved with their charts, so they can still be read on GitHub. To run them, a reader needs a copy of `pysystemtrade`, and the README will say how.

**Limits the book must admit.** The markets still exist today, which is a small form of cheating. There are only two share indices and no single companies. The data ends in 2024. Costs are not in the prices.

## 10. What I checked before writing this plan

I ran quick tests so that the chapters are not built on hopes. All numbers in section 6 come from them, except the coin game and the exercises.

- They are **first drafts**: before costs, on markets that I chose, and calculated quickly. The trend results in chapters 9 to 11, 15 and 17 also bet on falling prices. Buying only gave similar results, and each chapter must say which version it shows. The chapters must build every number again, step by step, and use the new one if it differs.
- Ideas that **survived**: thin edges, thin edges adding up across markets, the danger of the best backtest, bet size, the fading of edges, and exits that match reasons.
- Ideas that **did not survive** and are taught as failures: buying short-term losers in these markets, and "it has gone up too much, so it must fall".

## 11. How we write it

**One part per session, and then you read it.** In the first book your best feedback came after eleven chapters. This time it should come after four.

| Session | Work |
|---|---|
| 1 | Data file, blind cases, and Part One (chapters 1 to 4). **Stop for your feedback** |
| 2 | Part Two (5 to 8) |
| 3 | Parts Three and Four (9 to 15) |
| 4 | Parts Five and Six (16 to 20), README, and a full read-through |

**Steps for each chapter**

- [ ] Run the evidence first, and write the text around what it really shows
- [ ] Write the whole notebook in reading order
- [ ] Run it in a fresh kernel. Every number in the text must match. Then clear the cells that reveal blind cases
- [ ] Look at every chart
- [ ] Read the finished text once from top to bottom for order and flow

**Who does what.** Opus writes everything, checks everything, and is responsible for the result. Haiku does the git operations. Sonnet does a first proofread. Opus checks both against the files. Everything happens on `develop`. Nothing is pushed or merged without your decision.

**Lessons from the first book**

- Notebooks can run without errors and still be wrong. One had lost a chart, and only reading it showed that.
- Simulations can lie. A flaw in ours made ten copies of one market look diversified. If a result is surprising, look for the mistake first.
- A rule stated in two chapters must have the same numbers in both.

**A part is finished when** its notebooks run in a fresh kernel, the numbers match, the charts have been looked at, the links work, the style limits in section 8 hold, and the reader can do what section 3 promises for it.

## 12. Choices you can change

I made these decisions so that the next session can start. Each is easy to change now and harder later.

| Choice | My decision | The alternative |
|---|---|---|
| Real data from `pysystemtrade` | Yes, kept out of git | Simulated markets only: simpler, but the art cannot be practised on real cases |
| Lena and Omar | Yes, in short scenes | No characters: drier, slightly shorter |
| Length | 20 chapters, about 60,000 words | A 12-chapter version: Parts One to Four, plus the final case |
| Market type | Mostly futures data, explained for people who buy ETFs and shares | Shares and ETFs only: we would need a new data source |
| Language | Plain English | Another language, or two |
