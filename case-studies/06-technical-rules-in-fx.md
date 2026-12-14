# Five technical strategies in FX, all rejected

**Short answer:** no. None of the five strategies passed the criteria written beforehand.

## The question

Do classic technical rules pay for their costs in intraday currency trading?

## Method

1. Explored 31 rules (oscillators, breakouts, pivots, Fibonacci levels, trend lines) on 9 pairs,
   15-minute and 1-hour bars, **2010-2017 only**.
2. Compared Fibonacci levels against **arbitrary control levels**.
3. Froze five strategies and their pass criteria in writing before opening 2018-2024.
4. Ran once, with measured spreads.

The intraday data and code are in the private project.

## Result

| Strategy | Trades | Gross (bps) | Cost (bps) | Net (bps) |
|---|---|---|---|---|
| Fade the Asian-session breakout | 3,621 | +1.39 | 2.45 | -1.07 |
| Oscillator confluence | 5,114 | -0.13 | 2.39 | -2.52 |
| Pivot rejection in Asia | 2,254 | +1.52 | 2.48 | -0.96 |
| False breakout in a range | 2,945 | -0.07 | 2.41 | -2.49 |
| Reversion in commodity currencies | 1,960 | +4.28 | 3.13 | +1.14 |

None met the pre-registered criteria. The last one was positive but too weak to distinguish from
luck (t = 0.65), and the test had low power (22 %).

## Lessons

- Intraday FX does mean-revert, but the effect shrank between the two periods and fell below cost.
- Fibonacci levels performed like arbitrary levels.
- Stops made things worse in a mean-reverting market.
- Writing the criteria first is what made it easy to say no to the fifth strategy.
