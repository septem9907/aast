# The Thin Edge

*Learning the art and science of trading by making decisions*

After the strongest six-month rises, a market was higher one month later 55 times in 100. After any month, it was 52 times. That is what a real edge looks like: it is thin. This book is about what to do with that little bit.

It has 20 short chapters. Each one asks you for a decision *before* it explains anything, shows the evidence, mostly from 18 real markets, and ends with one page for your own playbook, a personal book of rules. You need a little Python, or none at all if you only want to read. You need no statistics.

## Read in this order

| Part | Chapters |
|---|---|
| **One: The Game** | [1 Ten Charts](ch01_ten_charts.ipynb) · [2 Who Is on the Other Side?](ch02_the_other_side.ipynb) · [3 What Prices Really Do](ch03_what_prices_do.ipynb) · [4 The Price of Playing](ch04_price_of_playing.ipynb) |
| **Two: The Art of Forming a View** | [5 Where Good Ideas Come From](ch05_good_ideas.ipynb) · [6 Reading a Market](ch06_reading_a_market.ipynb) · [7 Stories, News and Evidence](ch07_stories_and_evidence.ipynb) · [8 Putting a Number on Judgement](ch08_number_on_judgement.ipynb) |
| **Three: The Science of Testing a View** | [9 From Hunch to Rule](ch09_hunch_to_rule.ipynb) · [10 An Honest Test](ch10_honest_test.ipynb) · [11 How Sure Can You Be?](ch11_how_sure.ipynb) |
| **Four: The Bet** | [12 How Much?](ch12_how_much.ipynb) · [13 A Risk You Can Live With](ch13_risk_you_can_live_with.ipynb) · [14 Getting Out](ch14_getting_out.ipynb) · [15 Many Small Edges](ch15_many_small_edges.ipynb) |
| **Five: The Practice** | [16 Two Traders, One Desk](ch16_two_traders.ipynb) · [17 The Mind Under Pressure](ch17_mind_under_pressure.ipynb) · [18 A Trading Day](ch18_trading_day.ipynb) · [19 Learning From Your Own Record](ch19_own_record.ipynb) |
| **Six: The Whole** | [20 The Final Case](ch20_final_case.ipynb) |

One chapter takes about half an hour. One or two a week is a good speed, because the exercises need time.

## Two ways to read

**Only read.** Open the notebooks here or on GitHub. The charts and results are saved on the page. Write your decisions on paper. The answers to the hidden charts in chapters 1, 8, 14 and 20 are *not* saved, so nobody sees them by accident. The same is true for what happens to the market in the final case of chapter 20. To see them you have to run the notebooks.

**Read and run.** You need Python with `numpy`, `pandas`, `pyarrow`, `matplotlib` and Jupyter, and the price file (see below). Run each notebook from this folder, from top to bottom. Each notebook stands alone.

> **Please do not open `data/cases.csv` before you have finished chapter 20.** It holds the names and dates of all hidden charts. They are the only real practice that a book can offer.

## The price file

The prices are not part of this repository, because the raw data may belong to others. You can build the file yourself in two steps:

1. Get a copy of the open-source project [pysystemtrade](https://github.com/pst-group/pysystemtrade), next to this repository's folder or anywhere else
2. Run `python data/make_data.py` in this folder. If your copy is somewhere else, add its path: `python data/make_data.py /path/to/pysystemtrade`

This writes `data/markets.parquet`: daily prices of 18 futures markets, from 1970 to March 2024 at the longest. Chapter 2 explains what a future is. A newer copy of pysystemtrade may contain other prices. Then your numbers can differ a little from the text.

`data/make_cases.py` shows how the hidden charts were drawn by chance. You do not need to run it.

## What to expect, and what not

- Nearly all results are **before costs**, on markets that still exist today. Real results would be worse. Each chapter says what is included.
- Every important claim has a label: **Shown here**, **Widely found**, **Disputed** or **My view**.
- Lena and Omar are invented. So is the journal in chapter 19. The prices are real, and simulations are marked as such.
- [PLAN.md](PLAN.md) is the plan from before the book was written. Some of its numbers were quick first drafts. Where the plan and a chapter differ, the chapter is right.
- This is a book about thinking. It is not personal investment advice.

The other book in this repository, in the folder [`book`](../book), covers similar ground in another way. You can read the two in any order.
