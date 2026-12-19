# Setup inside Grok Bot

Paste this into Grok Bot:

```
Clone this repository on your cloud computer and follow SETUP.md.
Create one group chat called "Wall Desk" with eight Bots, one per file in agents/.
Load rules/desk-constitution.md into every Bot.
Run in paper mode only. Never ask me for a private key.
```

## Steps

1. Install: `pip install -r requirements.txt`
2. Check the wall: `python -m walldesk.wall` must print 48 coins.
3. Check the order book reader: `python -m walldesk.heatmap ETH`
4. Run the simulator: `python -m walldesk.montecarlo --paths 200 --threshold 0.95`
5. Let CHIEF route: WALL → HEATMAP → MONTECARLO → RISK → SIZER → EXIT → JOURNAL.
6. Paper trade for at least 7 days. Every ticket goes to `var/journal.csv`.

There is no live mode in this repository. Anything beyond paper is your own decision and your own code, outside these instructions.
