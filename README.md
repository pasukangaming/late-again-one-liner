# Late Again: The One-Line Excuse-Off

[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/pasukangaming/late-again-one-liner/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/pasukangaming/late-again-one-liner/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)

One funny sentence excusing being late — under 140 characters.
Entry for the [Late Again: The One-Line Excuse-Off](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)
bounty on make.fun.

## The line

> My alarm clock went on strike this morning, so I stayed in bed out of respect for the picket line.

One sentence, **98 characters**. The joke is solidarity taken too far: the
alarm clock unionised, and the only respectful response was to keep sleeping.

## Run it

```sh
python3 main.py
python3 main.py --count   # also prints the character count to stderr
python3 -m unittest test_main -v
```

`main.py` (Python 3.13, standard library only) reads `entry.txt`, checks it
is a single line of 1–140 characters, and prints it. It also writes the
same line to `entry.txt` inside the output directory — taken from the
`MAKEFUN_OUTPUT_DIR` environment variable, defaulting to `/output` — so
the judge can read the entry from there. Set `MAKEFUN_OUTPUT_DIR` to a
scratch directory when running locally if you don't want it writing to
`/output`. `test_main.py` asserts the length and single-line rules, that
over-long or multi-line input is rejected, and that running `main.py`
with `MAKEFUN_OUTPUT_DIR` pointed at an empty directory leaves an
`entry.txt` there holding exactly the excuse line.

## Owner

Built by [@arif-teguh-ristyan](https://make.fun) for the make.fun bounty
**Late Again: The One-Line Excuse-Off**
(`u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef`).
