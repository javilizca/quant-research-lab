# Do technical rules pay in intraday currency trading?

**Short answer:** no. None of the five strategies passed the criteria written beforehand.

## The question

Classic technical rules are widely used on currencies. The question is whether they earn more than
they cost when positions last hours.

## Method

1. 31 rules (oscillators, breakouts, pivots, Fibonacci levels, trend lines) were explored on 9
   currency pairs, with 15-minute and 1-hour bars, using **2010-2017 only**.
2. Fibonacci levels were compared with arbitrary levels, to see whether they are special.
3. Five strategies were chosen, and the conditions to accept them were written down before looking
   at 2018-2024 (*pre-registration*).
4. They were run once on 2018-2024, with measured trading costs.

The five strategies:

- **Asian-session breakout, faded:** bet against a price that breaks its recent range overnight.
- **Oscillators together:** bet on a reversal when three indicators of excess agree.
- **Pivot rejection in Asia:** bet on a reversal when the price touches a level taken from the
  previous day and turns back.
- **False breakout:** the same when, in a quiet market, the price pokes beyond yesterday's high or
  low and returns.
- **Commodity currencies:** the four above together, on the Australian and New Zealand dollars.

To pass, a strategy had to make money after costs, do so in both halves of the period and without
its best 1 % of trades, beat entries at random times and be unlikely to be luck after five attempts.

The intraday data and code are in the private project.

## Results

Average result per trade, in basis points (100 bps = 1 %):

| Strategy | Trades | Before costs | Cost | After costs |
|---|---|---|---|---|
| Asian-session breakout, faded | 3,621 | +1.39 | 2.45 | -1.07 |
| Oscillators together | 5,114 | -0.13 | 2.39 | -2.52 |
| Pivot rejection in Asia | 2,254 | +1.52 | 2.48 | -0.96 |
| False breakout | 2,945 | -0.07 | 2.41 | -2.49 |
| Commodity currencies | 1,960 | +4.28 | 3.13 | +1.14 |

## Interpretation

Only the last one made money, and too little to tell it apart from luck: its t statistic is 0.65,
when more than 2 was needed. The test was also weak for it, with a 22 % chance of passing even if
the effect were real.

In these pairs, prices do tend to turn back after sharp moves, but the effect shrank between the two
periods and fell below the cost. Fibonacci levels behaved like arbitrary levels, and adding stop
losses made the results worse. Having written the conditions first left no room to argue for the
fifth strategy afterwards.

## Limits

- Results apply to holding periods of hours in these currencies, not to longer ones.
- The data and code are private, so this case cannot be run from this repository.
