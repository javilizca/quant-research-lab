"""Can volatility be forecast, and does a better forecast make a better portfolio?

    python run_volatility.py
"""

from __future__ import annotations

from run_example import load, table

from quant_lab import strategy, volatility
from quant_lab.engine import run_backtest

HORIZON = 21
TARGET = 0.10  # annual volatility each slot aims for


def main() -> None:
    config, close, open_, dollar_volume, universe, costs = load()
    dates = strategy.month_ends(close.index)
    forecasts = {
        "Last month's volatility": volatility.realized(close, HORIZON),
        "HAR": volatility.har_forecast(close, HORIZON),
    }
    # Same dates for both: from the first one where HAR covers every asset.
    first = next(d for d in dates if forecasts["HAR"].loc[d].notna().all())
    evaluated = dates[dates >= first]
    actual = volatility.forward(close, HORIZON).loc[evaluated]

    print(f"Forecast accuracy, month ends from {first:%Y-%m-%d} (lower QLIKE is better)")
    for name, forecast in forecasts.items():
        loss = volatility.qlike(actual, forecast.loc[evaluated])
        pairs = [actual.stack(), forecast.loc[evaluated].stack()]
        rank = pairs[0].rank().corr(pairs[1].rank())  # Spearman without scipy
        print(f"  {name:24s} mean {loss.mean():.3f}  median {loss.median():.3f}  rank corr {rank:.2f}")

    slots = universe.loc[evaluated].sum(axis=1)
    sized = {
        name: (TARGET / forecast.loc[evaluated]).clip(upper=1.0).div(slots, axis=0)
        for name, forecast in forecasts.items()
    }
    # Reference without any forecast: every asset always gets its full share.
    sized["Equal weight"] = strategy.equal_weights(close, universe).loc[evaluated]

    results = {}
    for name, weights in sized.items():
        results[name] = run_backtest(
            open_.loc[first:],
            close.loc[first:],
            weights.fillna(0.0),
            costs,
            dollar_volume=dollar_volume.loc[first:],
            membership=universe.loc[first:],
        )
    print(f"\nPortfolio sized with each forecast, and equal weight, {first:%Y-%m-%d} to {close.index[-1]:%Y-%m-%d}")
    print(table(results).to_string())


if __name__ == "__main__":
    main()
