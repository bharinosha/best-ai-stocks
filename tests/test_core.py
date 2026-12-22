"""Tests for the scoring engine in best_ai_stocks.core."""

import tempfile
import unittest
from pathlib import Path

from best_ai_stocks import core


def make_row(ticker, rev_growth=10.0, fcf_margin=10.0, momentum=10.0, pe=10.0):
    return {
        "ticker": ticker,
        "name": ticker,
        "sector": "Test",
        "rev_growth_pct": rev_growth,
        "gross_margin_pct": 0.0,
        "fcf_margin_pct": fcf_margin,
        "momentum_12m_pct": momentum,
        "pe_ratio": pe,
    }


class PctRankTests(unittest.TestCase):
    def test_orders_values_from_zero_to_hundred(self):
        self.assertEqual(core._pct_rank([10, 20, 30]), [0.0, 50.0, 100.0])

    def test_keeps_input_positions(self):
        self.assertEqual(core._pct_rank([30, 10, 20]), [100.0, 0.0, 50.0])

    def test_single_value_is_midpoint(self):
        self.assertEqual(core._pct_rank([42]), [50.0])

    def test_empty_values(self):
        self.assertEqual(core._pct_rank([]), [])


class LoadUniverseTests(unittest.TestCase):
    def test_bundled_universe(self):
        rows = core.load_universe()
        self.assertEqual(len(rows), 16)
        self.assertEqual(rows[0]["ticker"], "NVDA")
        numeric = ("rev_growth_pct", "gross_margin_pct", "fcf_margin_pct", "momentum_12m_pct", "pe_ratio")
        for key in numeric:
            self.assertIsInstance(rows[0][key], float)

    def test_custom_csv(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "stocks.csv"
            path.write_text(
                "ticker,name,sector,rev_growth_pct,gross_margin_pct,fcf_margin_pct,momentum_12m_pct,pe_ratio\n"
                "AAA,Alpha,Test,20,50,15,30,25\n"
                "BBB,Beta,Test,10,40,10,20,35\n",
                encoding="utf-8",
            )
            rows = core.load_universe(path)
        self.assertEqual([row["ticker"] for row in rows], ["AAA", "BBB"])
        self.assertEqual(rows[0]["pe_ratio"], 25.0)


class ScoreTests(unittest.TestCase):
    def test_empty_rows(self):
        self.assertEqual(core.score([]), [])

    def test_single_row_gets_midpoint(self):
        [row] = core.score([make_row("AAA")])
        self.assertEqual(row["score"], 50.0)
        self.assertEqual(row["rank"], 1)
        self.assertEqual(row["top_reason"], "growth")
        for factor in ("growth", "profitability", "momentum", "valuation"):
            self.assertEqual(row[factor], 50.0)

    def test_weights_apply_to_each_factor(self):
        rows = core.score([
            make_row("AAA", rev_growth=30, fcf_margin=10, momentum=30, pe=30),
            make_row("BBB", rev_growth=10, fcf_margin=30, momentum=10, pe=20),
            make_row("CCC", rev_growth=20, fcf_margin=20, momentum=20, pe=10),
        ])
        self.assertEqual([row["ticker"] for row in rows], ["CCC", "AAA", "BBB"])
        self.assertEqual([row["score"] for row in rows], [60.0, 55.0, 35.0])

    def test_bundled_universe_top_five(self):
        rows = core.score(core.load_universe())
        self.assertEqual([row["ticker"] for row in rows[:5]], ["NVDA", "AVGO", "TSM", "MU", "META"])
        self.assertEqual([row["score"] for row in rows[:5]], [85.0, 75.0, 72.0, 71.0, 63.0])

    def test_ranks_are_sequential_and_sorted(self):
        rows = core.score(core.load_universe())
        self.assertEqual([row["rank"] for row in rows], list(range(1, len(rows) + 1)))
        self.assertEqual([row["score"] for row in rows], sorted((row["score"] for row in rows), reverse=True))

    def test_top_reason_is_largest_factor(self):
        rows = core.score(core.load_universe())
        for row in rows:
            factors = {
                "growth": row["growth"],
                "profitability": row["profitability"],
                "momentum": row["momentum"],
                "valuation": row["valuation"],
            }
            self.assertEqual(row["top_reason"], max(factors, key=factors.get))
