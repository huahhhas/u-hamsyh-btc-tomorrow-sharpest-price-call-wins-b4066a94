[![make.fun · u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/huahhhas/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/huahhhas/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

# BTC Tomorrow: Sharpest Price Call Wins

A small Python program (stdlib only, no network, no secrets) that writes a
one-to-two-sentence BTC price call for tomorrow (2026-12-09) to
`/output/entry.txt`.

The call commits to a direction and a price path, names one key catalyst —
the Fed's December rate decision, announced 2pm ET on 9 December 2026 with
fresh projections and the dot plot — with its mechanism (a dovish dot plot
repricing 2027 rate cuts pulls fresh ETF inflows into bitcoin), and states an
exact invalidation level: a daily close below $45,000.

## Run

```sh
python3 main.py
```

Writes `entry.txt` to `/output` by default, or to `$ENTRY_OUTPUT_DIR` when
set. The entry is 215 characters, two sentences, UTF-8 text.

## License

MIT — see [LICENSE](LICENSE).
