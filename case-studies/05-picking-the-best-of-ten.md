# Picking the best of ten lookbacks

**Short answer:** a Sharpe that looks certain against zero, with no evidence of beating the passive
alternative.

## The question

The [trend filter example](../run_example.py) uses a 252-day lookback, fixed in advance. What if several had been tried and only
the best one shown?

Run it: [`run_multiplicity.py`](../run_multiplicity.py).

## Result

Sharpe ratios across lookbacks of 21 to 378 days range from 0.54 to 0.79. The best is 63 days.

| Check on the best one | Value | Reading |
|---|---|---|
| 90 % block-bootstrap interval of the Sharpe | 0.41 to 1.15 | wide, after 16 years |
| Probabilistic Sharpe ratio against zero | 1.00 | "surely positive" |
| Deflated Sharpe ratio (10 trials, against zero) | 1.00 | survives the multiplicity |
| Probabilistic Sharpe of the return in excess of equal weight | **0.13** | no evidence it adds anything |

As portfolios, after costs, 2008-10 to 2024-12:

| Portfolio | CAGR | Sharpe | Max drawdown | Worst day | Worst month | Orders/year |
|---|---|---|---|---|---|---|
| Best lookback (63 days) | 4.7 % | 0.79 | -8.5 % | -2.1 % | -4.3 % | 66 |
| Equal weight | 6.7 % | 0.67 | -19.9 % | -5.5 % | -8.6 % | 87 |

The best one has the higher Sharpe and the smaller drawdown, and still earns less.

## Lessons

For a long-only strategy, beating zero is close to automatic: simply holding the assets does that.
A deflated Sharpe of 1.00 here says nothing about skill. The comparison that matters is against
the passive alternative.
