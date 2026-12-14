"""The example strategy: a textbook trend filter, on purpose.

The goal of the example is to show the process, not to sell an edge.
"""

from __future__ import annotations

import pandas as pd


def month_ends(index: pd.DatetimeIndex) -> pd.DatetimeIndex:
    """Last trading day of each month present in ``index``."""
    return pd.DatetimeIndex(index.to_series().groupby(index.to_period("M")).max())


def trend_weights(close: pd.DataFrame, universe: pd.DataFrame, lookback: int) -> pd.DataFrame:
    """Each asset gets an equal slot; it is filled only if the asset is trending up.

    An empty slot stays in cash.
    """
    past_return = close / close.shift(lookback) - 1
    dates = month_ends(close.index)
    members = universe.loc[dates]
    slots = members.sum(axis=1).clip(lower=1)
    return ((past_return.loc[dates] > 0) & members).astype(float).div(slots, axis=0)


def equal_weights(close: pd.DataFrame, universe: pd.DataFrame) -> pd.DataFrame:
    """Benchmark: hold everything that is in the universe."""
    members = universe.loc[month_ends(close.index)].astype(float)
    return members.div(members.sum(axis=1).clip(lower=1), axis=0)
