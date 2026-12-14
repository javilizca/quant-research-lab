"""Volatility forecasting: the HAR model of Corsi (2009) on log volatility.

Future volatility is regressed on realised volatility over a day, a week, a month and
a quarter. One set of coefficients is shared by all assets.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from quant_lab.validation import walk_forward

DAYS = 252
WINDOWS = (1, 5, 21, 63)  # the classic horizons, not tuned
FLOOR = 1e-4


def realized(close: pd.DataFrame, window: int) -> pd.DataFrame:
    returns = close.pct_change(fill_method=None)
    if window == 1:
        # |return|, floored so that an unchanged price does not become log(0).
        daily = returns.abs() * np.sqrt(DAYS)
        return daily.clip(lower=0.1 * realized(close, 21))
    return returns.rolling(window).std() * np.sqrt(DAYS)


def forward(close: pd.DataFrame, horizon: int) -> pd.DataFrame:
    """Volatility of the ``horizon`` days *after* each date: the target, never an input."""
    return realized(close, horizon).shift(-horizon)


def har_forecast(close: pd.DataFrame, horizon: int = 21, min_train_years: int = 3) -> pd.DataFrame:
    """Out-of-sample HAR forecasts, refitted every year on an expanding window."""
    features = pd.concat({w: realized(close, w).stack() for w in WINDOWS}, axis=1)
    features = np.log(features.clip(lower=FLOOR)).dropna()
    target = forward(close, horizon).stack().reindex(features.index)

    dates = pd.Series(features.index.get_level_values(0))
    label_end = pd.Series(close.index, index=close.index).shift(-horizon)
    end = dates.map(label_end).fillna(pd.Timestamp.max)

    design = np.column_stack([np.ones(len(features)), features.to_numpy()])
    y = np.log(target.clip(lower=FLOOR)).to_numpy()
    out = np.full(len(features), np.nan)
    splits = walk_forward(
        dates,
        end,
        test_span=pd.DateOffset(years=1),
        min_train_span=pd.DateOffset(years=min_train_years),
    )
    for train, test in splits:
        coefficients, *_ = np.linalg.lstsq(design[train], y[train], rcond=None)
        out[test] = np.exp(design[test] @ coefficients)
    forecasts = pd.Series(out, index=features.index).unstack()
    return forecasts.reindex(index=close.index, columns=close.columns)


def qlike(actual: pd.DataFrame, forecast: pd.DataFrame) -> pd.Series:
    """QLIKE loss per observation (lower is better). Under-forecasting costs more."""
    ratio = (actual / forecast) ** 2
    return (ratio - np.log(ratio) - 1).stack().dropna()
