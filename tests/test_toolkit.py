"""Run with: uv run python -m unittest discover -s tests

Expected values come from notebooks/, where each was checked against the original spreadsheet.
"""

import sys
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "book"))
import toolkit as tk


class PlanFormulas(unittest.TestCase):
    def test_chapter_8_plan(self):
        net = tk.growth(0.2, 0.2) - 0.0006
        position = tk.average_position(0.2, 0.30, 0.8)
        self.assertAlmostEqual(position, 2 / 3)
        self.assertAlmostEqual(tk.max_trades(net, position, 0.00026), 18.65, places=2)
        self.assertEqual(tk.stop_fraction(12), 4.5)

    def test_adjusting_costs_lower_the_speed_limit(self):
        self.assertAlmostEqual(tk.max_trades(0.0194, 2 / 3, 0.00026, 1.15), 16.22, places=2)

    def test_no_growth_means_no_trades(self):
        self.assertEqual(tk.max_trades(-0.01, 0.5, 0.001), 0)

    def test_stop_fraction_below_the_table_uses_the_widest_stop(self):
        self.assertEqual(tk.stop_fraction(0.5), 24)

    def test_idm(self):
        self.assertAlmostEqual(tk.idm(5, 0.5), 1.291, places=3)
        self.assertEqual(tk.idm(1, 0.5), 1)


class Sizing(unittest.TestCase):
    def test_chapter_8_trade_rounds_down_at_the_limit(self):
        exact, whole = tk.size_position(1000, 0.16, 200, fx=1.375)
        self.assertAlmostEqual(exact, 5.5)
        self.assertEqual(whole, 5)

    def test_rounds_up_when_there_is_room(self):
        exact, whole = tk.size_position(1000, 0.40, 250, fx=1.4)
        self.assertAlmostEqual(exact, 2.8)
        self.assertEqual(whole, 3)

    def test_share_too_expensive_for_the_account(self):
        self.assertEqual(tk.size_position(100, 0.2, 500)[1], 0)


class Forecasts(unittest.TestCase):
    def setUp(self):
        self.prices = tk.load_prices()

    def test_latest_values_match_the_notebooks(self):
        index, share = self.prices["index"], self.prices["share"]
        self.assertAlmostEqual(tk.method_one(index, 7).iloc[-1], -1.0, places=1)
        self.assertAlmostEqual(tk.method_one(index, 30).iloc[-1], -0.1, places=1)
        self.assertAlmostEqual(tk.method_three(index, 16).iloc[-1], 2.5, places=1)
        self.assertAlmostEqual(tk.method_four(share, index).iloc[-1], 1.7, places=1)
        self.assertAlmostEqual(tk.method_five(24 / 124, 0.1125), 14.409, places=3)

    def test_method_two_stays_in_range(self):
        forecast = tk.method_two(self.prices["index"], 30).dropna()
        self.assertTrue(forecast.between(-20, 20).all())


class SimulatedMarket(unittest.TestCase):
    def test_correlated_instruments_share_their_trends(self):
        """Similar instruments must not offer independent trends, or a pool of clones would look diversified."""
        market = tk.simulate_market(years=60, seed=0, n=2, trend=3, correlation=0.9)
        yearly_moves = market.pct_change(256).iloc[256::64]
        self.assertGreater(yearly_moves.corr().iloc[0, 1], 0.8)

    def test_same_seed_gives_the_same_market(self):
        pd.testing.assert_frame_equal(tk.simulate_market(years=1, seed=4, n=3), tk.simulate_market(years=1, seed=4, n=3))


class Backtest(unittest.TestCase):
    dates = pd.bdate_range("2020-01-01", periods=60)

    def always(self, value):
        return pd.Series(float(value), index=self.dates)

    def prices(self, seed=0):
        return tk.simulate_market(years=60 / 256, seed=seed)["A"].set_axis(self.dates)

    def test_negative_forecast_never_trades(self):
        returns, trades = tk.run_strategy(self.prices(), self.always(-5))
        self.assertEqual(len(trades), 0)
        self.assertTrue((returns == 0).all())

    def test_no_new_trade_after_a_stop_until_the_forecast_goes_negative(self):
        price = self.prices()
        price.iloc[30:] *= 0.5                                  # a crash that must hit the stop
        self.assertEqual(len(tk.run_strategy(price, self.always(10))[1]), 1)
        forecast = self.always(10)
        forecast.iloc[40] = -1
        trades = tk.run_strategy(price, forecast)[1]
        self.assertEqual(trades["reason"].iloc[0], "stop")
        self.assertGreater(trades["open"].iloc[1], self.dates[40])

    def test_decisions_ignore_the_future(self):
        price, forecast = self.prices(), self.always(10)
        changed_price, changed_forecast = price.copy(), forecast.copy()
        changed_price.iloc[41:] *= 3
        changed_forecast.iloc[40:] = -10
        before = tk.run_strategy(price, forecast)[0].iloc[:41]
        after = tk.run_strategy(changed_price, changed_forecast)[0].iloc[:41]
        pd.testing.assert_series_equal(before, after)

    def test_costs_reduce_the_result_by_the_amount_traded(self):
        price, forecast = self.prices(), self.always(10)
        free = tk.run_strategy(price, forecast, fraction=99)[0]
        paid = tk.run_strategy(price, forecast, fraction=99, limit=0.5, cost_per_order=0.01)[0]
        free_half = tk.run_strategy(price, forecast, fraction=99, limit=0.5)[0]
        self.assertAlmostEqual((1 + free_half).prod() - (1 + paid).prod(), 0.005, places=6)
        self.assertGreater(free.std(), free_half.std())

    def test_continuous_position_follows_the_forecast(self):
        price = self.prices()
        full = tk.run_strategy(price, self.always(10), continuous=True, fraction=99)[0]
        half = tk.run_strategy(price, self.always(5), continuous=True, fraction=99)[0]
        first = (full != 0).to_numpy().argmax()
        self.assertAlmostEqual(half.iloc[first] / full.iloc[first], 0.5, places=6)

    def test_missing_prices_at_the_start_do_not_break_it(self):
        forecast = self.always(10)
        forecast.iloc[:20] = np.nan
        trades = tk.run_strategy(self.prices(), forecast)[1]
        self.assertGreater(trades["open"].iloc[0], self.dates[19])


if __name__ == "__main__":
    unittest.main()
