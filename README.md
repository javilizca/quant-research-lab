# quant-research-lab

**The number a backtest prints should be the one you can expect to live with.**

Research on systematic strategies, from the idea to the portfolio. This is a condensed,
self-contained slice of a larger private project: how ideas are chosen and tested, the engine and
its safeguards, and what I learned.

![Sharpe ratio step by step](figures/sharpe.png)

## How I look for ideas

Each idea goes through a funnel, and most should stop early.

1. **Write it down before touching data.** Who is on the other side and why would they keep paying?
   What does it cost to trade? How much data would be needed to see it?
2. **Look for information before building a strategy.** Compare what follows the signal with a
   matched control, across several horizons, with the cost drawn on top. No stops or targets yet
   ([example](case-studies/06-does-a-signal-carry-information.md)).
3. **Log every result, including the failures**, so that multiple testing is counted across a
   whole family of ideas rather than one experiment at a time.
4. **Build only what survives**: execution, selectivity and combining signals come next.
5. **Confirm on data not seen** (other assets, other venues) or forward, with paper trading.

The verdicts are "candidate for paper trading", "parked" or "discarded". Never "proven": history
alone rarely proves an edge.

I also tested the process itself. Injecting synthetic edges of known size showed that my earlier
acceptance rules would pass a strategy with a true Sharpe of 0.5 only 31 % of the time in FX and
18 % in crypto. I changed the rules.

## Case studies

1. [From a published method to an honest number](case-studies/01-from-a-paper-to-an-honest-number.md):
   Sharpe 1.33 became 0.54 once survivorship bias and costs were fixed.
2. [What can this data detect at all?](case-studies/02-what-the-data-can-detect.md): power
   analysis before testing ideas.
3. [Five technical strategies in FX, all rejected](case-studies/03-technical-rules-in-fx.md):
   pre-registration in practice.
4. [Forecasting volatility](case-studies/04-forecasting-volatility.md): a better forecast, not a
   better portfolio.
5. [Picking the best of ten](case-studies/05-picking-the-best-of-ten.md): why a deflated Sharpe
   of 1.00 can mean nothing.
6. [Does a signal carry information?](case-studies/06-does-a-signal-carry-information.md): one that
   is real but does not pay, and one that might pay but is uncertain.
7. [Machine learning against a simple rule](case-studies/07-machine-learning-vs-a-simple-rule.md):
   the simple rule wins.

## What I have not proven, and why

I do not have a strategy with a demonstrated edge. A few candidates are worth testing with paper
trading. Some of the reasons are about data:

- **Power.** With 30 stocks and 8 years, nothing below about 2.5 percentage points a year can be
  seen ([case 2](case-studies/02-what-the-data-can-detect.md)). Many published edges are smaller.
- **Survivorship.** My equity panel lacks companies delisted before 2016: about 7 % of the 2012
  index members are missing, which flatters any long-only result from those years.
- **Universe.** I had no reliable point-in-time membership for smaller-company indices, where
  inefficiencies may be larger. That is a hypothesis, not something I have shown.

Others are not: trading costs, a lot of competition for the same ideas, and acceptance rules that
were too strict in my first months. Better data would not guarantee an edge.

What I would do next: delisting-free data, broader universes, and forward testing of the
candidates, which is the only confirmation that history cannot give.

## Run the example

```bash
pip install -r requirements.txt
python run_example.py       # the example below
python run_signals.py       # case study 6
python run_volatility.py    # case study 4
python run_ml.py            # case study 7
python run_multiplicity.py  # case study 5
pytest
```

It downloads ten ETFs, checks the data, builds a point-in-time universe, runs a textbook trend
filter and compares it with two simple alternatives. Parameters are in
[`config/example.yaml`](config/example.yaml) and were not tuned on the results.

2008-04 to 2024-12, after costs, cash earning nothing, Sharpe with a zero risk-free rate:

| | CAGR | Sharpe | Max drawdown | Worst month | Orders/year |
|---|---|---|---|---|---|
| Trend filter | 3.2 % | 0.53 | -15.2 % | -6.2 % | 63 |
| Equal weight | 4.8 % | 0.48 | -34.5 % | -15.2 % | 88 |
| 60/40 (SPY/IEF) | 8.1 % | 0.75 | -31.8 % | -10.3 % | 23 |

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
| Building on noise | Signal compared with random picks and with its cost | [`signals.py`](src/quant_lab/signals.py) |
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
