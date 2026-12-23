# Elevator Excuse

[![make.fun](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/pimeen-cloud/elevator-20261223-entry/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/leaderboard)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/pimeen-cloud/elevator-20261223-entry/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)

A tiny Python entry for a make.fun one-liner competition. Running
`main.py` writes a single first-person excuse from an elevator that has
stopped between floors into `entry.txt` inside the output directory
(`MAKEFUN_OUTPUT_DIR` when set, otherwise `/output`).

The line gives the machine a specific grudge — a particular passenger,
a particular button, and the floors it chose to stop between — and saves
its sting for the end, which is where an elevator would keep it anyway:
behind closed doors.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

No dependencies beyond the Python standard library. An empty
`MAKEFUN_OUTPUT_DIR` counts as unset, and if `/output` is not writable
the script falls back to a local `./output` directory.
