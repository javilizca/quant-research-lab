"""The engine checked against cases that can be worked out by hand."""

import numpy as np
import pandas as pd
import pytest

from quant_lab.costs import FRICTIONLESS, CostModel
from quant_lab.engine import run_backtest

DATES = pd.bdate_range("2020-01-01", periods=3)


def frame(values):
    return pd.DataFrame({"A": values}, index=DATES)


def buy_everything():
    return pd.DataFrame({"A": [1.0]}, index=DATES[:1])


def test_orders_execute_at_the_next_open_not_at_the_signal_close():
    open_, close = frame([10.0, 20.0, 20.0]), frame([10.0, 22.0, 22.0])
    result = run_backtest(open_, close, buy_everything(), FRICTIONLESS, initial_cash=100.0)
    # Bought 5 units at 20 (not 10 units at 10).
    assert result.equity.tolist() == [100.0, 110.0, 110.0]


def test_costs_reduce_equity_and_never_leave_negative_cash():
    flat = frame([10.0, 10.0, 10.0])
    costs = CostModel(commission_bps=100.0)
    result = run_backtest(flat, flat, buy_everything(), costs, initial_cash=1_000.0)
    assert result.costs > 0
    assert result.equity.iloc[-1] == pytest.approx(1_000.0 - result.costs)
    assert result.weights.iloc[-1].sum() <= 1.0 + 1e-9


def test_assets_outside_the_universe_cannot_be_bought():
    flat = frame([10.0, 10.0, 10.0])
    outside = frame([False, True, True])
    result = run_backtest(flat, flat, buy_everything(), FRICTIONLESS, membership=outside)
    assert result.trades == 0


def test_illiquid_assets_are_more_expensive():
    costs = CostModel()
    assert costs.trade_cost(1e4, adv=1e6) > costs.trade_cost(1e4, adv=1e9)


@pytest.mark.parametrize("weight", [-0.1, 1.1])
def test_invalid_weights_are_rejected(weight):
    flat = frame([10.0, 10.0, 10.0])
    with pytest.raises(ValueError):
        run_backtest(flat, flat, buy_everything() * weight, FRICTIONLESS)


def test_missing_prices_are_not_traded():
    open_ = frame([10.0, np.nan, 10.0])
    result = run_backtest(open_, frame([10.0, 10.0, 10.0]), buy_everything(), FRICTIONLESS)
    assert result.trades == 0
