"""Tests that fail if information from the future reaches a decision."""

import numpy as np
import pandas as pd

from quant_lab import data, strategy
from quant_lab.validation import walk_forward


def random_prices(days: int = 600, assets: int = 4) -> pd.DataFrame:
    rng = np.random.default_rng(0)
    returns = rng.normal(0.0003, 0.01, (days, assets))
    index = pd.bdate_range("2015-01-01", periods=days)
    return pd.DataFrame(100 * np.exp(returns.cumsum(axis=0)), index=index, columns=list("ABCD"))


def test_changing_the_future_does_not_change_past_weights():
    close = random_prices()
    cut = close.index[400]
    altered = close.copy()
    altered.loc[altered.index > cut] *= 3.0

    for prices_a, prices_b in [(close, altered)]:
        a = strategy.trend_weights(prices_a, data.membership(prices_a, 100), 100)
        b = strategy.trend_weights(prices_b, data.membership(prices_b, 100), 100)
        pd.testing.assert_frame_equal(a.loc[:cut], b.loc[:cut])


def test_universe_only_admits_assets_with_enough_history():
    close = random_prices()
    close.iloc[:300, 0] = np.nan  # listed late
    universe = data.membership(close, 100)
    assert not universe["A"].iloc[:399].any()
    assert universe["A"].iloc[399:].all()


def test_walk_forward_purges_overlapping_labels():
    start = pd.Series(pd.bdate_range("2010-01-01", periods=2000))
    end = start + pd.Timedelta(days=30)
    splits = list(
        walk_forward(
            start,
            end,
            test_span=pd.DateOffset(years=1),
            min_train_span=pd.DateOffset(years=3),
            embargo=pd.Timedelta(days=5),
        )
    )
    assert len(splits) > 1
    for train, test in splits:
        assert end.iloc[train].max() < start.iloc[test].min() - pd.Timedelta(days=5)
