"""The wall: price and 24h change for 48 coins."""
from . import COINS
from .api import info, candles

def wall():
    mids = info({"type": "allMids"})
    rows = []
    for c in COINS:
        if c not in mids:
            continue
        cs = candles(c, "1h", 24)
        if not cs:
            continue
        o, last = float(cs[0]["o"]), float(mids[c])
        rows.append((c, last, (last / o - 1) * 100))
    return rows

if __name__ == "__main__":
    for c, p, ch in wall():
        print(f"{c:8s} {p:>14.6g} {ch:+7.2f}%")
