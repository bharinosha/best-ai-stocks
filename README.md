<p align="center">
  <a href="https://bharinosha.github.io/best-ai-stocks/">
    <img src="docs/assets/banner.svg" alt="Best AI Stocks" width="840">
  </a>
</p>

<a href="https://bharinosha.github.io/best-ai-stocks/">⬆️ Open the Best AI Stocks website</a>
<p align="center">
<img src="https://img.shields.io/badge/python-3.10%2B-3776ab?logo=python&logoColor=white" alt="Python">
<img src="https://img.shields.io/badge/license-MIT-3da639" alt="License">
<img src="https://img.shields.io/badge/deps-stdlib%20only-0f766e" alt="Deps">
</p>

<h1 align="center">Best AI Stocks</h1>

<p align="center"><em>Best AI stocks — open-source ranker and screener. No API key.</em></p>

---

## What it does

- Ranks US AI stocks on four percentiles: growth 30% · profitability 25% · momentum 25% · valuation 20%
- Prints a markdown table or JSON, with the top driver for each pick
- Bundled 16-name snapshot — works offline, no API key

## Quick start

```bash
git clone https://github.com/bharinosha/best-ai-stocks
cd best-ai-stocks
python -m best_ai_stocks rank --top 10
```

Sample output:

```text
→ NVDA 85.0 · AVGO 75.0 · TSM 72.0 · MU 71.0 · META 63.0
```

## Commands

| Command | What it does |
|---|---|
| `rank --top N [--json] [--csv file]` | rank the bundled AI-stock universe |

## Tests

```bash
python -m unittest discover -v
```

## FAQ

**What are the best AI stocks right now?** — The ranker's answer is `best_ai_stocks rank --top 10` — a mechanical score, not investment advice.

**How do I add a ticker?** — Append a row with the same columns to data/ai_stocks.csv, or pass --csv.

**Do I need an API key?** — No.

## Disclaimer

Educational and informational use only. Not investment advice.

## Citation

```bibtex
@software{best-ai-stocks,
  title = {Best AI Stocks},
  author = {bharinosha},
  year = {2026},
  url = {https://github.com/bharinosha/best-ai-stocks}
}
```

Architecture: `core.py` (pure stdlib) → `__main__.py` (CLI) → `data/` (bundled CSV) → `docs/` (GitHub Pages landing).

Code: https://github.com/bharinosha/best-ai-stocks

## Markets & indices

Ranks US-listed AI stocks from the Nasdaq and NYSE; add your own tickers from the S&P 500, Dow Jones Industrial Average, Russell 2000 or global indices like the Hang Seng Index.

<!-- Last updated: 2026-12-18 -->
