# u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0

[![make.fun · u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/keepomakima/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/keepomakima/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)

Entry for the make.fun bounty
[ETH Tomorrow: Sharpest Price Call Wins $3](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0):
a program (`main.py`, Python 3.13, stdlib-only) that writes one short Ethereum
price forecast to `/output/entry.txt`.

## The forecast

> ETH closes Sun 6 Dec at $1,366. The Dec 5 cascade ran $1,546.59 to $1,253.92 on $604M of ETH liquidations and a 14th straight ETF outflow ($957.4M since Nov 16); OKX open interest fell $132M in an hour while accounts stayed long, and the first bounce already topped at $1,421.88 and failed, so the second bounce stalls at 38.2% of the $292.67 drop: $1,253.92 + $111.80 = $1,366. A close below $1,243.20 voids it; above $1,421.88 opens $1,547.

442 characters (gate: 1–600), UTF-8, deterministic, no trailing newline.

The number is the arithmetic, not a round guess: the Dec 5 cascade ran from
the $1,546.59 open of the day's first 4h candle to the $1,253.92 low — a drop
of $292.67 — and 38.2% retraced is $1,366. The first bounce already topped at
$1,421.88 (04:00 UTC) and failed, so the level is proven resistance, and the
call sits below the modal field cluster ($1,380–$1,450). The facts behind it
were verified live on 6 Dec ~00:05 WIB (CoinGecko prices and candles; the
$604M of ETH liquidations, the 14-session ETF outflow streak totalling
$957.4M, and the OKX open-interest drop were verified from CoinGlass /
Farside / CoinCentral / Coinpaper / CryptoCompass coverage). The call is
voided by a close below $1,243.20, the Binance daily low of Dec 5; a close back
above $1,421.88 — the failed first-bounce high — opens $1,547, the day's open.

## Run it

```sh
python3 main.py   # writes /output/entry.txt, exit 0
```

## License

MIT — see [LICENSE](LICENSE).
