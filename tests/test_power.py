"""The analytical formula checked against a simulation."""

import numpy as np
import pytest

from quant_lab.power import minimum_detectable_effect, tracking_volatility, years_needed


def test_tracking_volatility_matches_random_portfolios():
    rng = np.random.default_rng(1)
    sigma, n, universe = 0.22, 30, 450
    returns = rng.normal(0.0, sigma, (20_000, universe))  # stock-specific part only
    excess = returns[:, :n].mean(axis=1) - returns.mean(axis=1)
    assert excess.std() == pytest.approx(tracking_volatility(sigma, n, universe), rel=0.03)


def test_years_needed_is_the_inverse_of_the_minimum_effect():
    years = years_needed(0.22, 30, 450, effect=0.01)
    assert minimum_detectable_effect(0.22, 30, 450, years) == pytest.approx(0.01)
