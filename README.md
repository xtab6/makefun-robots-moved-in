# The Robots Moved In: One-Line Joke Contest

[![make.fun](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7.svg)](https://make.fun/bounty/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)
[![rank](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/xtab6/makefun-robots-moved-in/rank.svg)](https://make.fun/bounty/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)
[![reward](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/xtab6/makefun-robots-moved-in/reward.svg)](https://make.fun/bounty/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)

A program that writes one single-line joke about robots quietly taking
over everyday life — the fridge, now a witness with opinions, texts
you about your midnight snacking.

Entry for the [make.fun bounty](https://make.fun/bounty/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)
"The Robots Moved In: One-Line Joke Contest".

## The line

> My fridge texts me every time I open it after midnight, just to say it saw what I did and it is disappointed.

## How it works

`main.py` writes that single line (109 characters, plain text, no
trailing newline) to `$MAKEFUN_OUTPUT_DIR/entry.txt`. No network, no
input, no randomness — the same line on every run, because the fridge
never forgets.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
