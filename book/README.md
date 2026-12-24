# Trading by Rules, with Python

A study book in 5 parts and 16 chapters. It follows the table of contents of [*The Art and Science of Trading*](https://www.systematicmoney.org/art-and-science-of-trading) by Robert Carver, and explains each topic in plain words, with small examples you can run and change.

## The idea of the book

Some traders are artists and buy on judgement. Others are scientists and buy on formulas. Both can succeed and both can fail. What separates good traders from bad ones is less how they choose a trade than how they **manage** it: how much they buy, when they sell, how often they trade, and what it costs.

> **Choose trades by art or by science. Manage them by rules.**

Every chapter answers one practical question, and together the answers form a complete trading plan. The first eight chapters build a simple strategy. The other eight improve it and check whether it works.

## Contents

**Part One: Getting Ready to Trade**

| | Chapter | The question |
|---|---|---|
| 1 | [Initial Choices](ch01_initial_choices.ipynb) | What should I trade, where, and with how much money? |
| 2 | [Opening Methods](ch02_opening_methods.ipynb) | What makes a usable reason to buy? |
| 3 | [Costs](ch03_costs.ipynb) | What will trading really cost me? |
| 4 | [Expected Returns, Trading Speed and Position Sizing](ch04_returns_speed_and_sizing.ipynb) | How much risk, and how many trades, can I afford? |

**Part Two: Core Trading Rules**

| | Chapter | The question |
|---|---|---|
| 5 | [Forecasting with Opening Methods](ch05_forecasting.ipynb) | How strong is my opinion, on a scale that everyone shares? |
| 6 | [Position Sizing](ch06_position_sizing.ipynb) | My forecast says buy. How much? |
| 7 | [Basic Trade Management Rules](ch07_trade_management.ipynb) | When do I get out? |
| 8 | [Putting Together a Trading Strategy](ch08_trading_strategy.ipynb) ⭐ | What does the whole plan look like? |

**Part Three: Diversification**

| | Chapter | The question |
|---|---|---|
| 9 | [Trading by Substituting Instruments from a Pool](ch09_instrument_pool.ipynb) | My instrument gives no signal. Is there something better to do than wait? |
| 10 | [Trading with a Portfolio](ch10_portfolio.ipynb) | How much more can I do if I hold several positions at once? |
| 11 | [Trading with Multiple Opening Methods](ch11_multiple_methods.ipynb) | My methods disagree. Which one do I follow? |

**Part Four: Advanced Trade Management**

| | Chapter | The question |
|---|---|---|
| 12 | [Adjusting Positions and Stops When Risk Changes](ch12_adjusting_positions.ipynb) | What if the market changes while I am holding? |
| 13 | [Using Forecast-Based Stop Losses](ch13_forecast_stops.ipynb) | Should my reason for buying also tell me when to sell? |
| 14 | [Continuous Trading](ch14_continuous_trading.ipynb) | Can position size follow my conviction every day? |

**Part Five: Journalling and Analysis**

| | Chapter | The question |
|---|---|---|
| 15 | [Journalling and Basic Analysis](ch15_journalling.ipynb) | Did I follow my plan? |
| 16 | [Performance Analysis](ch16_performance_analysis.ipynb) | Do I have skill, or was I lucky? |

## How to read it

Start Jupyter from the repository folder and open `book/`:

```bash
uv run jupyter lab
```

- **Read in order.** Each chapter uses ideas from the ones before it. If time is short, read chapters 1, 3, 4, 5, 6, 7 and 8. That is a complete strategy.
- **Read the text first.** Most ideas are worked out by hand before any code appears. You can follow the book without understanding every line of Python.
- **Then change something.** Run a chapter from top to bottom, change one number, and run it again. This teaches more than reading twice.
- **Do the exercises.** The answers are folded away at the end of each chapter.
- **Want the original numbers?** Each chapter links to its companion in [`notebooks/`](../notebooks/), which rebuilds the author's spreadsheet cell by cell.

One small file, [`toolkit.py`](toolkit.py), holds the formulas once a chapter has explained them, so that later chapters do not repeat them. It also contains the market simulator and the backtest.

## Why so many simulated markets?

With real prices you never know the truth: did a strategy make money because it was good, or because it was lucky? In a simulation we decide the truth ourselves, and can then watch what a rule does. The simulated markets here contain trends *because we put them there*. They show **how a rule behaves**. They never show that a method will make money.

## What this book is, and what it is not

- **It is a companion, not a copy.** It was written from the public [information page](https://www.systematicmoney.org/art-and-science-information) (preface and table of contents) and from the author's spreadsheets. The full text of his book was not available. All explanations and experiments here are original, and any mistakes are this book's own.
- **Formulas and tables called "the spreadsheet's"** come from those spreadsheets, © Robert Carver 2026, shared under the GPL v3.
- **"Check in the book"** marks a point that the spreadsheets leave open. If you own the original, start there.
- **It is not investment advice.** It is for learning only. Trading can lose you money, and most people who try it do lose.

Shared under the [GPL v3](../LICENSE), with no warranty.
