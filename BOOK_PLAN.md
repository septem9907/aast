# Book plan

**Goal:** a readable Python study book that follows the 5 parts and 16 chapters of Robert Carver's *The Art and Science of Trading*, with one Jupyter notebook per chapter, so that the ideas behind the existing `notebooks/` become easier to understand.

**Working title:** *Trading by Rules, with Python*. It is a companion to Carver's book, not a copy or a replacement.

## What the reader needs

The existing notebooks each convert one spreadsheet. They show **how** to calculate something. The book adds what is missing between them:

- **Why** each rule exists, in plain language, with the chapters connected into one story
- **Evidence**: small experiments that show what happens if you break the rule
- **Practice**: exercises with answers

| | `notebooks/` | `book/` |
|---|---|---|
| Unit | one spreadsheet | one chapter |
| Question | How is this number calculated? | Why does this rule exist, and when does it matter? |
| Data | the spreadsheet's example | real series in `data/`, plus simulated markets |
| Exercises | questions only | questions with answers |

## Sources and honesty rules

What was available: the public [information page](https://www.systematicmoney.org/art-and-science-information) (preface and table of contents), and the author's GPL v3 spreadsheets as converted in `notebooks/`. **The full text of the book was not available.**

1. All prose is original. Chapter titles follow the public table of contents; nothing is copied from the book.
2. A formula or table from the spreadsheets is called "the spreadsheet's". General trading knowledge and this book's own experiments are not presented as Carver's words.
3. Where the spreadsheets leave a question open, the chapter says so and says "check in the book".
4. Every simulated chart or result says it is simulated. A simulation shows how a rule behaves, never that a method will make money.
5. Each chapter carries an attribution and GPL v3 note, and the book says it is not investment advice.

## Files

| Path | Purpose |
|---|---|
| `book/README.md` | Introduction, contents by part, how to read, sources |
| `book/ch01_…ipynb` to `book/ch16_…ipynb` | The chapters, saved with their outputs |
| `book/toolkit.py` | Functions reused by later chapters. Each is explained in the chapter that introduces it |
| `tests/test_toolkit.py` | Checks the toolkit against values already matched to the spreadsheets |
| `LEARNING_PLAN.md` | Add one short pointer to the book |

The chapters are in one flat folder so that `import toolkit` works without path tricks. No new dependencies. `notebooks/`, `data/` and `spreadsheets/` are not changed.

## Chapters

### Part One: Getting Ready to Trade

| | Chapter | Question it answers | Main experiments |
|---|---|---|---|
| 1 | Initial Choices | What should I trade, where, and with how much? | Why most traders lose: costs against luck. Broker cost by account size. Risk of index, share and crypto. Smallest useful account |
| 2 | Opening Methods | What makes a usable reason to buy? | Real chart hidden among random ones. Trend and mean reversion. Best of 200 useless rules |
| 3 | Costs | What will trading really cost me? | Fixed, position and trading costs for three products. Minimum commission. Half or full spread |
| 4 | Expected Returns, Trading Speed and Position Sizing | How much risk, and how many trades, can I afford? | Volatility drag and the best risk level. Overconfidence. The speed limit |

### Part Two: Core Trading Rules

| | Chapter | Question it answers | Main experiments |
|---|---|---|---|
| 5 | Forecasting with Opening Methods | How strong is my opinion, on a common scale? | Build method one. Scale to ±10. Score a discretionary view. Speed against N |
| 6 | Position Sizing | How much do I buy? | Equal money against equal risk. Size through changing volatility. Whole shares and FX |
| 7 | Basic Trade Management Rules | When do I get out? | Trailing stop on real prices. Why stop distance depends on speed. Gaps. Re-entry rule |
| 8 | Putting Together a Trading Strategy | What does the whole plan look like? | A complete plan. A backtest with costs. How often a good strategy has a losing year |

### Part Three: Diversification

| | Chapter | Question it answers | Main experiments |
|---|---|---|---|
| 9 | Trading by Substituting Instruments from a Pool | Which instrument now? | Time in the market against pool size, with correlation. One instrument against a pool |
| 10 | Trading with a Portfolio | How much more can I do with several positions? | IDM from first principles. Why it is used twice. When correlations jump |
| 11 | Trading with Multiple Opening Methods | How do I combine opinions? | All five methods. Correlation between methods. The shrinking average forecast. Adding your own view |

### Part Four: Advanced Trade Management

| | Chapter | Question it answers | Main experiments |
|---|---|---|---|
| 12 | Adjusting Positions and Stops When Risk Changes | What if the market changes while I hold? | Risk with and without adjusting. Buffer width against number of trades |
| 13 | Using Forecast-Based Stop Losses | Should my reason for buying also tell me to sell? | Two exits in fast and slow trends. Why trailing stops do not suit mean reversion |
| 14 | Continuous Trading | Can position size follow my conviction every day? | Yes/no against continuous positions. Costs. Rounding in small accounts |

### Part Five: Journalling and Analysis

| | Chapter | Question it answers | Main experiments |
|---|---|---|---|
| 15 | Journalling and Basic Analysis | Did I follow my plan? | Build a journal. Automatic rule checks. Win rate against payoff |
| 16 | Performance Analysis | Do I have skill, or was I lucky? | Uncertainty of a Sharpe ratio. Alpha and beta. Overlapping data. What next |

## Chapter template

1. Title, the question, what you will learn, companion notebook, sources note
2. Four to six sections: idea in words, then a small piece of code, then what the result means
3. **The rules from this chapter**: a short list to keep
4. **Exercises**, with answers folded under a `<details>` tag
5. A link to the next chapter

**Explanation first** (decided after a review of the first drafts):

- Each concept gets a plain definition, an everyday picture or an example worked by hand, how to read the result, and the common mistakes
- Text leads and code supports it. A code cell does one step, and the text before it says what the step does
- Chapter code stays in the notebook where the reader can see it. No helper module for simulations or charts
- `toolkit.py` holds only formulas that an earlier chapter explains, and the two tools that every later chapter needs: the simulator and the backtest

Style: short sentences and plain English for a reader who knows some Python. Explain each finance term at first use. Reuse the charts' look from `notebooks/`. Fix random seeds. Each chapter should run in under a minute.

## Toolkit

Signatures that chapters rely on (all proportions are fractions, so 20% is `0.2`):

```python
daily_stdev(price, window=21) -> Series                     # price units, trading days
annual_risk(price, window=21, days=256) -> Series           # fraction a year
growth(sr, risk) -> float                                   # sr*risk - risk**2/2
average_position(risk_target, instrument_risk, limit) -> float
max_trades(net_growth, position, cost_per_order, cost_multiplier=1) -> float
stop_fraction(trades_per_year) -> float                     # the spreadsheet's table
method_one(price, n), method_two(price, n), method_three(price, f) -> Series
method_four(price, index, n=7) -> Series ; method_five(dividend_yield, benchmark)
sign_changes_per_year(forecast) -> float
size_position(account, risk, price, risk_target, limit, fx=1, weight=1) -> (exact, whole)
idm(n, correlation) -> float
simulate_market(years, seed, n=1, sr, vol, trend, trend_days, correlation, vol_swings) -> DataFrame
run_strategy(price, forecast, ..., close_on_forecast=False, buffer=None, continuous=False)
    -> (daily_returns, trades)
```

`run_strategy` decides with yesterday's data and trades at today's close, so it cannot look ahead. Chapter 8 builds the basic version by hand. Chapters 12, 13 and 14 each switch on one option.

## Who does what

**Opus owns the whole result**, including anything a cheaper model produces.

| Work | Model |
|---|---|
| Plan, all writing, all code, all checking, final decisions | Opus |
| Git operations (branch, commits) | Haiku |
| First-pass proofread for typos, broken links and unclear terms | Sonnet |

- A cheaper model gets exact instructions and a narrow scope.
- Opus checks the real result (the branch, the commit contents, the files), not only the report.
- A proofreader's finding is a claim to check. Opus confirms it and makes the edit.

## Steps

- [x] Create `develop` and save this plan
- [x] `toolkit.py` and its tests, matching values already checked against the spreadsheets
- [x] Part One: chapters 1 to 4
- [x] Part Two: chapters 5 to 8
- [x] Part Three: chapters 9 to 11
- [x] Part Four: chapters 12 to 14
- [x] Part Five: chapters 15 and 16
- [x] `book/README.md` and the pointer in `LEARNING_PLAN.md`
- [x] Expand the explanations in every chapter, after feedback that there was too much code and too little text
- [x] Review and commit on `develop`

## Done means

- All 16 notebooks run from top to bottom in a fresh kernel without errors, using only the committed `data/` files
- Every number in the text matches the output next to it, including the exercise answers
- Every chart has been looked at
- All links between chapters and to `notebooks/` work
- The toolkit tests pass

## Not included

- The glossary, appendices, and separate introduction and epilogue notebooks. The introduction is in the README, and chapter 16 ends with next steps
- Live prices, broker connections or a trading bot
- Pushing to GitHub or merging into `main`, which need your decision
