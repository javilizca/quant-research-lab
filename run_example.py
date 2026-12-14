"""Run the whole chain: data -> checks -> universe -> strategy -> backtest -> report.

    python run_example.py
"""

from __future__ import annotations

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import yaml

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT / "src"))

from quant_lab import data, strategy  # noqa: E402
from quant_lab.costs import FRICTIONLESS, CostModel  # noqa: E402
from quant_lab.engine import run_backtest  # noqa: E402
from quant_lab.metrics import drawdown, summary  # noqa: E402


def load():
    """Configuration, prices and everything derived from them."""
    config = yaml.safe_load((ROOT / "config" / "example.yaml").read_text())
    prices = data.download(
        config["tickers"], config["start"], config["end"], ROOT / "data" / "prices.csv"
    )
    close, open_ = prices["Close"], prices["Open"]
    for problem in data.quality_problems(close):
        print("data warning:", problem)
    universe = data.membership(close, config["lookback_days"] + 1)
    dollar_volume = (close * prices["Volume"]).rolling(60, min_periods=20).mean()
    return config, close, open_, dollar_volume, universe, CostModel(**config["costs"])


def table(results):
    """Format one row of portfolio metrics per backtest."""
    raw = pd.DataFrame(
        {name: {**summary(r.equity), "Orders/year": r.trades / (len(r.equity) / 252)}
         for name, r in results.items()}
    ).T
    shown = raw.astype(object)
    for column in shown:
        percent = column in ["CAGR", "Max drawdown", "Worst day", "Worst month"]
        fmt = "{:.1%}" if percent else ("{:.2f}" if column == "Sharpe" else "{:.0f}")
        shown[column] = raw[column].map(fmt.format)
    return shown


def main() -> None:
    config, close, open_, dollar_volume, universe, costs = load()
    lookback = config["lookback_days"]

    trend = strategy.trend_weights(close, universe, lookback)
    equal = strategy.equal_weights(close, universe)
    mix = pd.DataFrame(config["benchmark_60_40"], index=trend.index).reindex(
        columns=close.columns, fill_value=0.0
    )
    # Every candidate is measured from the same date, once all of them can trade.
    first = trend.index[universe.loc[trend.index].all(axis=1)][0]

    runs = {
        "Trend, no costs": (trend, FRICTIONLESS),
        "Trend": (trend, costs),
        "Equal weight": (equal, costs),
        "60/40": (mix, costs),
    }
    results = {
        name: run_backtest(
            open_.loc[first:],
            close.loc[first:],
            weights.loc[first:],
            model,
            dollar_volume=dollar_volume.loc[first:],
            membership=universe.loc[first:],
        )
        for name, (weights, model) in runs.items()
    }

    header = f"{close.loc[first:].index[0]:%Y-%m-%d} to {close.index[-1]:%Y-%m-%d}"
    print(f"\n{header}\n{table(results).to_string()}")

    figures = ROOT / "figures"
    figures.mkdir(exist_ok=True)
    fig, (top, bottom) = plt.subplots(2, 1, figsize=(9, 6), sharex=True, height_ratios=[2, 1])
    for name in ["Trend", "Equal weight", "60/40"]:
        equity = results[name].equity
        top.plot(equity / equity.iloc[0], label=name)
        bottom.plot(drawdown(equity))
    top.set_title(f"Growth of 1 after costs, {header}")
    top.legend()
    bottom.set_title("Drawdown")
    fig.tight_layout()
    fig.savefig(figures / "example.png", dpi=130)


if __name__ == "__main__":
    main()
