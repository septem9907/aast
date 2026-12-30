# Learning the art and science of trading, with Python

A self-study course in Jupyter notebooks. It began with the spreadsheets behind Robert Carver's book [*The Art and Science of Trading*](https://www.systematicmoney.org/art-and-science-of-trading) and grew into three parts that you can use together or on their own.

| Part | What it is | Choose it if you want to |
|---|---|---|
| [`notebooks/`](LEARNING_PLAN.md) | 18 short notebooks that rebuild the spreadsheets in Python and point out the errors found in them | see how each number is calculated |
| [`book/`](book/README.md) | *Trading by Rules, with Python*: 16 chapters that follow the contents of Carver's book, mostly with simulated markets | understand why each rule exists |
| [`book_claude/`](book_claude/README.md) | *The Thin Edge*: 20 chapters with 18 real futures markets. You decide first, and then you see the evidence | practise making decisions |

**Where to start:** the [learning plan](LEARNING_PLAN.md) combines `notebooks/` and `book/` in six stages. *The Thin Edge* is separate, and you can read it before or after them.

You can read everything here without running it, because the notebooks are saved with their results. The only results left out are the answers to the hidden charts in *The Thin Edge*.

## Run it yourself

You need [uv](https://docs.astral.sh/uv/). It installs Python and all packages the first time you use it.

```bash
uv run jupyter lab
```

`notebooks/` and `book/` work straight away. *The Thin Edge* also needs a price file, which is not included because the raw prices may belong to others. Put a copy of [pysystemtrade](https://github.com/pst-group/pysystemtrade) next to this folder, and build the file once:

```bash
uv run python book_claude/data/make_data.py
```

If your copy is somewhere else, add its path to the end of the command.

## Good to know

- **Do not open `book_claude/data/cases.csv`** before you have finished *The Thin Edge*. It names every hidden chart.
- **The original spreadsheets are not included.** Without them, `notebooks/` still runs but skips its last check. If you then save a notebook, "All values match the spreadsheet" is replaced by "check skipped". The [learning plan](LEARNING_PLAN.md#optional-check-against-the-original-spreadsheets) says where to get the files.

## What else is here

| Path | Contents |
|---|---|
| [`data/`](data/) | Price and forecast series from the spreadsheets, as Parquet files |
| [`book/toolkit.py`](book/toolkit.py) | The formulas, market simulator and backtest used by `book/` |
| [`tests/`](tests/) | Tests for the toolkit |
| [`BOOK_PLAN.md`](BOOK_PLAN.md), [`book_claude/PLAN.md`](book_claude/PLAN.md) | The plans from which the two books were written |

Run the tests with:

```bash
uv run python -m unittest discover -s tests
```

## Please note

This is for learning only and is not investment advice. Trading can lose you money.

The two books are independent work. They were written without access to the full text of Carver's book, and any mistakes are their own. The original spreadsheets are © Robert Carver 2026, shared under the GPL v3. This repository is shared under the [GPL v3](LICENSE) too, with no warranty.
