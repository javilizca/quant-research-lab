import numpy as np
import pandas as pd
import pytest

from quant_lab import significance as sig


def noise(seed: int, days: int = 1000, drift: float = 0.0) -> pd.Series:
    return pd.Series(np.random.default_rng(seed).normal(drift, 0.01, days))


def test_probability_is_one_half_at_the_observed_sharpe():
    returns = noise(0, drift=0.0005)
    observed = sig.sharpe(returns.to_numpy())
    assert sig.probabilistic_sharpe(returns, observed) == pytest.approx(0.5)


def test_expected_best_sharpe_matches_simulation():
    rng = np.random.default_rng(1)
    best = rng.normal(0.0, 0.5, (4000, 20)).max(axis=1).mean()
    assert sig.expected_best_sharpe(20, 0.5) == pytest.approx(best, rel=0.05)


def test_more_trials_make_the_same_result_less_convincing():
    returns = noise(2, drift=0.0006)
    assert sig.deflated_sharpe(returns, 100, 0.3) < sig.deflated_sharpe(returns, 2, 0.3)


def test_bootstrap_interval_contains_the_estimate():
    returns = noise(3, drift=0.0004)
    low, high = sig.bootstrap_sharpe_interval(returns, samples=300)
    assert low < sig.sharpe(returns.to_numpy()) < high


def test_higher_sharpe_ignores_how_much_is_invested():
    returns = noise(2, drift=0.0005)
    worse = returns - 0.0005
    assert sig.probability_of_higher_sharpe(returns, worse) == 1.0
    half = worse * 0.5  # half the position, same Sharpe as the whole
    assert sig.probability_of_higher_sharpe(returns, half) == 1.0
