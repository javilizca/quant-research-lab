# Sizing positions by risk: does a better volatility forecast help?

**Short answer:** no. The new forecast guessed volatility better, but the portfolio built with it
was no better. Neither forecast improved the Sharpe ratio much over not using one at all.

## The question

A portfolio should not put the same money into a calm asset and a wild one. Here each of ten ETFs
can get up to a tenth of the money, and less when it is expected to move a lot: with a forecast of
20 % a year, twice the 10 % limit, it gets half. The rest stays in cash.

This needs a forecast of how much each asset will move next month. Returns are very hard to
forecast, but volatility is not so hard: calm and agitated periods tend to last. The simplest
forecast is "the same as last month". Is it worth using a better one?

## Method

The better forecast is the **HAR model** (Corsi, 2009), which predicts the coming volatility from
that of the last day, week, month and quarter. It is fitted on ten ETFs together and refitted every
year using only past data. Month ends, 2010-04 to 2024-12.

Forecasts are judged in two ways:

- **QLIKE**, a usual measure of error for volatility, which penalises underestimating more than
  overestimating. Lower is better.
- **Rank correlation** with what happened afterwards: 1 means the order was guessed perfectly.

Then each forecast sizes the same portfolio: every asset gets an equal share, reduced when its
forecast volatility is above 10 % a year.

Run it: [`run_volatility.py`](../run_volatility.py).

## Results

| Forecast | QLIKE mean | QLIKE median | Rank correlation |
|---|---|---|---|
| Last month's volatility | 0.452 | 0.107 | 0.79 |
| HAR | **0.383** | **0.086** | **0.81** |

*Equal weight* is the reference: every asset always gets its full tenth.

| Portfolio sized with | CAGR | Sharpe | Max drawdown | Worst day | Worst month | Orders/year |
|---|---|---|---|---|---|---|
| Last month's volatility | 3.5 % | **0.63** | **-13.1 %** | **-2.9 %** | **-4.8 %** | 99 |
| HAR | 3.4 % | 0.60 | -14.4 % | -3.5 % | -5.4 % | 95 |
| No forecast (equal weight) | 5.3 % | 0.62 | -19.9 % | -5.5 % | -8.6 % | 85 |

## Interpretation

- **Sizing by risk makes the falls smaller, and the return too.** Against equal weight, the worst
  fall goes from -19.9 % to about -13 or -14 %, and the yearly return from 5.3 % to about 3.5 %,
  because part of the money stays in cash. The Sharpe ratio is about the same.
- **A better forecast is not a better portfolio.** HAR makes smaller errors, yet the portfolio ends
  with a slightly lower Sharpe and deeper falls.
- **Judge a model by its use,** not only by its forecast error.
- **The same happened in the private project:** scaling stop and target levels by volatility helped,
  but the simple forecast did at least as well as HAR.

## Limits

The difference between the two sized portfolios is small and no significance test was run on it, so it
could be noise.
