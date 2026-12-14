"""What is the smallest edge this data can detect?

Worth answering *before* testing an idea. For a portfolio of ``n`` names compared
with an equal-weighted index of ``universe`` names, the noise is the
stock-specific volatility that does not diversify away:

    tracking volatility = sigma_stock * sqrt((1 - n / universe) / n)
    minimum detectable effect (t = 2) = 2 * tracking volatility / sqrt(years)
"""

from __future__ import annotations

import math


def tracking_volatility(sigma_stock: float, n: int, universe: int) -> float:
    if not 0 < n <= universe:
        raise ValueError("n must be between 1 and the universe size")
    return sigma_stock * math.sqrt((1 - n / universe) / n)


def minimum_detectable_effect(sigma_stock: float, n: int, universe: int, years: float) -> float:
    return 2 * tracking_volatility(sigma_stock, n, universe) / math.sqrt(years)


def years_needed(sigma_stock: float, n: int, universe: int, effect: float) -> float:
    return (2 * tracking_volatility(sigma_stock, n, universe) / effect) ** 2
