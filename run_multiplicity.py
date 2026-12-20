"""What happens if you pick the best of several lookbacks?

    python run_multiplicity.py
"""

from __future__ import annotations

import numpy as np
from run_example import load, table

from quant_lab import data, significance, strategy
from quant_lab.engine import run_backtest

LOOKBACKS = [21, 42, 63, 84, 105, 126, 189, 252, 315, 378]  # every one is reported


def main() -> None:
    config, close, open_, dollar_volume, _, costs = load()
    universe = data.membership(close, max(LOOKBACKS) + 1)  # same universe for all
    month_ends = strategy.month_ends(close.index)
    first = month_ends[universe.loc[month_ends].all(axis=1)][0]

    def backtest(weights):
        return run_backtest(
            open_.loc[first:],
            close.loc[first:],
            weights.loc[first:],
            costs,
            dollar_volume=dollar_volume.loc[first:],
            membership=universe.loc[first:],
        )

    def returns_of(result):
        return result.equity.pct_change().dropna()

    results = {n: backtest(strategy.trend_weights(close, universe, n)) for n in LOOKBACKS}
    runs = {n: returns_of(r) for n, r in results.items()}
    sharpes = {n: significance.sharpe(r.to_numpy()) for n, r in runs.items()}
    for n, value in sharpes.items():
        print(f"  lookback {n:3d} days: Sharpe {value:.2f}")

    fixed = config["lookback_days"]
    best = max(sharpes, key=sharpes.get)
    dispersion = float(np.std(list(sharpes.values()), ddof=1))
    equal = backtest(strategy.equal_weights(close, universe))
    passive = returns_of(equal)
    print(f"\nBest of {len(LOOKBACKS)}: {best} days, Sharpe {sharpes[best]:.2f}")
    print(f"  probabilistic Sharpe (vs 0)      {significance.probabilistic_sharpe(runs[best]):.2f}")
    print(
        "  deflated Sharpe (vs best of luck) "
        f"{significance.deflated_sharpe(runs[best], len(LOOKBACKS), dispersion):.2f}"
    )
    print(
        "  probability of a higher Sharpe than equal weight "
        f"{significance.probability_of_higher_sharpe(runs[best], passive):.2f}"
    )
    luck = significance.expected_best_sharpe(len(LOOKBACKS), dispersion)
    print(f"  Sharpe above equal weight        {sharpes[best] - significance.sharpe(passive):.2f}")
    print(f"  expected from luck alone         {luck:.2f}")
    print(f"\nPortfolio metrics after costs, {first:%Y-%m-%d} to {close.index[-1]:%Y-%m-%d}")
    portfolios = {
        f"Fixed ({fixed} days)": results[fixed],
        f"Best ({best} days)": results[best],
        "Equal weight": equal,
    }
    print(table(portfolios).to_string())


if __name__ == "__main__":
    main()
