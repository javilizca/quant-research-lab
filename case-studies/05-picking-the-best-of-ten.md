# Picking the best of ten lookbacks

## The question

The example uses a 252-day trend filter, fixed in advance. What if several had been tried and only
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

## Lessons

For a long-only strategy, beating zero is close to automatic: simply holding the assets does that.
A deflated Sharpe of 1.00 here says nothing about skill. The comparison that matters is against
the passive alternative.
