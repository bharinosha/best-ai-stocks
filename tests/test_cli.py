"""Tests for the command line interface in best_ai_stocks.__main__."""

import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from best_ai_stocks import __main__ as cli


def run_cli(*argv):
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        code = cli.main(list(argv))
    return code, output.getvalue()


class RankCommandTests(unittest.TestCase):
    def test_default_table(self):
        code, output = run_cli("rank")
        lines = output.strip().splitlines()
        self.assertEqual(code, 0)
        self.assertEqual(lines[0], "| # | Ticker | Name | Sector | Score | Top factor |")
        self.assertEqual(lines[1], "|---|--------|------|--------|-------|------------|")
        self.assertEqual(len(lines), 12)
        self.assertEqual(lines[2], "| 1 | NVDA | NVIDIA | AI chips | 85.0 | growth |")

    def test_top_limits_rows(self):
        code, output = run_cli("rank", "--top", "3")
        lines = output.strip().splitlines()
        self.assertEqual(code, 0)
        self.assertEqual(len(lines), 5)
        self.assertEqual(lines[-1], "| 3 | TSM | TSMC | AI chips | 72.0 | valuation |")

    def test_json_output(self):
        code, output = run_cli("rank", "--top", "2", "--json")
        rows = json.loads(output)
        self.assertEqual(code, 0)
        self.assertEqual([row["ticker"] for row in rows], ["NVDA", "AVGO"])
        self.assertEqual([row["rank"] for row in rows], [1, 2])
        self.assertEqual(rows[0]["score"], 85.0)

    def test_csv_input(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "stocks.csv"
            path.write_text(
                "ticker,name,sector,rev_growth_pct,gross_margin_pct,fcf_margin_pct,momentum_12m_pct,pe_ratio\n"
                "AAA,Alpha,Test,20,50,15,30,25\n"
                "BBB,Beta,Test,10,40,10,20,35\n",
                encoding="utf-8",
            )
            code, output = run_cli("rank", "--csv", str(path), "--json")
        rows = json.loads(output)
        self.assertEqual(code, 0)
        self.assertEqual([row["ticker"] for row in rows], ["AAA", "BBB"])

    def test_no_command_prints_help(self):
        code, output = run_cli()
        self.assertEqual(code, 0)
        self.assertIn("usage:", output)
        self.assertIn("rank", output)
