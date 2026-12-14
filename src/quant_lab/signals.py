"""Does a signal carry information? Ask that before building a strategy.

At each formation date the ``top`` assets by score are compared with the average of
all assets over the following ``horizon`` days. The same is done with assets drawn at
random, which shows how large a difference luck alone produces.

Returns go from the next open to the open ``horizon`` days later. Formation dates are
``horizon`` days apart, so observations do not overlap.
"""

from __future__ import annotations

import numpy as np
import pandas as pd


def t_statistic(values: np.ndarray) -> float:
    """Mean divided by its standard error. Assumes independent observations."""
    values = np.asarray(values, dtype=float)
    return float(values.mean() / (values.std(ddof=1) / np.sqrt(len(values))))


def forward_returns(open_: pd.DataFrame, horizon: int) -> pd.DataFrame:
    """Return earned by a decision taken at the close of each date."""
    entry = open_.shift(-1)
    return entry.shift(-horizon) / entry - 1


def information_profile(
    score: pd.DataFrame,
    open_: pd.DataFrame,
    horizon: int,
    *,
    top: int = 3,
    draws: int = 2000,
    seed: int = 0,
) -> dict[str, float]:
    """Excess return of the top assets over all assets, against a random control."""
    outcome = forward_returns(open_, horizon)
    usable = score.notna().all(axis=1) & outcome.notna().all(axis=1)
    dates = score.index[usable][::horizon]
    values, future = score.loc[dates].to_numpy(), outcome.loc[dates].to_numpy()
    relative = future - future.mean(axis=1, keepdims=True)
    rows = np.arange(len(dates))[:, None]

    chosen = np.argsort(-values, axis=1, kind="stable")[:, :top]
    per_date = relative[rows, chosen].mean(axis=1)
    observed = per_date.mean()

    rng = np.random.default_rng(seed)
    control = np.empty(draws)
    for i in range(draws):
        random_choice = rng.random(values.shape).argsort(axis=1)[:, :top]
        control[i] = relative[rows, random_choice].mean()
    low, high = np.quantile(control, [0.05, 0.95])

    return {
        "horizon": horizon,
        "observations": len(dates),
        "excess_bps": float(observed * 1e4),
        "t_stat": t_statistic(per_date),
        "control_low_bps": float(low * 1e4),
        "control_high_bps": float(high * 1e4),
        # share of random selections at least as good as the signal
        "p_random": float((1 + (control >= observed).sum()) / (1 + draws)),
    }
