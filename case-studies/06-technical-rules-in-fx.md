# Do technical rules pay in intraday currency trading?

**Short answer:** no. None of the four strategies passed the criteria written beforehand.

## The question

Classic technical rules are widely used on currencies. The question is whether they earn more than
they cost when positions last hours.

## Method

1. 31 rules (oscillators, breakouts, pivots, Fibonacci levels, trend lines) were explored on 9
   currency pairs, with 15-minute and 1-hour bars, using **2010-2017 only**.
2. Fibonacci levels were compared with arbitrary levels, to see whether they are special.
3. Four strategies were chosen.
4. They were run once on 2018-2024, with measured trading costs.

## The strategies

In the 2010-2017 exploration, breakouts lost money and sharp moves tended to turn back, so the
strategies bet on a reversal. All use 1-hour bars and hold one position per pair on seven major
currency pairs. The sell side mirrors the buy side.

| Strategy | The bet | Exact rule to buy |
|---|---|---|
| Asian-session breakout, faded | against a price that breaks its recent range overnight | close below the low of the last 20 bars, between 19:00 and 03:00 New York time |
| Oscillators together | on a reversal when three indicators of excess agree | RSI(2) below 5, close under the lower Bollinger band (20, 2) and stochastic below 20 |
| Pivot rejection in Asia | on a reversal when the price touches a level taken from the previous day and turns back | price dips under the previous day's first support and closes above it, in the Asian session |
| False breakout | the same when, in a quiet market, the price pokes beyond yesterday's range and returns | price dips under yesterday's low and closes above it, with ADX(14) below 20 |

## Choosing the settings

**How long to hold and how to exit.** Each strategy was tried holding 12 or 24 hours, and leaving
either by time or at a target with a stop loss: 4 × 2 × 2 = 16 combinations, on 2010-2017. Holding
24 hours and leaving by time was best for all four.

**Indicator values.** The strategies use the usual textbook values. After the study, other values
were tried on 2010-2017 to see whether the results depend on that choice. Nothing was changed
because of it.

| Strategy | Values tried | Combinations that made money |
|---|---|---|
| Asian-session breakout, faded | range of 10, 20, 40 or 55 bars; three night windows | 9 of 12 |
| Oscillators together | three levels each for RSI, Bollinger and stochastic | 16 of 27 |
| Pivot rejection in Asia | level closer, as usual or farther; three night windows | 5 of 9 |
| False breakout | ADX limit of 15, 20, 25, 30 or none | 1 of 5 |

The false breakout only made money with the value used, so its result in 2010-2017 was fragile.

## Acceptance conditions

The conditions to accept a strategy were written down before looking at 2018-2024
(*pre-registration*). All five had to be met:

1. Positive result after measured trading costs.
2. A t statistic of at least 2.32, stricter than usual because several strategies were tried.
3. Better than random entries: 100 draws with the same number of trades, directions and hours of
   the day.
4. Positive in both 2018-2020 and 2021-2024.
5. Positive without its best 1 % of trades.

The intraday data and code are in the private project.

## Results

Average result per trade, in basis points (100 bps = 1 %):

| Strategy | Trades | Before costs | Cost | After costs | t statistic |
|---|---|---|---|---|---|
| Asian-session breakout, faded | 3,621 | +1.39 | 2.45 | -1.07 | -0.87 |
| Oscillators together | 5,114 | -0.13 | 2.39 | -2.52 | -2.38 |
| Pivot rejection in Asia | 2,254 | +1.52 | 2.48 | -0.96 | -0.64 |
| False breakout | 2,945 | -0.07 | 2.41 | -2.49 | -2.13 |

## Interpretation

None of the four made money after costs, and all four t statistics are negative. Their Sharpe
ratios were also negative, so there is no good result to correct for luck with a deflated Sharpe.
The test was weak: each had less than a 10 % chance of passing even if the effect of 2010-2017 were
real.

In these pairs, prices do tend to turn back after sharp moves, but the effect shrank between the two
periods and fell below the cost. Fibonacci levels behaved like arbitrary levels, and adding stop
losses made the results worse.

## Limits

- Only positions held for hours, up to one day, were tested. These rules could behave differently
  with positions held for weeks or months.
- The data and code are private, so this case cannot be run from this repository.
