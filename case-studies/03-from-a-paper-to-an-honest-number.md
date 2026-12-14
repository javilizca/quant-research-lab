# From a published method to an honest number: Sharpe 1.28 became 0.54

![Sharpe ratio step by step](../figures/sharpe.png)

## Starting point

I implemented the method in Jeong and Gu, "Pro Trader RL", *Expert Systems with Applications*
254 (2024): technical buy signals on stocks, filtered by a trained model, with fixed exit rules.
My version used a gradient-boosted classifier on S&P 500 stocks and first reported an
out-of-sample Sharpe of 1.33.

Reading my own code raised two suspects: commissions were set to zero, and the universe was the
list of **today's** index members, applied to the past. Many of those companies joined the
index precisely because they went on to do well.

## What I measured

Test period 2018-10 to 2024-12, never used in training. Same trained model in every row.
"Point-in-time" means that on each date only the companies then in the index can be bought. The
engine was rebuilt with deterministic tie-breaking, so the original setup reads 1.28 rather than
the 1.33 first reported.

| Scenario | Sharpe | CAGR | Max drawdown |
|---|---|---|---|
| Today's index list, no costs (original setup) | 1.28 | 46.2 % | -40.2 % |
| Today's index list, with costs | 1.20 | 42.3 % | -42.5 % |
| Point-in-time members, no costs | 0.61 | 14.5 % | -35.5 % |
| **Point-in-time members, with costs** | **0.54** | **12.2 %** | **-38.1 %** |
| S&P 500 buy and hold | 0.71 | 13.0 % | -33.9 % |

## What I concluded

- Survivorship bias did most of the damage: testing on today's winners.
- The honest version did not beat buy and hold, and had a deeper drawdown.
- It turned over the portfolio about 130 times a year, paying 2.1 % of capital in costs.
- Ten names produced 64 % of the profit.

## What this does not say

Data is from paid providers, so this case cannot be re-run from this repository.

It is not a like-for-like reproduction of the paper: universe, data and details differ. It shows
what **my** implementation was really worth.

## What changed afterwards

Costs and a point-in-time universe became part of the engine, not options.
