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
from quant_lab.trades import r_multiples, t_statistic

HORIZONS = [1, 5, 21, 63]  # fixed before running; every cell is reported
TOP = 3
POSITION = 10_000.0  # dollars, to price the round trip
# Stop for the second step, fixed before running: two weekly standard deviations.
STOP_WEEKS = 2.0
TARGET_R = 2.0  # take profit at twice the distance to the stop
EXITS = {"none": (False, None), "stop": (True, None), "stop and target": (True, TARGET_R)}


def with_stops(signals, open_, close, ready, cost):
    """Mean R of the top assets under each exit rule, against holding all of them."""
    distance = STOP_WEEKS * close.pct_change().rolling(20).std() * 5**0.5
    rows = []
    for name, score in signals.items():
        usable = score.where(ready, axis=0).notna().all(axis=1)
        for horizon in HORIZONS[1:]:  # one day leaves no room for a stop
            dates = score.index[usable][: -(horizon + 1)][::horizon]
            chosen = score.loc[dates].rank(axis=1, ascending=False, method="first") <= TOP
            for exits, (use_stop, target_r) in EXITS.items():
                r = r_multiples(
                    open_, close, distance, dates, horizon,
                    cost=cost, use_stop=use_stop, target_r=target_r,
                )
                top = r.where(chosen).mean(axis=1)
                rows.append(
                    {
                        "signal": name.split(" (")[0],
                        "days": horizon,
                        "exits": exits,
                        "mean R": top.mean(),
                        "all assets R": r.mean(axis=1).mean(),
                        "t of difference": t_statistic((top - r.mean(axis=1)).to_numpy()),
                        "winners": (r.where(chosen).stack() > 0).mean(),
                    }
                )
    return pd.DataFrame(rows)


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

    table = with_stops(signals, open_, close, ready, round_trip / 1e4)
    print(f"\nResults in R, net of costs\n{table.round(2).to_string(index=False)}")


if __name__ == "__main__":
    main()
