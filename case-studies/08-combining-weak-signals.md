# Is a portfolio of weak signals better than each one alone?

**Short answer:** better than holding everything with no signal, but not better than the best
signal on its own.

## The question

Several small edges that do not move together should work better than one. Does that happen with
the signals of the earlier cases, and do they really move separately?

## Method

Three signals on the same ten ETFs, unchanged:

- **Trend:** hold each asset only if it rose over the past 12 months (decided monthly).
- **Momentum:** hold the three that rose the most over the past year (decided monthly).
- **Reversal:** hold the three that fell the most over the past five days (decided every 5 days).

Each one gets a part of the capital, and when one sells what another buys only the difference is
traded. The capital is split in two ways, both fixed before running: in equal parts, or giving more
to the calmer signal according to the past year (equal risk).

Run it: [`run_portfolio.py`](../run_portfolio.py).

## Results

After costs, 2008-04 to 2024-12:

| Portfolio | CAGR | Sharpe | Max drawdown | Worst day | Worst month | Orders/year |
|---|---|---|---|---|---|---|
| Trend alone | 3.2 % | 0.53 | -15.2 % | -4.1 % | -6.2 % | 63 |
| Momentum alone | 6.9 % | 0.58 | -25.5 % | -4.5 % | -14.0 % | 40 |
| Reversal alone | 5.5 % | 0.38 | -39.0 % | -10.2 % | -12.1 % | 245 |
| Combined, equal capital | 5.5 % | 0.55 | -24.5 % | -5.7 % | -8.9 % | 331 |
| Combined, equal risk | 4.3 % | 0.50 | -24.5 % | -5.2 % | -8.4 % | 349 |
| Equal weight, no signal | 4.8 % | 0.48 | -34.5 % | -5.5 % | -15.2 % | 88 |

Correlation of daily returns. The last column subtracts from each signal the return of holding all
ten, to leave only what the signal does differently:

| Pair | All days | Worst 10 % of months | Without the market |
|---|---|---|---|
| Trend and momentum | 0.84 | 0.82 | 0.66 |
| Trend and reversal | 0.53 | 0.56 | -0.21 |
| Momentum and reversal | 0.46 | 0.45 | -0.10 |

## Interpretation

Combining softens the worst month compared with momentum alone, at a slightly lower Sharpe. It does
not do more because the signals overlap: all of them only buy, so they rise and fall with the
market, and trend and momentum are close to being the same bet. Reversal is the one that behaves
differently, but it is also the weakest, so it adds little. Correlations did not rise in the worst
months here, although they often do.

## Limits

- Three signals on ten ETFs. The differences in Sharpe are small and could be noise.
- The signals come from earlier cases, on the same period, so this is not a test on unseen data.
