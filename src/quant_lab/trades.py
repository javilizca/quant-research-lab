"""Trade by trade results in R, the multiple of the amount risked.

A trade opened with a stop ``d`` below the entry price risks ``d``. Its result in R is
the net return divided by ``d``, so trades on calm and volatile assets are comparable.

Stop and target are checked at each close and executed at the next open, so a gap can
lose more than 1 R.
"""

from __future__ import annotations

import numpy as np
import pandas as pd


def t_statistic(values: np.ndarray) -> float:
    """Mean divided by its standard error. Assumes independent observations."""
    values = np.asarray(values, dtype=float)
    return float(values.mean() / (values.std(ddof=1) / np.sqrt(len(values))))


def r_multiples(
    open_: pd.DataFrame,
    close: pd.DataFrame,
    stop_distance: pd.DataFrame,
    dates: pd.DatetimeIndex,
    horizon: int,
    *,
    cost: float = 0.0,
    use_stop: bool = True,
    target_r: float | None = None,
) -> pd.DataFrame:
    """R of a long trade in every asset, opened after each formation date.

    ``stop_distance`` is a fraction of the entry price and is read on the formation
    date. ``cost`` is the round trip, as a fraction. Without ``use_stop`` the trade is
    not stopped out, and the distance only serves as the unit of risk. ``target_r`` takes
    profit once the price is that many times the distance above the entry.
    """
    result = np.full((len(dates), open_.shape[1]), np.nan)
    opens, closes = open_.to_numpy(), close.to_numpy()
    for row, start in enumerate(open_.index.get_indexer(dates)):
        entry = start + 1
        last = entry + horizon
        if last >= len(opens):
            continue
        risk = stop_distance.iloc[start].to_numpy()
        for column in range(opens.shape[1]):
            price = opens[entry, column]
            exit_price = opens[last, column]
            path = closes[entry:last, column]
            out = np.zeros(len(path), dtype=bool)
            if use_stop:
                out |= path <= price * (1 - risk[column])
            if target_r is not None:
                out |= path >= price * (1 + target_r * risk[column])
            if out.any():
                exit_price = opens[entry + out.argmax() + 1, column]
            result[row, column] = (exit_price / price - 1 - cost) / risk[column]
    return pd.DataFrame(result, index=dates, columns=open_.columns)
