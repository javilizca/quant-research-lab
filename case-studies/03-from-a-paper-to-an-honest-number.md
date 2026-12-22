# Replicating a published trading strategy: how much of the result was real?

**Short answer:** the paper reports a Sharpe of 4.58. Replicating its method gives between 0.5 and
0.7, close to buying the index, and 0.31 when only the companies that were in the S&P 500 on each
date can be bought. The paper's numbers could not be reproduced.

## The paper

Jeong and Gu, "Pro Trader RL", *Expert Systems with Applications* 254 (2024). A technical rule finds
candidates and two reinforcement learning agents decide what to do with them: one buys, the other
sells. It reports, for October 2017 to October 2023, an annual return of 65.3 %, a Sharpe ratio of
4.58 and a maximum drawdown of 8.4 %. The Dow Jones, in the same table, makes 6.7 % a year.

## The strategy

This is how it works, day by day, following the paper as closely as its text allows:

1. **Signal.** A stock is proposed when its price rises above the highest of the previous 20 days.
2. **Buy agent.** It reads 65 numbers about that stock and the market on that day: price shape,
   trend, volatility, volume, strength against the index and how many stocks are rising or falling.
   It returns the probability that the trade makes 10 % or more, measured until the price falls below
   its lowest of the previous 20 days.
3. **Purchase.** Up to 10 positions of 10 % of the capital each. Free places go to the proposals with
   the highest probability, if it is above 0.5, at the next day's opening price. Each trade pays a
   0.1 % fee.
4. **Sell agent.** Every day, for each position, it reads the same 65 numbers plus the gain since
   purchase. The position is sold when its probability of selling exceeds that of holding by more
   than 0.85.
5. **Safety exits.** A position is closed if it falls 10 %, or if after 20 days it has not gained
   more than 10 %.

Both agents are small neural networks trained with PPO on the period 2005 to October 2017. The buy
agent is rewarded for telling apart signals that worked from signals that failed, in equal numbers.
The sell agent practises on the 120 days after signals that worked: selling with a gain of 10 % or
more is rewarded (more the closer to the best day), selling earlier is penalised, and holding is
rewarded while the gain is below 10 % and penalised once it is above.

## Results

Test period of the paper, 2017-10-16 to 2023-10-15, with a 0.1 % fee per trade. Each figure is the
median of 5 training runs.

| Version | Sharpe | Annual return | Max drawdown | Sharpe range of the 5 runs |
|---|---|---|---|---|
| **Paper** | **4.58** | **65.3 %** | **8.4 %** | |
| 1,465 stocks, SuperTrend in dollars, as the paper has it | 0.70 | 18.8 % | -38.6 % | 0.39 to 1.22 |
| 1,465 stocks, SuperTrend as a ratio to the price | 0.55 | 12.9 % | -40.5 % | 0.12 to 0.91 |
| 500 stocks of the S&P 500, today's list | 0.48 | 8.5 % | -33.3 % | 0.40 to 0.91 |
| 500 stocks of the S&P 500, members on each date | 0.31 | 3.8 % | -29.4 % | 0.29 to 0.70 |
| Dow Jones | 0.42 | 6.6 % | -37.1 % | |

- **Universe.** The paper uses 1,465 stocks of the S&P 500, 400 and 600, without saying as of which
  date or whether past members are included. The replication takes today's lists. Only for the
  S&P 500 is the history of members available, so that is the only case where the bias of choosing
  today's list can be measured: it cuts the Sharpe from 0.48 to 0.31.
- **The dollar price.** The paper feeds one indicator, the SuperTrend, as a price in dollars. Prices
  adjusted for later splits tend to reveal which stocks went up a lot, because those are the ones that
  split. Using it that way raises the Sharpe from 0.55 to 0.70, but the runs overlap so much that five of
  them cannot separate the two.
- **The sell agent.** With the S&P 500 and today's list, the strategy without the sell agent, only
  with the safety exits, has a Sharpe of 0.84, better than with it. With members on each date it is
  0.39 against 0.31.
- **The training run matters.** The same recipe gives from 0.12 to 0.91.
- **The index.** The Dow Jones comes out at 0.42 here against 0.46 in the paper, so the dates and
  the data are consistent.

None of the versions comes near 4.58. The paper also contradicts itself: its table by market period
gives a maximum drawdown of 26.3 % for January to July 2020, which is inside the test period and
greater than the 8.4 % it reports for the whole period. That cannot be true at the same time.

## Interpretation

The strategy is not worth much beyond what holding the index gives, and the gap to the paper cannot
be explained by one cause. Choosing from today's list of companies and using the dollar price
overstate the result, but neither accounts for a distance of this size. A Sharpe of 4.6 over six years that
include 2020 would be exceptional; the best version here reaches 0.70, and its best single run 1.22.

## Limits

- The data is not included, so this case cannot be run from this repository.
- The paper does not give some details. Chosen here: 5 million training steps per agent, keeping
  the last model, and 8 parallel environments. The paper reports stopping early, after 5,967 epochs
  for the buy agent and 4,622 for the sell agent, but not the rule used to stop or how many steps an
  epoch has, so its training may have been longer than this one.
- The paper does not normalise the number of rising and falling stocks. With 1,465 stocks it takes
  values in the hundreds, and in a first attempt the sell agent did not learn to sell (median Sharpe
  0.55, the same as the table). All 1,465-stock versions in the table turn them into percentages.
- Today's list of companies still applies to the 1,465-stock versions, so they are favoured.
- The Sharpe ratio is computed without subtracting the interest rate, which the paper does. This
  makes the figures here slightly higher.
- Five training runs per version is not many, as their range shows.
