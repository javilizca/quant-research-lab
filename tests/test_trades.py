import numpy as np
import pandas as pd
import pytest

from quant_lab.trades import r_multiples, t_statistic

INDEX = pd.bdate_range("2015-01-01", periods=6)


def prices(values: list[float]) -> pd.DataFrame:
    return pd.DataFrame({"A": values}, index=INDEX)


def run(open_, close, use_stop=True):
    distance = pd.DataFrame({"A": [0.10] * 6}, index=INDEX)
    return r_multiples(open_, close, distance, INDEX[:1], 3, use_stop=use_stop).iloc[0, 0]


def test_a_winner_is_measured_in_units_of_the_risk():
    open_ = prices([100, 100, 105, 110, 120, 120])
    assert run(open_, open_) == pytest.approx(0.20 / 0.10)


def test_stop_is_executed_at_the_open_after_the_close_that_triggers_it():
    open_ = prices([100, 100, 95, 80, 130, 130])
    close = prices([100, 100, 89, 85, 130, 130])
    assert run(open_, close) == pytest.approx(-0.20 / 0.10)  # gap: worse than -1 R
    assert run(open_, close, use_stop=False) == pytest.approx(0.30 / 0.10)


def test_take_profit_is_executed_at_the_next_open():
    open_ = prices([100, 100, 125, 130, 80, 80])
    close = prices([100, 122, 125, 130, 80, 80])
    distance = pd.DataFrame({"A": [0.10] * 6}, index=INDEX)
    r = r_multiples(open_, close, distance, INDEX[:1], 3, target_r=2.0).iloc[0, 0]
    assert r == pytest.approx(0.25 / 0.10)  # sold at 125, before the fall


def test_t_statistic():
    assert t_statistic(np.array([1.0, 2.0, 3.0])) == pytest.approx(2.0 / (1.0 / np.sqrt(3)))
