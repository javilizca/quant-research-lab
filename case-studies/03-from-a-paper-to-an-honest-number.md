# From a published method to an honest number: Sharpe 1.28 became 0.54

**Short answer:** most of it. A Sharpe of 1.28 became 0.54, below buying the index.

![Sharpe ratio step by step](../figures/sharpe.png)

## Starting point

The idea comes from Jeong and Gu, "Pro Trader RL", *Expert Systems with Applications* 254 (2024):
technical buy signals on stocks, with reinforcement learning deciding what to buy and sell. The
version measured here is simpler and does not use reinforcement learning:

1. A technical rule (dual momentum) proposes which S&P 500 stocks to buy.
2. A gradient-boosted classifier, trained on 2005-2018, ranks those proposals.
3. At most 10 positions are held.
4. A position is closed at +5 %, at -2.5 % or after 5 days.

It first reported an out-of-sample Sharpe of 1.33.

Reading the code raised two suspects. Commissions were set to zero. And the stocks to choose from
were the members of the index **on the day of the study**, used for every past year. So in 2019 the
backtest could buy a company that only joined the index years later, precisely because its price
had risen so much in between. Nobody could have known that in 2019.

## Measurements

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

## Conclusions

- Survivorship bias did most of the damage: testing on today's winners.
- The honest version did not beat buy and hold, and had a deeper drawdown.
- It turned over the portfolio about 130 times a year, paying 2.1 % of capital in costs.
- Ten names produced 64 % of the profit.

## What this does not say

Data is from paid providers, so this case cannot be re-run from this repository.

It is not a like-for-like reproduction of the paper: universe, data and details differ. It shows
what **this** implementation was really worth.

## What changed afterwards

Costs and a point-in-time universe became part of the engine, not options.
