"""Information profile of two well-known signals, before building any strategy.

    python run_signals.py
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from run_example import load

from quant_lab.signals import information_profile

HORIZONS = [1, 5, 21, 63]  # fixed before running; every cell is reported
TOP = 3
POSITION = 10_000.0  # dollars, to price the round trip


def main() -> None:
    _, close, open_, dollar_volume, universe, costs = load()
    ready = universe.all(axis=1)  # compare the same ten assets on every date
    signals = {
        "Momentum (12 months, skipping the last)": close.shift(21) / close.shift(252) - 1,
        "Reversal (last 5 days, inverted)": -(close / close.shift(5) - 1),
    }
    typical_adv = float(dollar_volume.loc[ready].median().median())
    round_trip = 2 * costs.trade_cost(POSITION, typical_adv) / POSITION * 1e4

    figure, axes = plt.subplots(1, len(signals), figsize=(10, 4), sharey=True)
    for axis, (name, score) in zip(axes, signals.items(), strict=True):
        profile = pd.DataFrame(
            information_profile(score.where(ready, axis=0), open_, h, top=TOP) for h in HORIZONS
        ).set_index("horizon")
        print(f"\n{name}\n{profile.round(3).to_string()}")

        x = range(len(HORIZONS))
        axis.fill_between(x, profile["control_low_bps"], profile["control_high_bps"],
                          alpha=0.2, color="gray", label="90 % of random picks")
        axis.plot(x, profile["excess_bps"], marker="o", color="#2f5d8c", label="signal")
        axis.axhline(round_trip, color="#d08c3c", linestyle="--", label="round-trip cost")
        axis.axhline(0, color="black", linewidth=0.5)
        axis.set_xticks(list(x), [str(h) for h in HORIZONS])
        axis.set_xlabel("Days held")
        axis.set_title(name, fontsize=10)
    axes[0].set_ylabel("Excess over all assets (bps)")
    axes[0].legend(fontsize=8)
    figure.tight_layout()
    path = Path(__file__).parent / "figures" / "signals.png"
    path.parent.mkdir(exist_ok=True)
    figure.savefig(path, dpi=130)
    print(f"\nRound-trip cost: {round_trip:.1f} bps")


if __name__ == "__main__":
    main()
