"""CLI entry point: python -m best_ai_stocks rank --top 20"""
from __future__ import annotations
import argparse, json
from .core import load_universe, score

def _table(rows, top):
    lines = ["| # | Ticker | Name | Sector | Score | Top factor |", "|---|--------|------|--------|-------|------------|"]
    for r in rows[:top]:
        lines.append(f"| {r['rank']} | {r['ticker']} | {r['name']} | {r['sector']} | {r['score']} | {r['top_reason']} |")
    return "\n".join(lines)

def main(argv=None):
    p = argparse.ArgumentParser(prog="best-ai-stocks", description="Rank US AI stocks on four factors.")
    sub = p.add_subparsers(dest="cmd")
    r = sub.add_parser("rank", help="rank the bundled AI-stock universe")
    r.add_argument("--top", type=int, default=10)
    r.add_argument("--json", action="store_true")
    r.add_argument("--csv", type=str, default=None)
    args = p.parse_args(argv)
    if args.cmd != "rank":
        p.print_help(); return 0
    rows = score(load_universe(args.csv))
    print(json.dumps(rows[: args.top], indent=2) if args.json else _table(rows, args.top))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
