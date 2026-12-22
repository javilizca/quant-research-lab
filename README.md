# quant-research-lab

**Systematic strategy research: how signals are found, tested and discarded.**

This is a condensed, self-contained slice of a larger private project.

## A systematic approach to investing

### Ideas

Price and volume, fundamentals, events, flows, macro and news. Ideas come from published research,
from how each market works and from looking at the data. None is accepted without testing,
published ones included.

### Signals

Each idea is turned into something measurable, with its universe and horizon. The first check,
without stops or targets, is whether the signal carries information against a control (with its
t statistic) and whether that exceeds its cost. Only then is the strategy designed: the parameters specific to the signal (windows,
thresholds, filters, number of positions) and the exits (stop loss, take profit, holding period).
The fewer the better. With stops, each trade is also measured in R, the multiple of the amount
risked. The result should not depend on an exact value, and the number of
combinations tried is reported.

### Models
Machine learning is used to rank assets, to filter the trades proposed by a simple rule and to
identify market regimes, and also for return and volatility regression, principal component
analysis and clustering. Reinforcement learning is used to learn when to enter and exit, and
language models to turn news into signals. Every model is compared with a simple rule on unseen
data and is only kept if it does better.

### Validation

No information from the future, realistic costs, a random control and a reserved period. Each
strategy is presented with annual return, Sharpe ratio, maximum drawdown, trades per year and
worst day and month. The more is tried, the easier it is to succeed by chance: the Sharpe ratio is
corrected for the number of attempts (deflated Sharpe) and measured against the passive
alternative, not only against zero. "This data cannot tell" is a better answer than wrongly
accepting or killing an idea.

### Portfolio and risk

Several small, weakly correlated edges are preferable to one large, fragile one, provided each
holds up on its own. Equal weight is the
reference, and results are always compared with simply buying the market. Positions are scaled by
volatility, with a target for the whole portfolio and limits per asset, sector, liquidity and total
exposure. Correlation is also measured in the worst months, when it tends to rise, and sizing
allows for losses worse than those observed.

### Execution and monitoring

The live strategy is checked against the simulation and monitored from then on. Risk controls and
stop conditions are written down before starting.

## What is inside

| Stage | Question | Finding | Runs here |
|---|---|---|---|
| Signals | [1. Does a signal carry information, and pay?](case-studies/01-does-a-signal-carry-information.md) | Short-term reversal is there and does not pay | Yes |
| Models | [2. When does machine learning help?](case-studies/02-machine-learning-vs-a-simple-rule.md) | On 500 stocks it did, on ten ETFs it did not | Partly |
| Validation | [3. How much of a published result was real?](case-studies/03-from-a-paper-to-an-honest-number.md) | Replicating a paper: Sharpe 0.5 to 0.7 against the 4.58 reported | No |
| Validation | [4. How small an effect can be detected?](case-studies/04-what-the-data-can-detect.md) | Nothing below about 2.5 points a year | No |
| Validation | [5. Is the best of ten versions really good?](case-studies/05-picking-the-best-of-ten.md) | It looks better than it is | Yes |
| Strategies | [6. Do technical rules pay in FX?](case-studies/06-technical-rules-in-fx.md) | None of four passed | No |
| Risk | [7. Does a better volatility forecast help to size positions?](case-studies/07-forecasting-volatility.md) | Better forecast, no better portfolio | Yes |
| Portfolio | [8. Do weak signals add up?](case-studies/08-combining-weak-signals.md) | Not beyond the best one alone | Yes |

Cases that do not run here rest on data and code that stay in the private project.

## What has not been proven, and why

No strategy here has a demonstrated edge yet, although a few candidates are worth testing with
paper trading. Part of the reason lies in the data:

- **Power.** With 30 stocks and 8 years, nothing below about 2.5 percentage points a year can be
  seen ([case 4](case-studies/04-what-the-data-can-detect.md)). Many published edges are smaller.
- **Survivorship.** The equity panel lacks companies delisted before 2016: about 7 % of the 2012
  index members are missing, which flatters any long-only result from those years.
- **Universe.** There was no reliable point-in-time membership for smaller-company indices, where
  inefficiencies may be larger. That is a hypothesis, not something shown here.

The rest has to do with trading costs and heavy competition for the same ideas. Better data would
not guarantee an edge.

Next steps: data that includes delisted companies, larger universes and paper trading the
candidates, since only new data can confirm them.

## Run the code

```bash
pip install -r requirements.txt
python run_signals.py       # case 1
python run_ml.py            # case 2
python run_multiplicity.py  # case 5
python run_volatility.py    # case 7
python run_portfolio.py     # case 8
python run_example.py       # the whole chain on a simple trend filter
pytest
```

The runnable cases use ten ETFs ([`config/example.yaml`](config/example.yaml)). Data is downloaded
from Yahoo Finance, which can revise it, so figures may differ slightly.

## About this repository

This is a demonstration: a small, self-contained part of a larger private research project. That
project works across several markets, including S&P 500 stocks, ETFs, foreign exchange and crypto,
and has tested a wide range of strategies on them.

It also includes point-in-time index membership, price and fundamental data, and an automated
daily pipeline on Google Cloud. Its code, data and the strategies still under evaluation remain
private.

The examples here are deliberately simple: long only and on daily data, with trading costs
included. Written with the help of AI assistants.
