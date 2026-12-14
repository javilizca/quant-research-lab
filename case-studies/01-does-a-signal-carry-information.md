# Does a signal carry information, and does it pay?

**Short answer:** one-day reversal shows up but does not pay its cost; momentum would pay, but
the evidence for it is weak.

![Information profile of two signals](../figures/signals.png)

## The question

Before building a strategy: is there anything in the signal, at which horizon, and is it larger
than the cost of trading it?

## Method

Two textbook signals on ten ETFs, 2008-2024: 12-month momentum (skipping the last month) and
5-day reversal. On each date the top three assets are compared with the average of all ten, and
with three assets picked at random (2,000 times). Entry at the next open. Formation dates do not
overlap. Signals and horizons were fixed before running; all eight cells are shown.

Run it: [`run_signals.py`](../run_signals.py). Yahoo revises prices, so the last decimal can differ
between downloads.

## Step 1: is there information?

Excess over all assets, in basis points per holding period. In brackets, the share of random
picks that did at least as well.

| Signal | 1 day | 5 days | 21 days | 63 days |
|---|---|---|---|---|
| Momentum | 0.8 (0.12) | 5.9 (0.04) | 20.3 (0.07) | 23.9 (0.29) |
| Reversal | **2.1 (0.001)** | 3.7 (0.13) | -18.3 (0.91) | -65.9 (0.95) |

A round trip costs about **3.4 bps**.

The t statistic of the same excess, from the spread of the signal's own results:

| Signal | 1 day | 5 days | 21 days | 63 days |
|---|---|---|---|---|
| Momentum | 0.8 | 1.2 | 1.0 | 0.5 |
| Reversal | 1.9 | 0.7 | -1.0 | -1.2 |

Reading the two tables:

- **Reversal at one day is the clearest result and does not pay.** Random picks almost never do as
  well, though the t statistic is only 1.9. At 2.1 bps it is smaller than the cost of trading it.
- **The two measures disagree.** The random control asks whether other picks would have done as
  well. The t statistic also counts how uneven the signal's own results are.
- **Momentum is large enough to pay, but uncertain.** At 5 and 21 days the excess is above cost.
  With eight cells tested, a 0.04 is not convincing on its own.
- Detecting a signal and making money from it are different questions.

## Step 2: with a stop, measured in R

The same picks held 5, 21 or 63 days, with and without a stop two weekly standard deviations below
the entry. The stop was fixed before running and not tuned. R is the net return divided by that
distance, so calm and volatile assets are comparable.

| Signal | Days | Stop | Mean R | All assets, mean R | t of the difference | Winners |
|---|---|---|---|---|---|---|
| Momentum | 5 | no / yes | 0.04 / 0.04 | 0.02 / 0.02 | 2.4 / 2.3 | 56 % / 56 % |
| Momentum | 21 | no / yes | 0.21 / 0.17 | 0.09 / 0.10 | 2.4 / 1.8 | 63 % / 59 % |
| Momentum | 63 | no / yes | 0.58 / 0.35 | 0.35 / 0.28 | 1.7 / 0.5 | 62 % / 48 % |
| Reversal | 5 | no / yes | 0.02 / 0.02 | 0.02 / 0.02 | 0.1 / 0.3 | 55 % / 55 % |
| Reversal | 21 | no / yes | 0.04 / 0.05 | 0.09 / 0.10 | -1.3 / -1.2 | 56 % / 54 % |
| Reversal | 63 | no / yes | 0.21 / 0.19 | 0.35 / 0.28 | -1.1 / -0.8 | 53 % / 42 % |

- A positive mean R is not an edge: holding every asset also earns it. The difference is what counts.
- The stop did not improve momentum, and at longer holds it removed much of its advantage.
- Momentum looks stronger in R than in basis points, because R gives calmer assets more weight.
  Twelve cells were tried, so a t of 2.4 is weak evidence.

## Limits

Ten assets is very little: only large effects can be seen. Charging a full round trip per period
overstates the cost of momentum, whose holdings change slowly.
