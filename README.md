# quant-research-lab

**Systematic strategy research: how signals are found, tested and discarded.**

This is a condensed, self-contained slice of a larger private project.

## Systematic investing: from idea to live trading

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

### Validation

No information from the future, realistic costs, a random control and a reserved period. Each
strategy is presented with annual return, Sharpe ratio, maximum drawdown, trades per year and
worst day and month. The more is tried, the easier it is to succeed by chance: the Sharpe ratio is
corrected for the number of attempts (deflated Sharpe) and measured against the passive
alternative, not only against zero. "This data cannot tell" is a better answer than wrongly
accepting or killing an idea.

### Portfolio and risk

Several small, weakly correlated edges are better than one large, fragile one. Equal weight is the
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
| Models | [2. Does machine learning help?](case-studies/02-machine-learning-vs-a-simple-rule.md) | A simple rule wins | Yes |
| Validation | [3. How much was bias?](case-studies/03-from-a-paper-to-an-honest-number.md) | A published method: Sharpe 1.28 became 0.54 | No |
| Validation | [4. What can the data detect?](case-studies/04-what-the-data-can-detect.md) | Nothing below about 2.5 points a year | No |
| Validation | [5. What if only the best is shown?](case-studies/05-picking-the-best-of-ten.md) | A deflated Sharpe against zero misleads | Yes |
| Strategies | [6. Do technical rules work in FX?](case-studies/06-technical-rules-in-fx.md) | None of five passed | No |
| Risk | [7. Does a better volatility forecast help?](case-studies/07-forecasting-volatility.md) | Not in this portfolio | Yes |

Cases that do not run here rest on data and code that stay in the private project.

## What has not been proven, and why

No strategy here has a demonstrated edge. A few candidates are worth testing with paper trading. Some of the reasons are about data:

- **Power.** With 30 stocks and 8 years, nothing below about 2.5 percentage points a year can be
  seen ([case 4](case-studies/04-what-the-data-can-detect.md)). Many published edges are smaller.
- **Survivorship.** The equity panel lacks companies delisted before 2016: about 7 % of the 2012
  index members are missing, which flatters any long-only result from those years.
- **Universe.** There was no reliable point-in-time membership for smaller-company indices, where
  inefficiencies may be larger. That is a hypothesis, not something shown here.

Others are not: trading costs, a lot of competition for the same ideas, and acceptance rules that
were too strict in the early months. Better data would not guarantee an edge.

Next steps: delisting-free data, broader universes, and forward testing of the
candidates, which is the only confirmation that history cannot give.

## Run the example

```bash
pip install -r requirements.txt
python run_example.py       # the example below
python run_signals.py       # case study 1
python run_ml.py            # case study 2
python run_multiplicity.py  # case study 5
python run_volatility.py    # case study 7
pytest
```

It downloads ten ETFs, checks the data, builds a point-in-time universe, runs a textbook trend
filter and compares it with two simple alternatives. Parameters are in
[`config/example.yaml`](config/example.yaml) and were not tuned on the results.

2008-04 to 2024-12, after costs, cash earning nothing, Sharpe with a zero risk-free rate:

| | CAGR | Sharpe | Max drawdown | Worst day | Worst month | Orders/year |
|---|---|---|---|---|---|---|
| Trend filter | 3.2 % | 0.53 | -15.2 % | -4.1 % | -6.2 % | 63 |
| Equal weight | 4.8 % | 0.48 | -34.5 % | -5.5 % | -15.2 % | 88 |
| 60/40 (SPY/IEF) | 8.1 % | 0.75 | -31.8 % | -5.5 % | -10.3 % | 23 |

![Equity and drawdown of the example](figures/example.png)

**Reading it:** the trend filter roughly halves the drawdown and gives up return. It does not beat
60/40 on Sharpe. The example is here to show the process, not to sell an edge. Yahoo Finance data
can be revised, so your figures may differ slightly.

## The safeguards

| Risk | What the code does | Where |
|---|---|---|
| Look-ahead | Decide at the close, execute at the next open; a test alters the future and checks past decisions | [`engine.py`](src/quant_lab/engine.py), [`test_no_lookahead.py`](tests/test_no_lookahead.py) |
| Free trading | Commission, volume-dependent spread and market impact | [`costs.py`](src/quant_lab/costs.py) |
| Survivorship | An asset can be bought only while it belongs to the universe | [`data.py`](src/quant_lab/data.py) |
| Overlapping labels | Walk-forward splits with purge and embargo | [`validation.py`](src/quant_lab/validation.py) |
| Building on noise | Signal compared with random picks and with its cost | [`signals.py`](src/quant_lab/signals.py), [`trades.py`](src/quant_lab/trades.py) |
| Luck and multiple testing | Probabilistic and deflated Sharpe, block bootstrap | [`significance.py`](src/quant_lab/significance.py) |
| Testing what cannot be seen | Minimum detectable effect | [`power.py`](src/quant_lab/power.py) |

## Checked against the private engine

The engine here is a rewrite. Given the same trades on the ten ETFs (holding periods of 5, 21 and
63 days), it matches the private engine to machine precision without costs. With costs the final
value differs by less than 0.02 %, because the two charge the entry cost in slightly different ways.

## The private project

The full project adds S&P 500 point-in-time membership, fundamental and price data from paid
providers, ranking models, and a deployment on Google Cloud that ran with a paper account. Code, data and the
strategies still under evaluation stay private.

## Limits

- Long only, daily bars, no taxes, no borrowing costs.
- The example universe is ten ETFs chosen today, which is itself a mild form of hindsight.
- Written with the help of AI assistants.
