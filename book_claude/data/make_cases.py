"""Draw the blind cases of the book by chance and save them in cases.csv.

You do not need to run this. It is here to show that nobody picked flattering charts. The rules were written before
the draw, and the draw was made once, with seed 1:

    1. Inside one chapter, every case is a different market. All 18 markets have the same chance.
    2. Every day has the same chance, if the market has at least 1,250 trading days (about five years) before it
       and 260 trading days (about one year) after it.
    3. Two cases from the same market are at least 504 trading days (about two years) apart.
"""
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
CASES = {1: 10, 6: 3, 8: 10, 14: 5, 20: 11}          # chapter: number of cases
BEFORE, AFTER, APART = 1250, 260, 504

WARNING = """\
# SPOILER WARNING. This file holds the market and the date of every blind chart in the book.
# Close it now if you have not finished the book. The notebooks read it for you and hide the answers
# until you have decided. Knowing the answers takes away the only practice that a book can offer.
#
# Drawn by chance with a fixed seed. See make_cases.py for the rules.
"""

if __name__ == "__main__":
    markets = pd.read_parquet(HERE / "markets.parquet")
    chance = np.random.default_rng(seed=1)
    used = {name: [] for name in markets}               # day numbers already taken in each market
    rows = []
    for chapter, how_many in CASES.items():
        for number, name in enumerate(chance.choice(markets.columns, how_many, replace=False), start=1):
            days = markets[name].dropna().index
            allowed = [d for d in range(BEFORE, len(days) - AFTER) if all(abs(d - u) >= APART for u in used[name])]
            day = int(chance.choice(allowed))
            used[name].append(day)
            rows.append({"chapter": chapter, "case": number, "market": name, "date": days[day].date()})

    with open(HERE / "cases.csv", "w") as file:
        file.write(WARNING)
        pd.DataFrame(rows).to_csv(file, index=False)
    print(f"Saved {len(rows)} cases")
