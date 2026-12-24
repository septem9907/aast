# Learning plan: The Art and Science of Trading

A plan for studying Robert Carver's book with the 18 notebooks in this repo. Each notebook converts one of the book's spreadsheets, explains its logic, and ends with exercises.

> This plan is based on the book's [information page](https://www.systematicmoney.org/art-and-science-information) and the spreadsheets, not the full text. Where a notebook says "check in the book", the spreadsheet alone was not enough to be sure. The examples are for learning and are not investment advice.

## Start here

```bash
uv run jupyter lab
```

Open `notebooks/` and work in number order. Run the cells from top to bottom, then change the numbers and run them again.

**Want the ideas explained first?** [`book/`](book/README.md) is a study book with one chapter for each of the 16 chapters. It explains why each rule exists, in plain words with worked examples. Read a chapter there, then run its companion notebook here.

## The big idea

**How you choose trades can be art, science or both. How you manage them must follow rules.**

```
 opening method          fixed rules
 (art or science)        (always science)

 forecast  ──►  position size  ──►  stop loss  ──►  journal
 "what and when"  "how much"        "when to get out"  "did it work?"
                      ▲
          costs set the speed limit
```

Six formulas carry most of the book:

| Idea | Formula | Notebook |
|---|---|---|
| Growth after volatility drag | CAGR ≈ SR × risk − ½ × risk² | 01, 10 |
| How much risk to take | risk target = expected Sharpe ratio | 10 |
| Position size | account × risk target ÷ instrument risk | 10 |
| Speed limit | trading costs ≤ ⅓ of expected growth | 10 |
| Stop distance | fraction (from trading speed) × daily price stdev | 10 |
| Diversification | multiply by the IDM | 12 |

## The plan

The suggested pace is one stage a week. Move on when you can do the "ready when" task without looking, not when the week ends.

### Stage 1: Foundations
**Read:** Introduction, chapters 1, 3 and 4 · **Run:** 01, 02, 03

Learn to measure return, risk and cost.

**Ready when** you can take any price series and explain its annual volatility, and list the fixed, position and trading costs of your own broker.

### Stage 2: Your first forecast
**Read:** chapters 2 and 5 · **Run:** 04, 05

Turn an opinion about price into a number where ±10 is typical.

**Ready when** you can explain why the price change is divided by volatility, and why a slower rule costs less.

### Stage 3: A complete strategy ⭐
**Read:** chapters 6, 7 and 8 · **Run:** 10

The core of the book. Take two weeks if you need them, because every later chapter only modifies this one.

**Ready when** you can fill in the chapter 8 plan for an instrument you choose, using your real costs, and explain every line of it.

### Stage 4: Diversify
**Read:** chapters 9, 10 and 11 · **Run:** 11, 12, then 06–09, then 13

First more instruments, then more methods. Notebooks 06–09 are the extra opening methods, so do them just before combining methods in 13.

**Ready when** you can explain why the IDM is applied twice, and why three trend methods diversify less than one trend method plus one value method.

### Stage 5: Manage open trades
**Read:** chapters 12, 13 and 14 · **Run:** 14, 15, 16

Three refinements: adjust for changing risk, exit on the forecast, and trade continuously.

**Ready when** you can say what each one adds, what it costs, and which you would leave out at first.

### Stage 6: Measure yourself
**Read:** chapters 15 and 16 · **Run:** 17, 18

Keep a journal, and learn how little a short track record proves.

**Ready when** you can explain why 300 overlapping daily observations are really only about 10.

### Final project: paper trading
1. Write a one-page plan with the chapter 8 structure: instrument, method, risk target, costs, maximum trades, stop fraction.
2. Trade it on paper for two to three months and record every decision in a journal like notebook 17.
3. Review it by asking **"did I follow the plan?"** before "did I make money?". That is too short a time to judge profit.

## If you are short of time

Do **01 → 02 → 05 → 10 → 17**. That covers one complete, simple strategy.

## Errors found in the spreadsheets

If you also use the original files, watch for these. The notebooks show the original result and the corrected one.

| Spreadsheet | Problem | Effect |
|---|---|---|
| Method three | From row 73, the "16 and 64 day" averages use 2 and 8 days, and every row uses the fast scalar | The slow forecast is wrong |
| Chapter fourteen | The buffer reads an empty cell (`F88` instead of `F81`) | It always says to trade |
| Chapter twelve | The rounding check reads empty cells and leaves out FX | It always rounds down |
| Regression | "30 days ahead" is really 27 | Small change in the result |
| Method four | Share volatility uses all history, index volatility uses 21 days | Small change; opposite signal on 6% of days |
| Chapters 8, 9, 11, 12, 13, journal | Maximum share price divides by FX instead of multiplying | Wrong unless FX is 1 |
| Chapter fourteen | The example trades 12 times a year against a limit of 11.9, with no warning | Slightly breaks its own rule |

Two points to **check in the book**, because they may be deliberate:
- Notebook 02: is slippage per order the full spread or half of it?
- Notebook 04: does one "trade" mean one sign change, or a full round trip?

## What is in this repo

| Path | Contents |
|---|---|
| `notebooks/` | The 18 notebooks |
| `book/` | A study book in 16 chapters that explains the ideas |
| `data/` | Price and forecast series from the spreadsheets, as Parquet |

### Optional: check against the original spreadsheets

The original spreadsheets are not included here. The notebooks run without them and skip the "Check against the spreadsheet" step. If you own the book, download the files from the book's [resources page](https://www.systematicmoney.org/aast-resources) into a `spreadsheets/` folder, using the file name given at the top of each notebook.

The original spreadsheets are © Robert Carver 2026, shared under the [GPL v3](https://www.gnu.org/licenses/gpl-3.0.en.html). The notebooks are edited versions under the same licence.
