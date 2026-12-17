"""Scoring engine for best-ai-stocks.

Four factors are percentile-ranked across the universe, then combined:
    composite = 0.30*growth + 0.25*profitability + 0.25*momentum + 0.20*valuation_sanity
valuation_sanity = 1 - percentile(pe_ratio)  (cheaper scores higher).
"""
from __future__ import annotations
import csv
from pathlib import Path

WEIGHTS = {"growth": 0.30, "profitability": 0.25, "momentum": 0.25, "valuation_sanity": 0.20}
DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "ai_stocks.csv"

def _pct_rank(values):
    n = len(values)
    if n <= 1:
        return [50.0] * n
    order = sorted(range(n), key=lambda i: values[i])
    ranks = [0.0] * n
    for pos, i in enumerate(order):
        ranks[i] = pos / (n - 1) * 100.0
    return ranks

def load_universe(path=None):
    path = Path(path) if path else DATA_PATH
    with path.open(newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    for r in rows:
        for k in ("rev_growth_pct", "gross_margin_pct", "fcf_margin_pct", "momentum_12m_pct", "pe_ratio"):
            r[k] = float(r[k])
    return rows

def score(rows):
    if not rows:
        return []
    growth = _pct_rank([r["rev_growth_pct"] for r in rows])
    profit = _pct_rank([r["fcf_margin_pct"] for r in rows])
    mom = _pct_rank([r["momentum_12m_pct"] for r in rows])
    val = _pct_rank([-r["pe_ratio"] for r in rows])
    out = []
    for i, r in enumerate(rows):
        comp = (WEIGHTS["growth"]*growth[i] + WEIGHTS["profitability"]*profit[i]
                + WEIGHTS["momentum"]*mom[i] + WEIGHTS["valuation_sanity"]*val[i])
        reasons = sorted([("growth", growth[i]), ("profitability", profit[i]),
                          ("momentum", mom[i]), ("valuation", val[i])], key=lambda x: -x[1])
        out.append({"ticker": r["ticker"], "name": r["name"], "sector": r["sector"],
                    "score": round(comp, 1), "growth": round(growth[i], 1),
                    "profitability": round(profit[i], 1), "momentum": round(mom[i], 1),
                    "valuation": round(val[i], 1), "top_reason": reasons[0][0]})
    out.sort(key=lambda x: -x["score"])
    for i, row in enumerate(out, 1):
        row["rank"] = i
    return out
