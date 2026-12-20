"""How much of a Sharpe ratio could be luck?

* Probabilistic Sharpe ratio: probability that the true Sharpe exceeds a benchmark,
  allowing for skew and fat tails.
* Deflated Sharpe ratio: the benchmark is the Sharpe you would expect from the best
  of ``n`` strategies with no skill at all.
* Block bootstrap: a confidence interval that keeps short-term dependence, for
  one Sharpe ratio or for the difference between two.

Reference: D. Bailey and M. Lopez de Prado, "The deflated Sharpe ratio" (2014).

A warning learned the hard way: for a long-only portfolio, zero is the wrong
benchmark. Random long-only portfolios already have a positive Sharpe, so compare
against them, or test the excess return over a passive alternative.
"""

from __future__ import annotations

from statistics import NormalDist

import numpy as np
import pandas as pd

DAYS = 252
EULER = 0.5772156649
NORMAL = NormalDist()


def sharpe(returns: np.ndarray) -> float:
    return float(returns.mean() / returns.std(ddof=1) * np.sqrt(DAYS))


def probabilistic_sharpe(returns: pd.Series, benchmark: float = 0.0) -> float:
    """P(true annualised Sharpe > ``benchmark``) for daily returns."""
    r = returns.dropna().to_numpy()
    observed = sharpe(r) / np.sqrt(DAYS)
    target = benchmark / np.sqrt(DAYS)
    z = (r - r.mean()) / r.std()
    skew, kurtosis = float((z**3).mean()), float((z**4).mean())
    spread = np.sqrt(1 - skew * observed + (kurtosis - 1) / 4 * observed**2)
    return NORMAL.cdf((observed - target) * np.sqrt(len(r) - 1) / spread)


def expected_best_sharpe(trials: int, sharpe_std: float) -> float:
    """Expected maximum annualised Sharpe among ``trials`` skill-less strategies.

    ``sharpe_std`` is the dispersion of the Sharpe ratios across the trials.
    """
    if trials < 2:
        return 0.0
    return sharpe_std * (
        (1 - EULER) * NORMAL.inv_cdf(1 - 1 / trials)
        + EULER * NORMAL.inv_cdf(1 - 1 / (trials * np.e))
    )


def deflated_sharpe(returns: pd.Series, trials: int, sharpe_std: float) -> float:
    return probabilistic_sharpe(returns, expected_best_sharpe(trials, sharpe_std))


def bootstrap_sharpe_interval(
    returns: pd.Series,
    *,
    block: int = 21,
    samples: int = 2000,
    level: float = 0.90,
    seed: int = 0,
) -> tuple[float, float]:
    """Circular block bootstrap interval for the annualised Sharpe ratio."""
    r = returns.dropna().to_numpy()
    rng = np.random.default_rng(seed)
    blocks = int(np.ceil(len(r) / block))
    values = np.empty(samples)
    for i in range(samples):
        starts = rng.integers(0, len(r), blocks)
        index = (starts[:, None] + np.arange(block)).ravel()[: len(r)] % len(r)
        values[i] = sharpe(r[index])
    tail = (1 - level) / 2
    low, high = np.quantile(values, [tail, 1 - tail])
    return float(low), float(high)


def probability_of_higher_sharpe(
    returns: pd.Series,
    other: pd.Series,
    *,
    block: int = 21,
    samples: int = 2000,
    seed: int = 0,
) -> float:
    """Share of reshuffled histories in which ``returns`` has the higher Sharpe ratio.

    Both series are reshuffled on the same days, so their correlation is kept.
    """
    both = pd.concat([returns, other], axis=1).dropna().to_numpy()
    rng = np.random.default_rng(seed)
    blocks = int(np.ceil(len(both) / block))
    wins = 0
    for _ in range(samples):
        starts = rng.integers(0, len(both), blocks)
        index = (starts[:, None] + np.arange(block)).ravel()[: len(both)] % len(both)
        wins += sharpe(both[index, 0]) > sharpe(both[index, 1])
    return wins / samples
