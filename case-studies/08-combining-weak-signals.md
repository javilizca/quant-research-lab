# Is a portfolio of weak signals better than each one alone?

**Short answer:** better than holding everything with no signal, but not better than the best
signal on its own.

## The question

Several small, weakly correlated edges should beat one. Does that happen with the signals of the
earlier cases, and are they really uncorrelated?

## Method

The same ten ETFs and three signals, unchanged: the 12-month trend filter and top-three momentum,
both decided monthly, and top-three 5-day reversal, decided every 5 days. Each gets a slice of
capital and orders are netted. Two ways of slicing, fixed before running: equal capital, and equal
risk (more capital to the calmer signal, from the past year of returns).

Run it: [`run_portfolio.py`](../run_portfolio.py).

## Result

After costs, 2008-04 to 2024-12:

| Portfolio | CAGR | Sharpe | Max drawdown | Worst day | Worst month | Orders/year |
|---|---|---|---|---|---|---|
| Trend alone | 3.2 % | 0.53 | -15.2 % | -4.1 % | -6.2 % | 63 |
| Momentum alone | 6.9 % | 0.58 | -25.5 % | -4.5 % | -14.0 % | 40 |
| Reversal alone | 5.5 % | 0.38 | -39.0 % | -10.2 % | -12.1 % | 245 |
| Combined, equal capital | 5.5 % | 0.55 | -24.5 % | -5.7 % | -8.9 % | 331 |
| Combined, equal risk | 4.3 % | 0.50 | -24.5 % | -5.2 % | -8.4 % | 349 |
| Equal weight, no signal | 4.8 % | 0.48 | -34.5 % | -5.5 % | -15.2 % | 88 |

Correlation of daily returns:

| Pair | All days | Worst 10 % of months | In excess of equal weight |
|---|---|---|---|
| Trend and momentum | 0.84 | 0.82 | 0.66 |
| Trend and reversal | 0.53 | 0.56 | -0.21 |
| Momentum and reversal | 0.46 | 0.45 | -0.10 |

## Lessons

- **Long-only signals share the market,** so their returns move together. What is left after
  removing equal weight is much less correlated, and that is where diversification can come from.
- **Low correlation is not enough.** Reversal is the most different signal and also the weakest, so
  it adds little. Trend and momentum are close to being the same bet.
- Combining gave a smoother worst month than momentum alone, at a slightly lower Sharpe.
- Correlations did not rise in the worst months here, although they often do.

## Limits

Three signals on ten ETFs. The differences in Sharpe are small and could be noise. The signals were
taken from earlier cases, on the same period, so this is not a test on unseen data.
