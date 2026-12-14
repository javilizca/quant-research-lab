import numpy as np
import pandas as pd
import pytest

from quant_lab.portfolio import combine, inverse_volatility

INDEX = pd.bdate_range("2020-01-01", periods=600)


def test_a_strategy_keeps_its_target_until_it_decides_again():
    slow = pd.DataFrame({"A": [1.0], "B": [0.0]}, index=INDEX[:1])
    fast = pd.DataFrame({"A": [0.0, 1.0], "B": [1.0, 0.0]}, index=INDEX[:2])
    mix = combine({"slow": slow, "fast": fast})
    assert mix.loc[INDEX[0]].tolist() == [0.5, 0.5]
    assert mix.loc[INDEX[1]].tolist() == [1.0, 0.0]


def test_the_calmer_strategy_gets_more_capital_using_only_the_past():
    rng = np.random.default_rng(0)
    returns = pd.DataFrame(
        {"calm": rng.normal(0, 0.005, 600), "wild": rng.normal(0, 0.02, 600)}, index=INDEX
    )
    shares = inverse_volatility(returns)
    assert shares["calm"].iloc[-1] == pytest.approx(0.8, abs=0.05)
    changed = returns.copy()
    changed.iloc[400:] *= 10
    pd.testing.assert_frame_equal(inverse_volatility(changed).iloc[:400], shares.iloc[:400])
