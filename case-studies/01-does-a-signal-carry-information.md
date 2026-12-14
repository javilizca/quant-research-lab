# Does a signal carry information, and does it pay?

**Short answer:** one-day reversal shows up but does not pay its cost; momentum would pay, but
the evidence for it is weak.

## The question and the two signals

Two questions need an answer before turning a signal into a strategy:

1. **Is there information?** Do the assets it picks really behave differently?
2. **Does it pay?** Is that difference larger than what it costs to trade?

A signal can pass the first and fail the second. Optimising a backtest before answering them is an
easy way to fool oneself.

They are asked here of two well-known signals, chosen because they bet on opposite things. Both
are applied to ten ETFs (shares, government and corporate bonds, gold, commodities and real
estate), 2008-2024.

- **Momentum:** what has gone up keeps going up. Buy the three assets with the highest return over
  the past year, leaving out the last month.
- **Reversal:** what has just fallen bounces back. Buy the three that fell the most over the past
  five days.

The ideas come from studies on individual shares (Jegadeesh and Titman, 1993, for momentum;
Jegadeesh, 1990, for short-term reversal). This does not replicate them: it applies the same idea
to ETFs.

Signals and holding periods were fixed before running, and every result is shown.

Run it: [`run_signals.py`](../run_signals.py). Yahoo revises prices, so the last decimal can differ
between downloads.

## Step 1: is there information?

### Method

Each time the signal picks its three assets, they are bought at the next day's opening price and
held for 1, 5, 21 or 63 trading days (a day, a week, a month, a quarter). A new pick is made only
when the previous one has ended.

The result is the **excess**: the return of the three picked assets minus the average return of all
ten. It is given in *basis points* (bps), hundredths of a percent: 100 bps = 1 %.

A positive excess can be luck, so it is checked in two ways:

- **Against random picks.** Three assets are chosen at random on the same dates, 2,000 times. The
  number in brackets is the share of those attempts that did at least as well as the signal. The
  smaller, the harder it is to explain by luck: 0.04 means 4 in 100.
- **t statistic.** The average excess divided by its uncertainty. It grows when the results are
  large, steady and many. Above about 2 is usually taken as unlikely to be luck.

### Results

![Information profile of two signals](../figures/signals.png)

In the chart, the line is the excess of the signal, the grey band holds 90 % of the random picks
and the dashed line is the cost. A signal is interesting where the line leaves the band **and**
sits above the cost.

Excess in bps, with the share of random picks as good in brackets:

| Signal | 1 day | 5 days | 21 days | 63 days |
|---|---|---|---|---|
| Momentum | 0.8 (0.12) | 5.9 (0.04) | 20.3 (0.07) | 23.9 (0.29) |
| Reversal | **2.1 (0.001)** | 3.7 (0.13) | -18.3 (0.91) | -65.9 (0.95) |

t statistic of the same excess:

| Signal | 1 day | 5 days | 21 days | 63 days |
|---|---|---|---|---|
| Momentum | 0.8 | 1.2 | 1.0 | 0.5 |
| Reversal | 1.9 | 0.7 | -1.0 | -1.2 |

Buying and later selling costs about **3.4 bps** (commission, the gap between buying and selling
prices, and market impact).

### Interpretation

- **Reversal at one day is the clearest result and does not pay.** Random picks almost never do as
  well, but it earns 2.1 bps and costs 3.4.
- **Momentum earns more than its cost at 5 and 21 days, but the evidence is weak.** Eight cases
  were tested, and with that many, one result of 0.04 can easily appear by chance.
- **The two checks do not fully agree.** The random picks ask whether another choice would have
  done as well. The t statistic also penalises a signal whose results swing a lot, which is why
  reversal reaches only 1.9.

## Step 2: with exit rules

### Method

Step 1 asks whether there is information. A strategy also has to decide when to get out, so the
same picks are traded with a **stop loss** (sell if the price falls a set distance, to limit the
loss) and a **take profit** (sell if it rises twice that distance, to lock in the gain). The stop
distance is two typical weekly moves of each asset, so it is wider for volatile ones. Both were
fixed before running and are checked at each close.

Results are given in **R**: the gain or loss of a trade divided by what was risked, the distance to
the stop. Losing that whole distance is -1 R and earning twice as much is +2 R, which makes calm
and volatile assets comparable. Markets tend to rise, so a positive R proves nothing on its own:
each figure is followed, in brackets, by the result of the same trade in all ten assets.

### Results

Mean R of the signal's picks (all ten assets):

| Signal | Days held | No exits | Stop loss | Stop loss and take profit |
|---|---|---|---|---|
| Momentum | 5 | 0.04 (0.02) | 0.04 (0.02) | 0.04 (0.02) |
| Momentum | 21 | 0.21 (0.09) | 0.17 (0.10) | 0.18 (0.10) |
| Momentum | 63 | 0.58 (0.35) | 0.35 (0.28) | 0.26 (0.20) |
| Reversal | 5 | 0.02 (0.02) | 0.02 (0.02) | 0.02 (0.02) |
| Reversal | 21 | 0.04 (0.09) | 0.05 (0.10) | 0.04 (0.10) |
| Reversal | 63 | 0.21 (0.35) | 0.19 (0.28) | 0.09 (0.20) |

t statistic of the difference between the two:

| Signal | Days held | No exits | Stop loss | Stop loss and take profit |
|---|---|---|---|---|
| Momentum | 5 | 2.4 | 2.3 | 2.3 |
| Momentum | 21 | 2.4 | 1.8 | 2.0 |
| Momentum | 63 | 1.7 | 0.5 | 0.6 |
| Reversal | 5 | 0.1 | 0.3 | 0.3 |
| Reversal | 21 | -1.3 | -1.2 | -1.5 |
| Reversal | 63 | -1.1 | -0.8 | -1.1 |

### Interpretation

Neither exit helped. At 63 days, momentum falls from 0.58 R to 0.35 with the stop and to 0.26
with both. Holding all ten also does worse with exits: these assets mostly rose, and leaving early
meant missing part of that. Momentum looks stronger here than in step 1, because R gives more
weight to calm assets, but many cases were tried and a t of 2.4 is weak evidence.

## Conclusion

Neither signal is ready to become a strategy. Reversal is visible but too small to pay for itself.
Momentum is large enough, but this data cannot separate it clearly from luck. Detecting a signal
and making money from it are different questions.

## Limits

- Ten assets is very little: only large effects can be seen.
- Charging a full purchase and sale in every period overstates the cost of momentum, whose picks
  change slowly.
