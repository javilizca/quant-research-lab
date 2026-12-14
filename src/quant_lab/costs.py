"""Transaction costs. They are part of the engine, not an optional extra.

Cost of one side of a trade, in basis points of notional:

    commission + half spread (wider for illiquid assets) + square-root market impact
"""

from __future__ import annotations

import math
from dataclasses import dataclass

BPS = 1e-4


@dataclass(frozen=True)
class CostModel:
    commission_bps: float = 1.0
    spread_at_reference_bps: float = 1.0
    reference_adv: float = 50_000_000.0  # daily dollar volume of a "liquid" asset
    min_half_spread_bps: float = 0.5
    max_half_spread_bps: float = 25.0
    impact_coefficient_bps: float = 50.0  # cost when trading 100 % of daily volume
    fallback_adv: float = 10_000_000.0  # no volume data means assume illiquid

    def half_spread_bps(self, adv: float | None) -> float:
        raw = self.spread_at_reference_bps * math.sqrt(self.reference_adv / self._adv(adv))
        return min(max(raw, self.min_half_spread_bps), self.max_half_spread_bps)

    def impact_bps(self, notional: float, adv: float | None) -> float:
        participation = min(abs(notional) / self._adv(adv), 1.0)
        return self.impact_coefficient_bps * math.sqrt(participation)

    def trade_cost(self, notional: float, adv: float | None = None) -> float:
        """Money paid to trade ``notional`` dollars once (buy or sell)."""
        notional = abs(notional)
        if notional == 0:
            return 0.0
        bps = self.commission_bps + self.half_spread_bps(adv) + self.impact_bps(notional, adv)
        return notional * bps * BPS

    def _adv(self, adv: float | None) -> float:
        if adv is None or not math.isfinite(adv) or adv <= 0:
            return self.fallback_adv
        return adv


FRICTIONLESS = CostModel(
    commission_bps=0.0,
    spread_at_reference_bps=0.0,
    min_half_spread_bps=0.0,
    max_half_spread_bps=0.0,
    impact_coefficient_bps=0.0,
)
