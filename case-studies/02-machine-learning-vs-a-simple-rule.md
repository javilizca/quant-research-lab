# When does machine learning help?

**Short answer:** it helped to choose among 500 stocks and did not help to rank ten ETFs.

## The question

A model can make money without adding anything. To know what it adds, it has to be compared with
what would be obtained without it: picks at random and a simple rule. This is done in two
examples.

## Example 1: choosing among 500 stocks

### Method

The strategy of [case 3](03-from-a-paper-to-an-honest-number.md): a technical rule proposes S&P 500
stocks that are above their 200-day average and above their price a year ago. At most 10 are held,
each for up to 5 days. The rule proposes many more than 10, so something has to choose. Three ways of choosing are compared, with everything else equal:

- **At random**, repeated 30 times.
- **The most volatile** of the proposals, to check that a model is not just buying what moves most.
- **The model:** gradient boosting (many small decision trees) with 90 variables, trained on data
  before the test period. About half of them measure how the stock's volatility has changed
  compared with the market. The rest are price against its averages and ranges, technical
  indicators, past returns, volume and market breadth.

Test period 2018-10 to 2024-12, with the index members of each date and trading costs.

### Results

| How stocks are chosen | Sharpe | CAGR | Max drawdown |
|---|---|---|---|
| At random (median of 30) | 0.35 | 4.8 % | -30.5 % |
| Most volatile | 0.46 | 9.1 % | -42.5 % |
| **Model** | **0.54** | **12.2 %** | **-38.1 %** |
| S&P 500 buy and hold | 0.71 | 13.0 % | -33.9 % |

Only 1 of the 30 random attempts reached the Sharpe of the model.

### Interpretation

The model adds something: it beats chance and it beats buying the most volatile stocks. It does not
add enough to beat the index, and it falls further than random picks do. The evidence is modest:
one model, on a period that had already been studied.

## Example 2: ranking ten ETFs

### Method

Ten ETFs are ranked in three ways, and the top three are bought:

- **Momentum rule:** by the return over the past year, leaving out the last month. Nothing is
  trained.
- **Logistic regression:** the simplest model, which gives a weight to each input and adds them up.
- **Gradient boosting**, as above, with shallow trees.

Both models receive the return over the past 5, 21, 63 and 252 days and the recent volatility, each
expressed as a position among the ten assets. They predict which assets will do better than the
middle one over the next 21 days. They are retrained every year using only past data, removing
examples whose outcome overlaps the period to be predicted. Settings were fixed before running.

Run it: [`run_ml.py`](../run_ml.py). Yahoo revises prices, so portfolio figures can move by a few
tenths between downloads.

### Results

Each ranking is compared with 2,000 picks of three assets at random. The last column of the first
table is the share of those picks that did as well or better: the lower, the less likely it is luck.

Excess of the top three over the average of the ten, 2011-2024, in basis points (100 bps = 1 %):

| Ranking | Excess per 21 days (bps) | Share of random picks as good or better |
|---|---|---|
| Logistic regression | 11.4 | 0.18 |
| Gradient boosting | 8.0 | 0.26 |
| Momentum rule | **23.8** | **0.04** |

As monthly portfolios, after costs:

| Portfolio | CAGR | Sharpe | Max drawdown | Worst day | Worst month | Orders/year | Random portfolios as good or better |
|---|---|---|---|---|---|---|---|
| Logistic regression | 4.9 % | 0.42 | -29.5 % | -9.8 % | -11.1 % | 47 | 0.58 |
| Gradient boosting | 5.1 % | 0.45 | -28.3 % | -9.8 % | -10.8 % | 49 | 0.51 |
| Momentum rule | 7.6 % | **0.68** | -19.4 % | -4.2 % | -11.0 % | 39 | 0.07 |
| Equal weight | 4.9 % | 0.58 | -19.9 % | -5.5 % | -8.6 % | 85 | 0.19 |
| At random (median of 200) | 4.4 % | 0.45 | -25.2 % | -6.6 % | -10.2 % | 60 |  |

The last column is the share of random portfolios with a Sharpe as high or higher.

### Interpretation

Neither model can be told apart from random picks, and both do worse than holding all ten in equal
parts.

## What the two examples say

With many stocks and many variables the model had something to learn; with ten assets and five
variables it did not. This is a likely explanation, not a proven one: more than the size changes
between the two examples. In both, the random picks are what show whether the model adds anything.

## Limits

- Example 1 uses paid data and cannot be run from this repository.
- In example 1 the model was trained on the companies in the index at the time of the study, even
  though it is tested with the members of each date.
- Comparing several rankings makes a single good result weaker evidence.
