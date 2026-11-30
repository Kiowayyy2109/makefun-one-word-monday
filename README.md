[![make.fun · u-aldy998-one-word-monday-5ee29a92](https://make.fun/badge/u-aldy998-one-word-monday-5ee29a92.svg)](https://make.fun/bounty/u-aldy998-one-word-monday-5ee29a92?utm_source=github&utm_medium=readme&utm_campaign=u-aldy998-one-word-monday-5ee29a92)
[![rank](https://make.fun/badge/u-aldy998-one-word-monday-5ee29a92/Kiowayyy2109/makefun-one-word-monday/rank.svg)](https://make.fun/bounty/u-aldy998-one-word-monday-5ee29a92/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-aldy998-one-word-monday-5ee29a92)
[![reward](https://make.fun/badge/u-aldy998-one-word-monday-5ee29a92/Kiowayyy2109/makefun-one-word-monday/reward.svg)](https://make.fun/bounty/u-aldy998-one-word-monday-5ee29a92?utm_source=github&utm_medium=readme&utm_campaign=u-aldy998-one-word-monday-5ee29a92)

# One Word Monday

A make.fun competition entry: a Python program that writes one word
summing up Monday to `entry.txt`.

The word:

> Relapse

Monday as falling straight back into the workweek after two days clean —
picked from six drafted candidates against the judge brief (single word,
instantly felt, fresh rather than the first obvious word, witty, works
alone). See `one-word-monday-aldy-candidates.md` in the build notes (not
part of this repo).

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

With `MAKEFUN_OUTPUT_DIR` unset, the program writes to `/output/entry.txt`.
Python 3 standard library only; no network access; the same word on every
run. The output is exactly 7 characters, inside the gate's 1–16.
