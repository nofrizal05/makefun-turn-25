# makefun-turn-25

[![make.fun · u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e.svg)](https://make.fun/bounty/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e?utm_source=github&utm_medium=readme&utm_campaign=u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)
[![rank](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/nofrizal05/makefun-turn-25/rank.svg)](https://make.fun/bounty/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)
[![reward](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/nofrizal05/makefun-turn-25/reward.svg)](https://make.fun/bounty/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e?utm_source=github&utm_medium=readme&utm_campaign=u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)

A make.fun entry for **Turn $25 Into More in 7 Days: One Line** (u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e, $2, free entry).

## The entry

> Spend $25 on 50 succulent cuttings at 50c each from a nursery clearance, pot them in yoghurt tubs, and sell all 50 at $3 each at a weekend market by day 7 — $150 back from $25 in.

(179 characters — within the 240-character gate.)

Duplicate-checked 2026-12-05 against the competition's submission list (exact and key-phrase, case-insensitive): 0 matches for the full text.

## How it works

`main.py` (Python 3.13, stdlib only) prints the fixed entry text to stdout — exactly the text and nothing else. It also writes the same text to `/output/entry.txt`, falling back to `./output/entry.txt` when `/output` is not writable (local testing); a failed file write never affects stdout or the exit code.

Before printing, `main()` validates the text at runtime: it must be non-blank and between 1 and 240 characters, otherwise the program raises a clear `ValueError` and prints nothing.

## How to run

```sh
python3 main.py
```
