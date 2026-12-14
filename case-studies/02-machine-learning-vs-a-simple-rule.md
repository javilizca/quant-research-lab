# Machine learning against a simple rule

**Short answer:** not here. The simple momentum rule did better than both models.

## The question

Do trained models rank assets better than "buy last year's winners", or than chance?

## Method

Ten ETFs. Inputs: past returns over 5, 21, 63 and 252 days and recent volatility, each ranked
across assets. Target: beating the median over the next 21 days. Logistic regression and a shallow
gradient boosting, refitted every year on past data only, with overlapping outcomes purged.
Settings were fixed before running and not tuned.

Run it: [`run_ml.py`](../run_ml.py). Yahoo revises prices, so portfolio figures can move by a few
tenths between downloads.

## Result

Top three against all assets, 2011-2024:

| Ranking | Excess per 21 days (bps) | Share of random picks as good |
|---|---|---|
| Logistic regression | 11.4 | 0.18 |
| Gradient boosting | 8.0 | 0.26 |
| Momentum rule | **23.8** | **0.04** |

Monthly portfolios after costs:

| Portfolio | CAGR | Sharpe | Max drawdown | Worst day | Worst month | Orders/year |
|---|---|---|---|---|---|---|
| Logistic regression | 4.9 % | 0.42 | -29.5 % | -9.8 % | -11.1 % | 47 |
| Gradient boosting | 5.1 % | 0.45 | -28.3 % | -9.8 % | -10.8 % | 49 |
| Momentum rule | 7.6 % | **0.68** | -19.4 % | -4.2 % | -11.0 % | 39 |
| Equal weight | 4.9 % | 0.58 | -19.9 % | -5.5 % | -8.6 % | 85 |

## Lessons

Neither model could be told apart from chance, and both did worse than doing nothing clever. With
ten assets and a few noisy inputs there is very little for a model to learn. A simple baseline and
a random control are what make that visible.

## Limits

A small universe and five price-based inputs. This says nothing about machine learning with more
names or other information. Three rankings were compared, so the 0.04 is weak evidence too.
