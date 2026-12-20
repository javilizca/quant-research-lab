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

t = 2 is the usual threshold: luck alone goes that far about 5 % of the time. It is a lenient one,
since a real advantage of exactly that size would clear it only half of the time.

Thirty is the size of the portfolios tested in the project.

The portfolios and prices come from the private project.

### Why only 2012-2019

It is the period the project uses to choose between strategies, so it is the one where the question
matters.

- **Before 2012:** those years are needed to train the models. Prices start in 2004, and before
  2016 some companies that stopped trading are missing, so going further back adds biased years.
  2012-2015 has this problem too.
- **2020-2024:** reserved to check a strategy once it has been chosen. Using them to choose as well
  would leave nothing to check it with. This rule came late: earlier decisions had already looked
  at those years.
- **2025 onwards:** not to be touched until the end.

## Results

The spread depends mainly on one number: how much an average stock moves on its own, apart from the
market. It is about **22 % a year**. With it, the smallest detectable effect follows from a formula
([`power.py`](../src/quant_lab/power.py)):

    minimum effect ≈ 2 * sigma * sqrt((1 - n/N) / n) / sqrt(years)

where `sigma` is that 22 %, `n` the stocks held and `N` the stocks to choose from.

With 30 stocks and 8 years it is between 2.5 and 2.7 percentage points a year. Real portfolios
needed an effect 1.3 to 2.8 times larger than random ones, so this is the best case.

The formula agrees with the simulation: with 8 years and 10 to 200 stocks they differ by less than
0.1 points.

With more stocks or more years, the same formula (sigma 22 %, 450 stocks to choose from) gives the
minimum effect in percentage points a year:

| Stocks held | 8 years | 13 years | 20 years | 30 years |
|---|---|---|---|---|
| 30 | 2.7 | 2.2 | 1.7 | 1.4 |
| 100 | 1.4 | 1.1 | 0.9 | 0.7 |
| 200 | 0.8 | 0.6 | 0.5 | 0.4 |

Reading across adds years and reading down adds stocks:

- **Both work in a similar way.** Going from 30 to 60 stocks, or from 8 to 16 years, takes the 2.7
  down to about 1.9. Four times as much of either roughly halves it.
- **Stocks do a little more,** because there are only 450 to choose from: holding all of them is
  the index, with no difference left. With 100 stocks and 8 years the minimum is 1.4, the same
  that 30 stocks need 30 years to reach.
- **Together they add up.** 100 stocks over 20 years would see 0.9.

To see 1 point a year with 30 stocks, about 60 years would be needed.

## Interpretation

- **Stocks are the easier thing to add.** More names need no extra history. The holding period
  (how long each stock is kept) hardly changes the result.
- **This is for random picks.** A real signal also works better in some years than in others, and
  more stocks do not average that out. In the project's ranking model, ten times more stocks would
  have raised the t statistic only from 0.98 to 1.05 (an estimate, not a run).
- An idea that promises 1 or 2 points a year cannot be tested with 30 stocks. Such ideas are no
  longer tested that way.

## Limits

The data is missing some companies that stopped trading before 2016, which probably makes the 22 %,
and so the detectable effect, smaller than it really is.
