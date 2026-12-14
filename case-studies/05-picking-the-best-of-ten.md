# What happens when only the best of ten is shown?

**Short answer:** its Sharpe looks certain to be above zero, with no evidence that it beats simply
holding the assets.

## The question

The [trend filter example](../run_example.py) buys each of ten ETFs only if it rose over the past
252 days. That number of days, the *lookback*, was fixed in advance. What if ten lookbacks had been
tried and only the best one shown?

## Method

The same filter is run with lookbacks from 21 to 378 days, and the best one is put through four
checks:

- **Bootstrap interval:** the history is reshuffled in blocks many times, to see the range of
  Sharpe ratios it could easily have produced.
- **Probabilistic Sharpe ratio:** the probability that the true Sharpe is above a reference, here
  zero, given the length of the history and the shape of the returns.
- **Deflated Sharpe ratio:** the same, after raising the reference to what the best of ten attempts
  would reach by luck.
- **The same probability on the difference with equal weight**, that is, holding all ten assets in
  equal parts.

Run it: [`run_multiplicity.py`](../run_multiplicity.py).

## Results

Sharpe ratios range from 0.54 to 0.79. The best lookback is 63 days.

| Check on the best one | Value | Reading |
|---|---|---|
| 90 % bootstrap interval of the Sharpe | 0.41 to 1.15 | wide, after 16 years |
| Probabilistic Sharpe against zero | 1.00 | above zero almost for sure |
| Deflated Sharpe against zero | 1.00 | still so after ten attempts |
| Probability of beating equal weight | **0.13** | no evidence of it |

As portfolios, after costs, 2008-10 to 2024-12:

| Portfolio | CAGR | Sharpe | Max drawdown | Worst day | Worst month | Orders/year |
|---|---|---|---|---|---|---|
| Best lookback (63 days) | 4.7 % | 0.79 | -8.5 % | -2.1 % | -4.3 % | 66 |
| Equal weight | 6.7 % | 0.67 | -19.9 % | -5.5 % | -8.6 % | 87 |

## Interpretation

For a strategy that only buys, beating zero is close to automatic, because holding the assets
already does. A deflated Sharpe of 1.00 against zero therefore says nothing about skill. The
comparison that matters is against the passive alternative: the best filter has a higher Sharpe and
a smaller drawdown, but earns less.

## Limits

One family of rules on ten assets. The ten lookbacks give similar results, so they are far from ten
independent attempts.
