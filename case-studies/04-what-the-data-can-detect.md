# How small an effect can the data detect?

**Short answer:** with 30 stocks and 8 years, nothing below about 2.5 percentage points a year.

![Minimum detectable effect](../figures/power.png)

## The question

Many experiments ended in "not significant". That can mean that the idea is wrong, or that the data
could never have shown it. To tell the two apart, the smallest detectable effect is needed: the
annual advantage over the index that would stand out from luck.

## Method

Portfolios are drawn at random from the S&P 500 stocks of each date (about 450 liquid names a day),
2012-2019, 200 times for each size. No signal is involved, so all the differences with the index are
luck, and their spread shows how large an advantage must be to rise above it (a t statistic of
about 2).

The portfolios and prices come from the private project.

## Results

The spread depends mainly on one number: how much an average stock moves on its own, apart from the
market. It is about **22 % a year**. With it, the smallest detectable effect follows from a formula
([`power.py`](../src/quant_lab/power.py)):

    minimum effect ≈ 2 * sigma * sqrt((1 - n/N) / n) / sqrt(years)

where `sigma` is that 22 %, `n` the stocks held and `N` the stocks to choose from.

With 30 stocks and 8 years it is between 2.5 and 2.7 percentage points a year. Real portfolios
needed an effect 1.3 to 2.8 times larger than random ones, so this is the best case.

## Interpretation

- **The number of stocks is what matters.** More names shrink the noise; the holding period hardly
  changes it.
- An idea that promises 1 or 2 points a year cannot be tested with 30 stocks. Such ideas are no
  longer tested that way.

## Limits

The data is missing some companies that stopped trading before 2016, which probably makes the 22 %,
and so the detectable effect, smaller than it really is.
