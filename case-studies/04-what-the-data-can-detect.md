# What can this data detect at all?

**Short answer:** with 30 stocks and 8 years, nothing below about 2.5 percentage points a year.

![Minimum detectable effect](../figures/power.png)

## The question

Many experiments ended in "not significant". That can mean the idea is wrong, or that the data
could never have shown it. This measures which.

## Method

Random portfolios drawn from a point-in-time S&P 500 universe (about 450 liquid names a day),
2012-2019, 200 draws per configuration. No signal involved: this measures the instrument.

The portfolios and prices come from the private project; [`power.py`](../src/quant_lab/power.py)
holds the formula.

## Result

The whole grid collapses into one empirical constant, the stock-specific volatility of an average
name: about **22 % a year**. Everything else is arithmetic
([`power.py`](../src/quant_lab/power.py)):

    minimum effect ≈ 2 * sigma * sqrt((1 - n/N) / n) / sqrt(years)

With 30 stocks and 8 years, nothing below about 2.5 to 2.7 percentage points a year is visible. Real
portfolios needed an effect 1.3 to 2.8 times larger than random ones, so this is a floor.

## Consequences

- The number of names is the lever. Holding period hardly matters.
- An idea that promises 1-2 pp a year is not testable here with 30 stocks, so such ideas are no
  longer tested that way.

## Limits

The panel is missing some companies that were delisted before 2016, which probably makes the
volatility figure, and so the detectable effect, a lower bound.
