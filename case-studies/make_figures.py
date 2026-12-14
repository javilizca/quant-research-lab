"""Figures for the case studies.

The inputs are aggregate results from the private research repository (paid data
that cannot be redistributed), so they appear here as constants.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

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
    names = [10, 20, 30, 45, 60, 100, 200]
    effects = [4.80, 3.37, 2.68, 2.16, 1.86, 1.38, 0.81]  # measured, 21-day holding
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(names, effects, marker="o", color="#2f5d8c")
    ax.axhspan(1, 2, color="#d08c3c", alpha=0.2, label="1-2 pp/year: a typical published edge")
    ax.set_xlabel("Stocks in the portfolio")
    ax.set_ylabel("Minimum detectable effect (pp/year)")
    ax.set_title("What 8 years of S&P 500 data can see (t = 2)")
    ax.legend()
    fig.tight_layout()
    fig.savefig(FIGURES / "power.png", dpi=130)


if __name__ == "__main__":
    FIGURES.mkdir(exist_ok=True)
    sharpe_bars()
    detectable_effect()
