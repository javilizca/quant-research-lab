# How much of a backtest was bias?

**Short answer:** most of it. A Sharpe of 1.28 became 0.54, below buying the index.

![Sharpe ratio step by step](../figures/sharpe.png)

## The strategy

The idea comes from Jeong and Gu, "Pro Trader RL", *Expert Systems with Applications* 254 (2024):
technical buy signals on stocks, with reinforcement learning deciding what to buy and sell. The
version measured here is simpler and does not use reinforcement learning:

1. A technical rule proposes S&P 500 stocks: those above their 200-day average and above their
   price of a year ago.
2. A gradient boosting model, trained on 2005-2018, ranks those proposals.
3. At most 10 positions are held.
4. A position is closed at +5 %, at -2.5 % or after 5 days.

It first reported a Sharpe of 1.33 on data not used for training.

## Method

Reading the code raised two suspects:

- **No commissions.** Trading was free.
- **Today's list of companies.** The stocks to choose from were the members of the index on the day
  of the study, used for every past year. In 2019 the backtest could buy a company that only joined
  the index years later, precisely because its price had risen so much in between.

Each one is corrected separately and then both together. **Point-in-time** means that on each date
only the companies then in the index can be bought. The model is the same in every row; what it
adds on its own is measured in [case 2](02-machine-learning-vs-a-simple-rule.md).

The test period is 2018-10 to 2024-12. The engine was rebuilt so that ties are always broken the
same way, which is why the original setup reads 1.28 rather than 1.33.

## Results

| Scenario | Sharpe | CAGR | Max drawdown |
|---|---|---|---|
| Today's index list, no costs (original setup) | 1.28 | 46.2 % | -40.2 % |
| Today's index list, with costs | 1.20 | 42.3 % | -42.5 % |
| Point-in-time members, no costs | 0.61 | 14.5 % | -35.5 % |
| **Point-in-time members, with costs** | **0.54** | **12.2 %** | **-38.1 %** |
| S&P 500 buy and hold | 0.71 | 13.0 % | -33.9 % |

## Interpretation

Most of the result came from choosing among companies already known to have done well. Once that is
corrected, the strategy does not beat buying the index and falls further on the way.

Two more things weigh against it: it replaced the whole portfolio about 130 times a year, paying
2.1 % of capital in costs, and ten stocks produced 64 % of the profit.

Since this study, costs and a point-in-time universe are part of the engine and cannot be switched
off by accident.

## Limits

- Data comes from paid providers, so this case cannot be run from this repository.
- It does not reproduce the paper: universe, data and details differ. It shows what this
  implementation was worth.
