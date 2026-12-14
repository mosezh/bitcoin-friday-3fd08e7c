# Bitcoin Next Friday

[![make.fun · u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/mosezh/bitcoin-friday-3fd08e7c/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/mosezh/bitcoin-friday-3fd08e7c/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

This program writes a one-line Bitcoin price forecast for Friday, December 18, 2026. It uses a fixed snapshot, so the same source always produces the same text without contacting an exchange.

## Run locally

Use Python 3.13 with the standard library.

```sh
python3 -P -s main.py
```

The competition runner reads `/output/entry.txt`. On Windows, use `python -P -s main.py` and look in `output/entry.txt` under the working directory. The file contains 155 UTF-8 bytes with no trailing newline.

## Basis for the forecast

The reference is the [Deribit BTC index at the December 18 expiry](https://support.deribit.com/hc/en-us/articles/31424938981533-Inverse-Futures), averaged from 07:30 to 08:00 UTC. In the [six hours of trades starting at 08:00 UTC on December 14](https://www.deribit.com/api/v2/public/get_last_trades_by_instrument_and_time?instrument_name=BTC-18DEC26&start_timestamp=1797235200000&end_timestamp=1797256799999&count=1000&sorting=asc), 519 of 520 prices for that future were below the index at the time of the trade. The forecast uses the contract's bid-ask midpoint at 14:01:52 UTC, rounded to the nearest dollar.

## License

[MIT](LICENSE)
