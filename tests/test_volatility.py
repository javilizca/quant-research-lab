import numpy as np
import pandas as pd

from quant_lab import volatility as vol


def prices(days: int = 1500) -> pd.DataFrame:
    rng = np.random.default_rng(0)
    index = pd.bdate_range("2012-01-01", periods=days)
    returns = rng.normal(0.0, 0.01, (days, 3))
    return pd.DataFrame(100 * np.exp(returns.cumsum(axis=0)), index=index, columns=list("ABC"))


def test_target_uses_only_later_prices():
    close = prices()
    date = close.index[500]
    altered = close.copy()
    altered.loc[altered.index < date] = 100.0  # destroy the past
    pd.testing.assert_series_equal(
        vol.forward(close, 21).loc[date], vol.forward(altered, 21).loc[date]
    )


def test_changing_the_future_does_not_change_past_forecasts():
    close = prices()
    cut = close.index[1200]
    altered = close.copy()
    later = altered.index > cut
    altered.loc[later] *= np.linspace(1, 3, later.sum())[:, None]
    pd.testing.assert_frame_equal(
        vol.har_forecast(close).loc[:cut], vol.har_forecast(altered).loc[:cut]
    )
