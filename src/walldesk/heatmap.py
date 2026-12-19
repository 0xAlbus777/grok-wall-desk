"""Liquidity walls: the biggest bid and ask levels within 2% of price."""
import sys
from .api import info

def walls(coin, band=0.02, top=3):
    book = info({"type": "l2Book", "coin": coin})
    bids, asks = book["levels"]
    mid = (float(bids[0]["px"]) + float(asks[0]["px"])) / 2
    def pick(side):
        lv = [(float(l["px"]), float(l["sz"]) * float(l["px"])) for l in side
              if abs(float(l["px"]) / mid - 1) <= band]
        return sorted(lv, key=lambda x: -x[1])[:top]
    return mid, pick(bids), pick(asks)

if __name__ == "__main__":
    coin = sys.argv[1] if len(sys.argv) > 1 else "BTC"
    mid, b, a = walls(coin)
    print(f"{coin} mid {mid:g}")
    for px, usd in b: print(f"  bid wall {px:g}  ${usd:,.0f}")
    for px, usd in a: print(f"  ask wall {px:g}  ${usd:,.0f}")
