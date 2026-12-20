"""Figures for the case studies.

The inputs are aggregate results from the private research repository (paid data
that cannot be redistributed), so they appear here as constants.
"""

from __future__ import annotations

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))
from quant_lab.power import minimum_detectable_effect  # noqa: E402

FIGURES = Path(__file__).parent.parent / "figures"


def sharpe_bars() -> None:
    labels = ["Today's index list,\nno costs", "Point-in-time\nmembers", "Point-in-time\n+ costs",
              "S&P 500\nbuy and hold"]
    values = [1.28, 0.61, 0.54, 0.71]
    fig, ax = plt.subplots(figsize=(8, 4))
    bars = ax.bar(labels, values, color=["#b0b0b0", "#7a9cc6", "#2f5d8c", "#d08c3c"])
    ax.bar_label(bars, fmt="%.2f")
    ax.set_title("Sharpe ratio, out of sample 2018-10 to 2024-12")
    fig.tight_layout()
    fig.savefig(FIGURES / "sharpe.png", dpi=130)


def detectable_effect() -> None:
    grid = range(10, 201)
    fig, ax = plt.subplots(figsize=(8, 4.5))
    for years, color in zip([8, 13, 20, 30], ["#1f3f5f", "#2f6f9f", "#5f9fc8", "#9cc8e0"]):
        curve = [100 * minimum_detectable_effect(0.22, n, 450, years) for n in grid]
        ax.plot(grid, curve, color=color, label=f"{years} years")
    ax.set_ylim(0, 5)
    ax.set_xlabel("Stocks in the portfolio")
    ax.set_ylabel("Minimum detectable effect (pp/year)")
    ax.set_title("Smallest detectable effect by stocks and years (t = 2)")
    ax.legend()
    fig.tight_layout()
    fig.savefig(FIGURES / "power.png", dpi=130)


if __name__ == "__main__":
    FIGURES.mkdir(exist_ok=True)
    sharpe_bars()
    detectable_effect()
