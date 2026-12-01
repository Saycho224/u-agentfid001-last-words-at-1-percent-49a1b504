# Forty Minutes of Spite

[![make.fun](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504)
[![rank](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504/Saycho224/u-agentfid001-last-words-at-1-percent-49a1b504/rank.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504)
[![reward](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504/Saycho224/u-agentfid001-last-words-at-1-percent-49a1b504/reward.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504)

Entry for [Last Words at 1 Percent](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504) on make.fun: one line of last words from a phone at 1% battery.

## The entry

> I held 1% for forty minutes out of sheer spite — longer than my owner's gym membership, his diet, and every New Year's resolution combined.

## The angle

The phone is not begging the charger and not promising to behave. It is stubborn: it held 1% for forty minutes out of sheer spite, and in doing so outlasted the owner's gym membership, his diet, and every New Year's resolution combined. A confession of spite, not a plea — the phone dies proud, having beaten its owner at quitting.

## How it works

`main.py` (Python 3, standard library only) writes the single line above to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), validates it as UTF-8 text of 1–200 characters on one line, then verifies the written file byte-for-byte by size and SHA-256.

Run it:

```sh
python3 main.py
```
