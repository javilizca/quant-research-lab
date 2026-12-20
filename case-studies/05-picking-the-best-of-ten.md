# Ten versions of a strategy: is the best one really good?

**Short answer:** not clearly. It does a little better than simply holding the assets, but by so
little that having picked it out of ten could explain it.

## The question

A simple rule: each month, hold each of ten ETFs (shares, bonds, gold, commodities, property) only
if its price rose over the past N days; otherwise keep that part in cash. N is the *lookback*.

In the [example](../run_example.py) it was set to 252 days, one year, before looking at any result.
But ten values could have been tried and only the best one reported. How much would that flatter the
rule, and would the usual checks notice?

## Method

The rule is run with ten lookbacks from 21 to 378 days. To judge the best one there are two
separate questions:

- **How much to discount for having tried ten?** The more versions are tried, the higher the best
  one comes out by luck. The bar is raised by that amount (deflated Sharpe ratio).
- **Compared with what?** With zero, or with holding the same assets in equal parts (*equal
  weight*).

Run it: [`run_multiplicity.py`](../run_multiplicity.py).

## Results

| Lookback (days) | 21 | 42 | 63 | 84 | 105 | 126 | 189 | 252 | 315 | 378 |
|---|---|---|---|---|---|---|---|---|---|---|
| Sharpe | 0.54 | 0.72 | **0.79** | 0.79 | 0.70 | 0.70 | 0.59 | 0.62 | 0.55 | 0.67 |

Equal weight has 0.67: half of the versions beat it and half do not.

The best is 63 days, with 0.79. Is that good? Three questions, from the easiest to pass to the
hardest:

**1. Is it better than zero?** Yes. Both checks are probabilities, not Sharpe ratios:

- *Probabilistic Sharpe ratio:* the probability that the true Sharpe is above zero. It is 1.00.
- *Deflated Sharpe ratio:* the probability that it is above 0.14, the level that luck alone reaches
  in ten attempts (see question 3). It is also 1.00.

But this only says that the rule makes money, and holding the assets does too.

**2. Is it better than holding the assets?** Probably. It is 0.12 ahead, and in reshuffled versions
of the history it stays ahead 71 times out of 100. That is not enough to be sure.

**3. Could the lead come only from having picked the best of ten?** Yes. Luck alone is expected to
put the best of ten about 0.14 ahead, and ours is 0.12 ahead. The 0.14 is the product of two
numbers:

- 0.09, how much the ten Sharpe ratios differ from each other (their standard deviation);
- 1.57, how many standard deviations above the average the best of ten random draws usually is.

As portfolios, after costs, 2008-10 to 2024-12:

| Portfolio | CAGR | Sharpe | Max drawdown | Worst day | Worst month | Orders/year |
|---|---|---|---|---|---|---|
| Fixed in advance (252 days) | 3.8 % | 0.62 | -15.2 % | -4.1 % | -6.2 % | 62 |
| Best of ten (63 days) | 4.7 % | 0.79 | -8.5 % | -2.1 % | -4.3 % | 66 |
| Equal weight | 6.7 % | 0.67 | -19.9 % | -5.5 % | -8.6 % | 87 |

## Interpretation

- **Choosing afterwards changes the answer.** With the lookback fixed in advance the rule was behind
  holding the assets (0.62 against 0.67). By picking the best of ten it is ahead.
- **Zero is the wrong benchmark** for a strategy that only buys: it passes even after discounting
  the ten attempts.
- **Both corrections are needed:** the right benchmark and a discount for the number of attempts.
- **Same risk.** The rule is often partly in cash, so it earns less but also falls less. That is why
  the comparison uses the Sharpe ratio and not the return.

## Limits

One family of rules on ten assets. The ten lookbacks give similar results, so they are far from ten
independent attempts. The 0.14 is therefore a rough guide, not a formal test.
