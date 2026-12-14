# Does a better volatility forecast make a better portfolio?

**Short answer:** not here. The forecast was better, the portfolio was not.

## The question

Returns are very hard to forecast, but volatility is persistent: calm and agitated periods tend to
last. A forecast of it is used to decide how much to invest in each asset. Does a better forecast
than "the same as last month" improve the result?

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

| Portfolio sized with | CAGR | Sharpe | Max drawdown | Worst day | Worst month | Orders/year |
|---|---|---|---|---|---|---|
| Last month's volatility | 3.5 % | **0.63** | **-13.1 %** | **-2.9 %** | **-4.8 %** | 99 |
| HAR | 3.4 % | 0.60 | -14.4 % | -3.5 % | -5.4 % | 95 |

## Interpretation

HAR is clearly the better forecast and still did not build a better portfolio. Whether it helps
depends on what the forecast is used for: in the private project it did help to set stop and target
levels. The measure that counts is the one of the final use.

## Limits

The difference between the two portfolios is small and no significance test was run on it, so it
could be noise.
