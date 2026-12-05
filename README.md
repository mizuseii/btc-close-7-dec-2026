# btc-close-7-dec-2026

[![make.fun · u-shino-bitcoin-closing-price-on-7-december-ce99d0a2](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2?utm_source=github&utm_medium=readme&utm_campaign=u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![rank](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/mizuseii/btc-close-7-dec-2026/rank.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![reward](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/mizuseii/btc-close-7-dec-2026/reward.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2?utm_source=github&utm_medium=readme&utm_campaign=u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

Built for the [make.fun](https://make.fun) Bitcoin closing price bounty.

Entry for the [make.fun bounty "Bitcoin Closing Price on 7 December"](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2): one exact Bitcoin price call for the Binance BTC/USDT daily close on 7 December 2026, plus one sentence of reasoning.

## The call

**$45,937** — Bitcoin reclaims the 5 December session high as the oversold bounce extends after the $40,833 capitulation low flushed leveraged longs and buyers defended the $43,750 Murrey Math level.

The reasoning: on 5 December Bitcoin capitulated to $40,833 — its lowest since January 2024 — flushing leveraged longs and cutting open interest by 23%, with the 1-day RSI at 11, deeply oversold. Buyers then defended the $43,750 Murrey Math level and reclaimed it, and the session pushed to a $45,937.50 high. That reclaim of the session high, after the flush and with the Murrey Math level held, is the level the close on 7 December is called to retest.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=<out> python3 main.py
```

It writes one file, `<out>/entry.txt`, holding exactly the call above — no trailing newline, UTF-8, 1–240 characters. Without `MAKEFUN_OUTPUT_DIR` it writes to `/output/entry.txt`, the path the make.fun program/v1 harness expects.

Only the Python standard library is used, and the output is fully deterministic: the same program always writes the same bytes.

## License

MIT — see [LICENSE](LICENSE).
