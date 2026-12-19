"""200 Monte Carlo futures per coin, bootstrapped from recent 15m returns.

P(profit) = share of simulated futures that end above the entry.
This is a screening statistic on past data, not a prediction and not advice.
"""
import argparse
import numpy as np
from . import COINS
from .api import candles

def p_profit(coin, paths=200, steps=32, side=1, seed=0):
    cs = candles(coin, "15m", 48)
    closes = np.array([float(c["c"]) for c in cs])
    if len(closes) < 20:
        return None
    r = np.diff(np.log(closes)) * side
    rng = np.random.default_rng(seed)
    sims = rng.choice(r, size=(paths, steps), replace=True).sum(axis=1)
    return float((sims > 0).mean()), float(np.median(sims)), float(np.percentile(sims, 5))

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--paths", type=int, default=200)
    ap.add_argument("--threshold", type=float, default=0.95)
    a = ap.parse_args()
    for c in COINS:
        for side, name in ((1, "long"), (-1, "short")):
            res = p_profit(c, a.paths, side=side)
            if not res:
                continue
            p, med, p5 = res
            flag = "  <- passes" if p >= a.threshold else ""
            print(f"{c:8s} {name:5s} P(profit) {p*100:5.1f}%  median {med*100:+.2f}%  p5 {p5*100:+.2f}%{flag}")
