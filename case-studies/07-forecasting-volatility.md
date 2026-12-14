# Volatility is predictable. A better forecast is not always a better portfolio

## The question

Returns are very hard to forecast; volatility is persistent. Can a standard model beat "use last
month's volatility", and does it matter for position sizing?

## Method

HAR model (Corsi, 2009) on log volatility with its classic horizons (1, 5, 21, 63 days), one set
of coefficients for ten ETFs, refitted every year on past data only. Month ends, 2010-04 to
2024-12. Each asset gets an equal slot, scaled down when its forecast volatility is above 10 %.

Run it: [`run_volatility.py`](../run_volatility.py).

## Result

| Forecast | QLIKE mean | QLIKE median | Rank correlation |
|---|---|---|---|
| Last month's volatility | 0.452 | 0.107 | 0.79 |
| HAR | **0.383** | **0.086** | **0.81** |

| Portfolio sized with | CAGR | Sharpe | Max drawdown | Worst day | Worst month | Orders/year |
|---|---|---|---|---|---|---|
| Last month's volatility | 3.5 % | **0.63** | **-13.1 %** | **-2.9 %** | **-4.8 %** | 99 |
| HAR | 3.4 % | 0.60 | -14.4 % | -3.5 % | -5.4 % | 95 |

## Lessons

HAR is clearly the better **forecast** and still did not build a better **portfolio** here. Early
tests on S&P 500 stocks in the private project found the same. A later test there, where the
forecast set the width of exit barriers, did favour HAR, so the answer depends on what the
forecast is used for. A forecasting metric is not the goal.

## Limits

No significance test on the difference between the two portfolios; it is small and could be noise.
