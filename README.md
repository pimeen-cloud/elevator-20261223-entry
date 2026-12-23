# Elevator Excuse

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

No dependencies beyond the Python standard library.
