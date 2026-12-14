# Machine learning against a simple rule

**Short answer:** not here. A simple momentum rule did better than both models.

## The models

The question is whether a trained model ranks assets better than a rule that can be written in one
line, or than chance. Three ways of ranking ten ETFs are compared:

- **Momentum rule:** order the assets by their return over the past year, leaving out the last
  month. Nothing is trained.
- **Logistic regression:** the simplest model, which gives a weight to each input and adds them up.
- **Gradient boosting:** many small decision trees, which can also pick up combinations of inputs.

## Method

Both models receive the same inputs: the return over the past 5, 21, 63 and 252 days and the recent
volatility, each expressed as a position among the ten assets. They predict which assets will do
better than the middle one over the next 21 days.

The models are retrained every year using only past data. Examples whose outcome overlaps the
period to be predicted are removed, so that no future information slips in. Their settings were
fixed before running and not tuned.

Each ranking buys its top three. It is judged by the **excess** over the average of the ten, in
basis points (100 bps = 1 %), against three assets picked at random, and then as a monthly
portfolio with costs.

Run it: [`run_ml.py`](../run_ml.py). Yahoo revises prices, so portfolio figures can move by a few
tenths between downloads.

## Results

Top three against all assets, 2011-2024:

| Ranking | Excess per 21 days (bps) | Share of random picks as good |
|---|---|---|
| Logistic regression | 11.4 | 0.18 |
| Gradient boosting | 8.0 | 0.26 |
| Momentum rule | **23.8** | **0.04** |

As monthly portfolios, after costs:

| Portfolio | CAGR | Sharpe | Max drawdown | Worst day | Worst month | Orders/year |
|---|---|---|---|---|---|---|
| Logistic regression | 4.9 % | 0.42 | -29.5 % | -9.8 % | -11.1 % | 47 |
| Gradient boosting | 5.1 % | 0.45 | -28.3 % | -9.8 % | -10.8 % | 49 |
| Momentum rule | 7.6 % | **0.68** | -19.4 % | -4.2 % | -11.0 % | 39 |
| Equal weight | 4.9 % | 0.58 | -19.9 % | -5.5 % | -8.6 % | 85 |

## Interpretation

Neither model can be told apart from random picks, and both do worse than holding all ten in equal
parts. With ten assets and a few noisy inputs there is very little to learn. The simple rule and
the random picks are what make that visible: without them, a model with a positive return could
pass as useful.

## Limits

- A small universe and five price-based inputs. This says nothing about machine learning with more
  assets or other information.
- Three rankings were compared, so the 0.04 of the momentum rule is weak evidence too.
