"""Does a portfolio of weak signals do better than each one on its own?

    python run_portfolio.py
"""

from __future__ import annotations

import numpy as np
import pandas as pd
from run_example import load, table

from quant_lab import portfolio, strategy
from quant_lab.engine import run_backtest

TOP = 3


def main() -> None:
    config, close, open_, dollar_volume, universe, costs = load()
    ready = universe.all(axis=1)
    month_ends = strategy.month_ends(close.index)
    momentum = close.shift(21) / close.shift(252) - 1
    reversal = -(close / close.shift(5) - 1)

    def top_weights(score, dates):
        ranks = score.loc[dates].rank(axis=1, ascending=False, method="first")
        return (ranks <= TOP).astype(float) / TOP

    first = next(d for d in month_ends if ready.loc[d] and momentum.loc[d].notna().all())
    monthly = month_ends[month_ends >= first]
    weekly = close.loc[first:].index[::5]
    # The three signals of the earlier cases, unchanged, each at its natural pace.
    sleeves = {
        "Trend": strategy.trend_weights(close, universe, config["lookback_days"]).loc[monthly],
        "Momentum": top_weights(momentum, monthly),
        "Reversal": top_weights(reversal, weekly),
    }

    def backtest(weights):
        return run_backtest(
            open_.loc[first:],
            close.loc[first:],
            weights,
            costs,
            dollar_volume=dollar_volume.loc[first:],
            membership=universe.loc[first:],
        )

    results = {name: backtest(w) for name, w in sleeves.items()}
    returns = pd.DataFrame({n: r.equity.pct_change() for n, r in results.items()}).dropna()
    shares = portfolio.inverse_volatility(returns).reindex(monthly, method="ffill").fillna(1 / 3)
    results["Combined, equal capital"] = backtest(portfolio.combine(sleeves))
    results["Combined, equal risk"] = backtest(portfolio.combine(sleeves, shares))
    passive = backtest(strategy.equal_weights(close, universe).loc[monthly])
    results["Hold all ten (no rule)"] = passive

    print(f"\nPortfolios after costs, {first:%Y-%m-%d} to {close.index[-1]:%Y-%m-%d}")
    print(table(results).to_string())

    # What the combination formula predicts from the three strategies on their own.
    w = np.full(len(sleeves), 1 / len(sleeves))
    mean = w @ returns.mean().to_numpy() * 252
    vol = np.sqrt(w @ returns.cov().to_numpy() @ w * 252)
    print(f"\nAverage volatility of the three      {returns.std().mean() * np.sqrt(252):.1%}")
    print(f"Volatility predicted for the mix     {vol:.1%}")
    print(f"Sharpe ratio predicted for the mix   {mean / vol:.2f}")

    market = passive.equity.pct_change().loc[returns.index]
    by_month = passive.equity.resample("ME").last().pct_change().dropna()
    bad_months = by_month.nsmallest(len(by_month) // 10).index.to_period("M")
    bad = returns.index.to_period("M").isin(bad_months)
    excess = returns.sub(market, axis=0)
    for title, frame in [
        ("all days", returns),
        ("worst 10 % of months", returns[bad]),
        ("all days, in excess of equal weight", excess),
    ]:
        print(f"\nCorrelation of daily returns, {title}\n{frame.corr().round(2).to_string()}")


if __name__ == "__main__":
    main()
