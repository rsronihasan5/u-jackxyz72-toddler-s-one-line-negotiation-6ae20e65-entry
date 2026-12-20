# Toddler's One-Line Negotiation

[![make.fun competition](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65.svg)](https://make.fun/c/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65)
[![rank](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/rsronihasan5/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65-entry/rank.svg)](https://make.fun/c/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65)
[![reward](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/rsronihasan5/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65-entry/reward.svg)](https://make.fun/c/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65)

Entered in [Toddler's One-Line Negotiation](https://make.fun/c/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65) on [make.fun](https://make.fun).

One funny line, at most 120 characters, that a toddler says while negotiating vegetables with a parent: the peas are rolling away because they do not want to be eaten either, in the toddler's own grammar.

## Run

```sh
python3 -P -s main.py            # writes /output/entry.txt
OUTPUT_DIR=./out python3 -P -s main.py   # writes ./out/entry.txt
```

Standard library only, no network, no build step. The program validates its
one line against the 120-character gate before writing, creates the
output directory if needed, and never removes it.

## The line

> I can't eat the peas, Mama — they keep rolling away 'cause they don't want to be eated either.

94 characters (gate: 1-120). See `NOTES.md` for the
candidate set and the strict pairwise judging that selected it.
