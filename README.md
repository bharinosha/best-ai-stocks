<p align="center">
  <a href="https://bharinosha.github.io/best-ai-stocks/">
    <img src="docs/assets/banner.svg" alt="Best AI Stocks" width="840">
  </a>
</p>

<a href="https://bharinosha.github.io/best-ai-stocks/">⬆️ Open the Best AI Stocks website</a>

# Best AI Stocks — Open-Source Ranker

> **Best AI stocks**, ranked on fundamentals, momentum and valuation discipline — one local CLI, no API key.

Everyone has an opinion about the **best AI stocks**. This repo turns that opinion into a transparent, reproducible ranking. No black box, no paid data feed: a 16-name AI universe ships in `data/ai_stocks.csv` and the scoring code is under 100 lines of Python.

## What it does

- Ranks AI stocks on four percentiles: growth (30%), profitability (25%), momentum (25%) and valuation sanity (20%).
- Prints a ready-to-share markdown table, or JSON for your own scripts.
- Ships with a bundled snapshot of 16 US-listed AI names — works offline, no API key.
- Point `--csv` at your own file to rank any universe with the same columns.

## Quick start

```bash
git clone https://github.com/<you>/best-ai-stocks
cd best-ai-stocks
python -m best_ai_stocks rank --top 10
```

Machine readable: `python -m best_ai_stocks rank --top 10 --json`

## How the ranking works

| Factor | Weight | Input |
|--------|--------|-------|
| Growth | 30% | YoY revenue growth |
| Profitability | 25% | FCF margin |
| Momentum | 25% | 12-month price momentum |
| Valuation sanity | 20% | P/E ratio, inverted |

Each input is percentile-ranked across the universe, multiplied by its weight, and summed into a 0–100 composite. The `top_reason` column shows which factor drove the rank.

## FAQ

**What are the best AI stocks right now?** — The ranker's answer is `best_ai_stocks rank --top 10`; it is a mechanical score of the bundled snapshot, not investment advice.
**How do I add a ticker?** — Append a row with the same columns to `data/ai_stocks.csv`, or pass `--csv your.csv`.
**Do I need an API key?** — No.

## Disclaimer

Educational and informational use only. Not investment advice. The bundled CSV is an illustrative snapshot and may be stale — verify against your own source.
