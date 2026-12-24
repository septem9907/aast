"""Functions shared by the chapters of "Trading by Rules, with Python".

Each function is explained in the chapter named in its docstring.
Proportions are fractions: 20% is written 0.2.

The sizing, cost, stop and forecast formulas follow the spreadsheets by Robert Carver
(c) 2026, GPL v3. The simulator and the backtest were written for this book.
Shared under the GPL v3 with no warranty. Not investment advice.
"""

import math
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

DATA = Path(__file__).resolve().parent.parent / "data"
DAYS = 256  # trading days in a year. 256 is handy because its square root is 16

BLUE, ORANGE, AQUA, GRAY = "#257de0", "#f47230", "#00b894", "#8a8a8a"


def use_style():
    """The chart and table style used in every chapter."""
    pd.set_option("display.max_colwidth", None)
    plt.rcParams.update({
        "figure.figsize": (9, 3.5), "axes.grid": True, "grid.color": "#e8e8e8", "axes.axisbelow": True,
        "axes.spines.top": False, "axes.spines.right": False, "lines.linewidth": 2, "legend.frameon": False,
    })


def load_prices():
    """One year of daily prices for a stock index and one share."""
    data = pd.read_parquet(DATA / "daily_prices.parquet").set_index("date")
    return data.rename(columns={"index_price": "index", "share_price": "share"})


# ---------------------------------------------------------------- risk and growth

def daily_stdev(price, window=21):
    """Typical daily price move, in price units (chapter 4)."""
    return price.diff().rolling(window, min_periods=3).std()


def annual_risk(price, window=21, days=DAYS):
    """Volatility as a fraction of the price, per year (chapter 4)."""
    return price.pct_change().rolling(window, min_periods=3).std() * days**0.5


def growth(sr, risk):
    """Expected yearly growth after volatility drag, before costs (chapter 4)."""
    return sr * risk - 0.5 * risk**2


def average_position(risk_target, instrument_risk, limit):
    """Average position as a fraction of the account (chapter 4)."""
    return min(limit, risk_target / instrument_risk, 1)


def max_trades(net_growth, position, cost_per_order, cost_multiplier=1):
    """Speed limit: spend at most one third of net growth on trading costs (chapter 4)."""
    return max(net_growth, 0) / 3 / position / (2 * cost_per_order * cost_multiplier)


# ---------------------------------------------------------------- forecasts

def to_calendar_days(series):
    """Carry Friday's value over the weekend, so 'N days ago' means calendar days."""
    return series.asfreq("D").ffill()


def method_one(price, n, scalar=13.3):
    """Is the price higher than n calendar days ago? (chapter 5)"""
    p, s = to_calendar_days(price), to_calendar_days(daily_stdev(price))
    return (scalar * (p - p.shift(n)) / (s * n**0.5)).reindex(price.index)


def method_two(price, n):
    """Where is the price in its n-day range? From -20 to +20 (chapter 11)."""
    p = to_calendar_days(price)
    low, high = p.rolling(n).min(), p.rolling(n).max()
    return (40 * (p - low) / (high - low) - 20).reindex(price.index)


def method_three(price, f):
    """Is the f-day average above the 4f-day average? (chapter 11)"""
    p, s = to_calendar_days(price), to_calendar_days(daily_stdev(price))
    gap = p.rolling(f).mean() - p.rolling(4 * f).mean()
    return (12 / (f / 2) ** 0.5 * gap / s).reindex(price.index)


def method_four(price, index, n=7):
    """Has the price lagged its index? Mean reversion (chapter 11)."""
    def move(series):
        p, s = to_calendar_days(series), to_calendar_days(daily_stdev(series))
        return (p - p.shift(n)) / (s * n**0.5)
    return (20 * (move(index) - move(price))).reindex(price.index)


def method_five(dividend_yield, benchmark):
    """Is the dividend yield above a benchmark? (chapter 11)"""
    return 20 * dividend_yield / benchmark - 20


def sign_changes_per_year(forecast):
    """How often the forecast switches between buy and do not buy (chapter 5)."""
    f = forecast.dropna()
    changes = (np.sign(f) != np.sign(f.shift())).iloc[1:].sum()
    return changes / ((f.index[-1] - f.index[0]).days / 365.25)


# ---------------------------------------------------------------- positions and stops

def size_position(account, risk, price, risk_target=0.2, limit=0.8, fx=1.0, weight=1.0):
    """Number of shares as (exact, whole) (chapter 6). fx = price currency per 1 of account currency."""
    exact = account * min(risk_target / risk, limit) * weight * fx / price
    rounded_up = math.ceil(exact)
    fits = rounded_up * price / fx / account <= limit * weight
    return exact, rounded_up if fits else math.floor(exact)


STOP_TABLE = pd.Series({
    1: 24, 1.7: 16, 2.7: 12, 3.6: 10, 4.3: 9, 5.4: 8, 7: 7, 8.8: 6, 11.5: 5, 12: 4.5, 16: 4, 19: 3.5, 23: 3, 29: 2.5,
    37: 2, 49: 1.5, 67: 1, 77: 0.8, 79: 0.75, 92: 0.5, 98: 0.4, 103: 0.3, 109: 0.2, 115: 0.1,
}, name="stop fraction").rename_axis("trades per year")


def stop_fraction(trades_per_year):
    """Stop distance in daily standard deviations, from the spreadsheet's table (chapter 7)."""
    return STOP_TABLE.asof(max(trades_per_year, STOP_TABLE.index[0]))


# ---------------------------------------------------------------- diversification

def idm(n, correlation):
    """Instrument diversification multiplier for n equal positions (chapter 10)."""
    return 1 / (1 / n + (1 - 1 / n) * correlation) ** 0.5


# ---------------------------------------------------------------- simulated markets

def simulate_market(years=10, seed=0, n=1, sr=0.2, vol=0.25, trend=1.0, trend_days=60, correlation=0.0, vol_swings=0.0):
    """Invented daily prices for n instruments, starting at 100 (chapter 7).

    sr          average Sharpe ratio of buying and holding
    trend       strength of slow drifts up and down. 0 means pure chance, so nothing can be predicted
    trend_days  how long a drift typically lasts
    correlation how closely the instruments move together, in daily noise and in trends
    vol_swings  how much volatility itself moves around. 0 means constant
    """
    rng = np.random.default_rng(seed)
    days = int(years * DAYS)

    def slow_wave(persistence, columns=n):
        shocks = rng.normal(size=(days, columns)) * (1 - persistence**2) ** 0.5
        wave = np.empty((days, columns))
        wave[0] = rng.normal(size=columns)
        for t in range(1, days):
            wave[t] = persistence * wave[t - 1] + shocks[t]
        return wave

    shared, own = rng.normal(size=(days, 1)), rng.normal(size=(days, n))
    noise = correlation**0.5 * shared + (1 - correlation) ** 0.5 * own
    trend_memory = math.exp(-1 / trend_days)
    waves = slow_wave(trend_memory)
    if correlation:  # instruments that move together also trend together
        waves = correlation**0.5 * slow_wave(trend_memory, 1) + (1 - correlation) ** 0.5 * waves
    drift = (sr + trend * waves) / DAYS**0.5
    daily_vol = vol / DAYS**0.5 * np.ones((days, n))
    if vol_swings:
        daily_vol = daily_vol * np.exp(vol_swings * slow_wave(math.exp(-1 / 40)) - vol_swings**2)
    returns = np.clip(daily_vol * (drift + noise), -0.9, None)
    dates = pd.bdate_range("2000-01-03", periods=days)
    names = [chr(65 + i) if n <= 26 else f"M{i + 1}" for i in range(n)]
    return pd.DataFrame(100 * np.cumprod(1 + returns, axis=0), index=dates, columns=names)


# ---------------------------------------------------------------- backtest

def run_strategy(price, forecast, fraction=4.5, risk_target=0.2, limit=1.0, cost_per_order=0.0,
                 stop_multiple=1.0, close_on_forecast=False, buffer=None, continuous=False):
    """Trade one instrument, long only, with fractional shares. Returns (daily returns, trades).

    The basic rules are built in chapter 8. Later chapters each switch on one option:
      buffer=0.3              adjust position and stop when either is 30% out (chapter 12)
      close_on_forecast=True  sell when the forecast turns negative; stop_multiple=1.5 (chapter 13)
      continuous=True         position follows forecast / 10, capped at 2 (chapter 14)

    Decisions use yesterday's forecast and risk, and trade at today's close.
    """
    days, p = price.index, price.to_numpy(float)
    f = forecast.reindex(days).shift(1).to_numpy(float)
    risk = annual_risk(price).shift(1).to_numpy(float)
    move = daily_stdev(price).shift(1).to_numpy(float)

    account, units, blocked = 1.0, 0.0, False
    high = gap = 0.0
    trade, trades, values = None, [], np.empty(len(p))

    def wanted(i):
        strength = min(max(f[i], 0), 20) / 10 if continuous else 1.0
        return account * min(risk_target / risk[i] * strength, limit) / p[i]

    for i in range(len(p)):
        if i:
            account += units * (p[i] - p[i - 1])
        if np.isnan(f[i]) or np.isnan(risk[i]) or risk[i] == 0:
            values[i] = account
            continue
        if f[i] < 0:
            blocked = False                      # allowed to buy again
        new_units, reason = units, None
        if units > 0:
            high = max(high, p[i])
            if p[i] < high - gap:
                new_units, reason, blocked = 0.0, "stop", f[i] > 0
            elif (close_on_forecast or continuous) and f[i] <= 0:
                new_units, reason = 0.0, "forecast"
            elif buffer is not None:
                target, new_gap = wanted(i), stop_multiple * fraction * move[i]
                position_out = target > 0 and abs(units / target - 1) > buffer
                stop_out = not continuous and abs(new_gap / gap - 1) > buffer
                if position_out or stop_out:
                    new_units, gap = target, new_gap
        elif f[i] > 0 and not blocked:
            new_units = wanted(i)
            high, gap = p[i], stop_multiple * fraction * move[i]
            trade = {"open": days[i], "open price": p[i], "gap": gap, "start": account, "orders": 0}
        if new_units != units:
            account -= abs(new_units - units) * p[i] * cost_per_order
            trade["orders"] += 1
            units = new_units
        if reason or (i == len(p) - 1 and units > 0):
            trades.append({**trade, "close": days[i], "close price": p[i], "reason": reason or "still open",
                           "result": account / trade["start"] - 1})
            trade = None
        values[i] = account

    returns = pd.Series(values, index=days).pct_change().fillna(0)
    columns = ["open", "close", "open price", "close price", "gap", "orders", "reason", "result"]
    return returns, pd.DataFrame(trades, columns=columns)


def performance(returns, days=DAYS):
    """Growth, risk, Sharpe ratio and worst fall of a series of daily returns (chapter 8)."""
    wealth = (1 + returns).cumprod()
    stdev = returns.std()
    return pd.Series({
        "growth": wealth.iloc[-1] ** (days / len(returns)) - 1,
        "risk": stdev * days**0.5,
        "Sharpe ratio": returns.mean() / stdev * days**0.5 if stdev > 0 else 0.0,
        "worst fall": (wealth / wealth.cummax().clip(lower=1) - 1).min(),
    })
