# quant-research-lab

**Systematic strategy research, from idea to portfolio: how I find signals, test them and decide
what to discard.**

This is a condensed, self-contained slice of a larger private project.

## What is inside

| Stage | Question | What I found | Runs here |
|---|---|---|---|
| Signals | [1. Does a signal carry information, and pay?](case-studies/01-does-a-signal-carry-information.md) | Short-term reversal is there and does not pay | Yes |
| Models | [2. Does machine learning help?](case-studies/02-machine-learning-vs-a-simple-rule.md) | A simple rule wins | Yes |
| Validation | [3. How much was bias?](case-studies/03-from-a-paper-to-an-honest-number.md) | A published method: Sharpe 1.28 became 0.54 | No |
| Validation | [4. What can the data detect?](case-studies/04-what-the-data-can-detect.md) | Nothing below about 2.5 points a year | No |
| Validation | [5. What if I pick the best?](case-studies/05-picking-the-best-of-ten.md) | A deflated Sharpe against zero misleads | Yes |
| Strategies | [6. Do technical rules work in FX?](case-studies/06-technical-rules-in-fx.md) | None of five passed | No |
| Risk | [7. Does a better volatility forecast help?](case-studies/07-forecasting-volatility.md) | Not in this portfolio | Yes |

Cases that do not run here rest on data and code that stay in the private project.

## How I look for ideas

Each idea goes through a funnel, and most should stop early.

1. **Write it down before touching data.** Who is on the other side and why would they keep paying?
   What does it cost to trade? How much data would be needed to see it?
2. **Look for information before building a strategy.** Compare what follows the signal with a
   matched control, across several horizons, with the cost drawn on top. No stops or targets yet
   ([example](case-studies/01-does-a-signal-carry-information.md)).
3. **Log every result, including the failures**, so that multiple testing is counted across a
   whole family of ideas rather than one experiment at a time.
4. **Build only what survives**: execution, selectivity and combining signals come next.
5. **Confirm on data not seen** (other assets, other venues) or forward, with paper trading.

The verdicts are "candidate for paper trading", "parked" or "discarded". Never "proven": history
alone rarely proves an edge.

I also tested the process itself. Injecting synthetic edges of known size showed that my earlier
acceptance rules would pass a strategy with a true Sharpe of 0.5 only 31 % of the time in FX and
18 % in crypto. I changed the rules.

## What I have not proven, and why

I do not have a strategy with a demonstrated edge. A few candidates are worth testing with paper
trading. Some of the reasons are about data:

- **Power.** With 30 stocks and 8 years, nothing below about 2.5 percentage points a year can be
  seen ([case 4](case-studies/04-what-the-data-can-detect.md)). Many published edges are smaller.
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
