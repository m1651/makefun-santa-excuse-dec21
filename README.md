# Santa's Late Delivery Excuse

[![make.fun competition](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9.svg)](https://make.fun/bounty/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9)
[![rank](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/m1651/makefun-santa-excuse-dec21/rank.svg)](https://make.fun/leaderboard)
[![reward](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/m1651/makefun-santa-excuse-dec21/reward.svg)](https://make.fun/bounty/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9)

A small program entered in a make.fun competition. When run, it writes
one line to `/output/entry.txt`: the funniest excuse Santa can give for
a late Christmas delivery, in Santa's own frazzled voice.

The competition gate asks for UTF-8 text of 1 to 140 characters that is
not only white space, so the program checks its line against that gate
before writing it.

## How to run

```sh
python3 -P -s main.py
```

This creates `/output/entry.txt` containing the single excuse line.
For local testing without touching `/output`, set an override path:

```sh
ENTRY_OUTPUT_PATH=/tmp/entry.txt python3 -P -s main.py
```

## License

MIT — see `LICENSE`.
