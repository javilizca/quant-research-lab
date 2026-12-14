import numpy as np
import pandas as pd
import pytest

from quant_lab.signals import forward_returns, information_profile, t_statistic

INDEX = pd.bdate_range("2015-01-01", periods=1000)


def random_frame(seed: int, scale: float = 0.01) -> pd.DataFrame:
    values = np.random.default_rng(seed).normal(0, scale, (len(INDEX), 8))
    return pd.DataFrame(values, index=INDEX, columns=list("ABCDEFGH"))


def test_returns_start_at_the_next_open():
    open_ = pd.DataFrame({"A": [1.0, 2.0, 3.0, 6.0]}, index=INDEX[:4])
    assert forward_returns(open_, 2)["A"].iloc[0] == pytest.approx(6.0 / 2.0 - 1)


def test_a_signal_that_knows_the_future_is_detected():
    open_ = 100 * (1 + random_frame(0)).cumprod()
    cheating = forward_returns(open_, 5)
    result = information_profile(cheating, open_, 5, draws=200)
    assert result["excess_bps"] > result["control_high_bps"]
    assert result["p_random"] < 0.01


def test_noise_is_not_detected():
    open_ = 100 * (1 + random_frame(1)).cumprod()
    result = information_profile(random_frame(2), open_, 5, draws=200)
    assert 0.02 < result["p_random"] < 0.98


def test_t_statistic():
    assert t_statistic(np.array([1.0, 2.0, 3.0])) == pytest.approx(2.0 / (1.0 / np.sqrt(3)))
