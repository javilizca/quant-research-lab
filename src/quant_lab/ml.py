"""Machine-learning scores for ranking assets, trained walk-forward with purging.

The target is whether an asset beats the median of the others over the next
``horizon`` days. Every prediction comes from a model fitted only on samples whose
outcome was already known.
"""

from __future__ import annotations

from collections.abc import Callable

import numpy as np
import pandas as pd

from quant_lab.signals import forward_returns
from quant_lab.validation import walk_forward


def features(close: pd.DataFrame) -> pd.DataFrame:
    """One row per (date, asset): past returns and volatility, ranked across assets."""
    raw = {f"ret_{n}": close / close.shift(n) - 1 for n in (5, 21, 63, 252)}
    raw["vol_21"] = close.pct_change(fill_method=None).rolling(21).std()
    ranked = {name: frame.rank(axis=1, pct=True) - 0.5 for name, frame in raw.items()}
    complete = pd.concat({name: f.stack() for name, f in ranked.items()}, axis=1)
    return complete.dropna()


def walk_forward_scores(
    close: pd.DataFrame,
    open_: pd.DataFrame,
    make_model: Callable[[], object],
    *,
    horizon: int = 21,
    min_train_years: int = 3,
) -> pd.DataFrame:
    """Out-of-sample probability of beating the median, refitted every year.

    ``make_model`` returns a fresh object with ``fit`` and ``predict_proba``.
    """
    x = features(close)
    future = forward_returns(open_, horizon)
    beats = future.gt(future.median(axis=1), axis=0).astype(float).where(future.notna())
    y = beats.stack().reindex(x.index)

    dates = pd.Series(x.index.get_level_values(0))
    # The outcome of date t is known at the open of t + 1 + horizon.
    known = pd.Series(close.index, index=close.index).shift(-(horizon + 1))
    end = dates.map(known).fillna(pd.Timestamp.max)

    out = np.full(len(x), np.nan)
    splits = walk_forward(
        dates,
        end,
        test_span=pd.DateOffset(years=1),
        min_train_span=pd.DateOffset(years=min_train_years),
    )
    values, target = x.to_numpy(), y.to_numpy()
    for train, test in splits:
        train = train[~np.isnan(target[train])]
        model = make_model()
        model.fit(values[train], target[train])
        out[test] = model.predict_proba(values[test])[:, 1]
    scores = pd.Series(out, index=x.index).unstack()
    return scores.reindex(index=close.index, columns=close.columns)
