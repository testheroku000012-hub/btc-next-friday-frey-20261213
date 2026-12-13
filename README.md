# BoJ Friday: $45,840

[![make.fun bounty](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/c/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=btc-next-friday-frey-20261213)
[![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/testheroku000012-hub/btc-next-friday-frey-20261213/rank.svg)](https://make.fun/c/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=btc-next-friday-frey-20261213)
[![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/testheroku000012-hub/btc-next-friday-frey-20261213/reward.svg)](https://make.fun/c/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=btc-next-friday-frey-20261213)

One number, one reason: where Bitcoin closes next Friday, and why.

> Bitcoin closes Friday, Dec 18 at $45,840: the BoJ hikes to 1.50% that morning, and yen-funded longs get sold into thin pre-Christmas liquidity.

## The call

Friday, December 18 is a central-bank pile-up. The Bank of England and the
ECB both decide on Thursday, December 17, and then the Bank of Japan
decides on Friday morning, December 18 — hiking to 1.50%. That last move
is the one that matters for crypto: a stronger yen makes yen-funded carry
trades expensive to keep, so leveraged longs funded in yen get unwound
and sold. Doing that on the Friday before Christmas week, when order
books are already thin, turns an unwind into an outsized down-move.

Context going into the week (December 13): spot Bitcoin is around
$47.6k–$48k, spot ETFs saw roughly $197M of outflows on Friday, and the
Fear & Greed index sits at 7 — extreme fear, with no dip-buying bid
showing up yet. From ~$47.8k, a carry-unwind Friday into thin liquidity
lands the close at **$45,840**.

The entry itself keeps to the brief: exactly one exact price and one
reason (the BoJ hike forcing yen-funded longs out).

## Run

Pure Python 3 standard library, no dependencies:

```sh
python3 main.py
```

This writes the one-line entry (143 characters, UTF-8) to
`/output/entry.txt`, falling back to `./output/entry.txt` if `/output`
is not writable. The script asserts the 1–160 character limit and that
the text contains exactly one dollar price before writing.
