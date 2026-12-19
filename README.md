# Grok Wall Desk

A 48-coin crypto desk for Grok Bot, packaged as agent instructions plus small read-only Python tools.

The desk puts 48 Hyperliquid perps on one "wall", reads the order book for liquidity walls, and runs 200 Monte Carlo futures per coin. A coin is only flagged when at least 95% of its simulated futures end in profit.

> **Not financial advice. Not a trading bot.**
> This repository never signs, never sends orders and never asks for a private key.
> Every tool here only reads public market data and writes to a local paper journal.
> Results shown in posts about this desk are **simulated**. Past or simulated results say nothing about future returns. Perpetual futures with leverage can lose more than you expect. Use at your own risk.

## What is inside

| Path | Role |
| --- | --- |
| `agents/` | Eight seat definitions for Grok Bot: CHIEF, WALL, HEATMAP, MONTECARLO, RISK, SIZER, EXIT, JOURNAL |
| `rules/desk-constitution.md` | Always-on rules: read-only, paper only, RISK veto, no keys |
| `src/walldesk/wall.py` | Pulls mids and 24h candles for the 48 coins from the public Hyperliquid info API |
| `src/walldesk/heatmap.py` | Reads the L2 order book and finds the biggest bid and ask walls |
| `src/walldesk/montecarlo.py` | Bootstraps 200 futures from recent returns and prints P(profit) per coin |
| `src/walldesk/journal.py` | Appends paper tickets to `var/journal.csv` |
| `SETUP.md` | Step-by-step bootstrap inside Grok Bot |

## Quick start

```bash
pip install -r requirements.txt
python -m walldesk.wall            # the wall: price and 24h change for 48 coins
python -m walldesk.heatmap BTC     # liquidity walls for one coin
python -m walldesk.montecarlo      # 200 futures per coin, coins with P(profit) >= 95%
```

Run from the `src/` folder or install with `pip install -e .`.

## License

MIT. Provided as is, with no warranty of any kind.
