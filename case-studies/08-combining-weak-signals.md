# Is a portfolio of weak signals better than each one alone?

**Short answer:** not better than the best one. The three signals move too much together for the
mix to remove much risk.

## The question

Several small edges that do not move together should work better than one. Does that happen with
the signals of the earlier cases, and do they really move separately?

## How combining works

With a part `w` of the capital in each strategy, **the return is the weighted average**, whatever
the correlation:

    return = w1*r1 + w2*r2 + w3*r3

**The risk does depend on the correlation** `rho` between each pair:

    variance = sum of wi^2 * sigma_i^2  +  sum over pairs i != j of wi * wj * sigma_i * sigma_j * rho_ij

So the Sharpe ratio (return over risk) improves only as far as the risk falls. With `N` strategies
of the same Sharpe ratio, volatility and correlation, in equal parts:

    combined Sharpe = single Sharpe * sqrt(N / (1 + (N - 1) * rho))

For three strategies with a Sharpe of 0.50 each:

| Correlation | Volatility, compared with one alone | Combined Sharpe |
|---|---|---|
| 1.0 | 100 % | 0.50 |
| 0.84 | 95 % | 0.53 |
| 0.6 | 86 % | 0.58 |
| 0.3 | 73 % | 0.68 |
| 0 | 58 % | 0.87 |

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
| Hold all ten (no rule) | 4.8 % | 0.48 | -34.5 % | -5.5 % | -15.2 % | 88 |

*Hold all ten* is the reference: the ten ETFs in equal parts, always.

Correlation of daily returns. The last column subtracts from each signal the return of holding all
ten, to leave only what the signal does differently:

| Pair | All days | Worst 10 % of months | Without the market |
|---|---|---|---|
| Trend and momentum | 0.84 | 0.82 | 0.66 |
| Trend and reversal | 0.53 | 0.56 | -0.21 |
| Momentum and reversal | 0.46 | 0.45 | -0.10 |

## Interpretation

- **The formula explains the result.** The correlations are about 0.6 on average. With the real
  volatilities the formula predicts a Sharpe of 0.56 for the mix in equal parts, and 0.55 was
  obtained. Volatility falls only from 12.5 % (average of the three) to 10.7 %.
- **Why it does not beat momentum (0.58):** the signals overlap, and reversal, the most different
  one, is also the weakest and the most volatile.
- **The overlap is mostly the market.** All three only buy, so they rise and fall together. Without
  the market the correlations are 0.66, -0.21 and -0.10.
- **It does soften the worst month** compared with momentum alone. Correlations did not rise in the
  worst months here, although they often do.

## Limits

- Three signals on ten ETFs. The differences in Sharpe are small and could be noise.
- The signals come from earlier cases, on the same period, so this is not a test on unseen data.
