"""Build markets.parquet: 18 futures markets, one column each, all starting at 100.

Run this once, from any folder, before you open the notebooks:

    python book_claude/data/make_data.py                      # expects ../pysystemtrade next to this repository
    python book_claude/data/make_data.py /path/to/pysystemtrade

The original files are only read, never changed. The result stays on your computer and is ignored by git,
because the raw prices may belong to someone else (see section 9 of ../PLAN.md).

How a daily return is made
    return today = change in the back-adjusted price since the last trading day / real price on that last day

A futures contract ends after a few months, so a long history is many contracts glued together. The *back-adjusted*
price removes the jumps at the joins, so its changes are right but its level is not (it can even be negative).
The *real* price has the right level. We need both.

Three choices about the calendar
    1. One price per weekday: the last one recorded on that day.
    2. Saturday and Sunday rows are dropped. Their moves are not lost, they become part of the next weekday's return.
    3. A day without a price stays empty. Nothing is filled in.
"""
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent

MARKETS = {
    "SP500": "S&P 500", "NIKKEI": "Nikkei",
    "US10": "US 10-year bond", "BUND": "German Bund",
    "GOLD": "Gold", "SILVER": "Silver", "COPPER": "Copper",
    "CRUDE_W": "Crude oil", "GAS_US": "Natural gas",
    "CORN": "Corn", "SOYBEAN": "Soybeans", "COFFEE": "Coffee", "SUGAR11": "Sugar", "LIVECOW": "Live cattle",
    "EUR": "Euro", "JPY": "Yen", "GBP": "Pound", "AUD": "Australian dollar",
}


def one_price_per_weekday(prices):
    prices = prices.dropna()
    prices = prices[prices.index.day_of_week < 5]
    return prices.groupby(prices.index.normalize()).last()


def read_market(folder, code):
    adjusted = pd.read_csv(folder / "adjusted_prices_csv" / f"{code}.csv", index_col=0, parse_dates=True)["price"]
    real = pd.read_csv(folder / "multiple_prices_csv" / f"{code}.csv", index_col=0, parse_dates=True)["PRICE"]
    adjusted, real = one_price_per_weekday(adjusted), one_price_per_weekday(real)

    if not real.index.equals(adjusted.index):
        raise ValueError(f"{code}: the two files do not have prices on the same days")
    if (real <= 0).any():
        raise ValueError(f"{code}: a real price is zero or negative, so a percentage return has no meaning")

    returns = adjusted.diff() / real.shift()
    return 100 * (1 + returns.fillna(0)).cumprod()      # only the first day is empty, and it becomes 100


def check(markets):
    """Stop if something looks broken, and print a summary to read with your own eyes."""
    rows = {}
    for name, column in markets.items():
        index = column.dropna()
        returns = index.pct_change().dropna()
        gaps = index.index.to_series().diff().dt.days
        rows[name] = {
            "first day": index.index[0].date(), "last day": index.index[-1].date(), "days": len(index),
            "longest gap (days)": int(gaps.max()), "unchanged": f"{(returns == 0).mean():.1%}",
            "risk a year": f"{returns.std() * 256 ** 0.5:.0%}",
            "worst day": f"{returns.min():.1%}", "best day": f"{returns.max():.1%}",
        }
        assert index.iloc[0] == 100 and (index > 0).all(), name
        assert index.index.is_monotonic_increasing and index.index.is_unique, name
        assert returns.abs().max() < 0.35, f"{name}: a day beyond 35% needs a closer look"
        assert gaps.max() < 20, f"{name}: a gap of 20 days or more needs a closer look"
        assert (returns == 0).mean() < 0.06, f"{name}: too many days without any change"
    print(pd.DataFrame(rows).T.to_string())


if __name__ == "__main__":
    source = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parents[2] / "pysystemtrade"
    folder = source / "data" / "futures"
    if not folder.is_dir():
        sys.exit(f"Cannot find {folder}\nGive the folder of your copy of pysystemtrade as an argument.")

    markets = pd.DataFrame({name: read_market(folder, code) for code, name in MARKETS.items()})
    check(markets)
    markets.to_parquet(HERE / "markets.parquet")
    print(f"\nSaved {HERE / 'markets.parquet'}: {markets.shape[0]:,} days, {markets.shape[1]} markets")
