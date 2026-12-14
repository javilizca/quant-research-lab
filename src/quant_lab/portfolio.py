"""Put several strategies into one portfolio.

Each strategy is a table of target weights on its own decision dates. The portfolio
holds a slice of capital in each one, and the orders are netted: if one strategy sells
what another buys, only the difference is traded.
"""

from __future__ import annotations

import pandas as pd


def combine(weights: dict[str, pd.DataFrame], shares: pd.DataFrame | None = None) -> pd.DataFrame:
    """Blend target weights on the union of all decision dates.

    A strategy keeps its last target until it decides again. ``shares`` is the fraction
    of capital per strategy (dates by strategy names); equal shares if not given.
    """
    dates = pd.DatetimeIndex(sorted(set().union(*[w.index for w in weights.values()])))
    held = {name: w.reindex(dates).ffill().fillna(0.0) for name, w in weights.items()}
    if shares is None:
        return sum(held.values()) / len(held)
    shares = shares.reindex(dates).ffill().fillna(1.0 / len(held))
    return sum(frame.mul(shares[name], axis=0) for name, frame in held.items())


def inverse_volatility(returns: pd.DataFrame, window: int = 252) -> pd.DataFrame:
    """Shares that give each strategy a similar amount of risk, from past returns only."""
    inverse = 1.0 / returns.rolling(window, min_periods=window // 2).std()
    shares = inverse.div(inverse.sum(axis=1), axis=0)
    return shares.where(inverse.notna().all(axis=1), 1.0 / returns.shape[1])
