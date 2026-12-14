# Does a signal carry information, and does it pay?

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

## Result

Excess over all assets, in basis points per holding period. In brackets, the share of random
picks that did at least as well.

| Signal | 1 day | 5 days | 21 days | 63 days |
|---|---|---|---|---|
| Momentum | 0.8 (0.12) | 5.9 (0.04) | 20.3 (0.07) | 23.9 (0.29) |
| Reversal | **2.1 (0.001)** | 3.7 (0.13) | -18.3 (0.91) | -65.9 (0.95) |

A round trip costs about **3.4 bps**.

## Reading it

- **Reversal at one day is real and does not pay.** It is the clearest result here, and at 2.1 bps
  it is smaller than the cost of trading it.
- **Momentum is large enough to pay, but uncertain.** At 5 and 21 days the excess is above cost.
  With eight cells tested, a 0.04 is not convincing on its own.
- Detecting a signal and making money from it are different questions.

## Limits

Ten assets is very little: only large effects can be seen. Charging a full round trip per period
overstates the cost of momentum, whose holdings change slowly.
