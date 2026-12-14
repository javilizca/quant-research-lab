"""Daily portfolio backtest with the three details that most often inflate results.

1. A decision made with the close of day ``t`` is executed at the **open of t+1**.
2. Every trade pays costs.
3. An asset can only be bought while it belongs to the tradable universe.

The engine takes target weights and knows nothing about how they were produced.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd

from quant_lab.costs import CostModel


@dataclass(frozen=True)
class Result:
    equity: pd.Series  # portfolio value at each close
    weights: pd.DataFrame  # weights actually held at each close
    costs: float  # total money paid in costs
    trades: int  # number of executed orders


def run_backtest(
    open_: pd.DataFrame,
    close: pd.DataFrame,
    target_weights: pd.DataFrame,
    costs: CostModel,
    *,
    dollar_volume: pd.DataFrame | None = None,
    membership: pd.DataFrame | None = None,
    initial_cash: float = 100_000.0,
    min_trade_weight: float = 0.001,
) -> Result:
    """Simulate a long-only portfolio.

    Parameters
    ----------
    open_, close
        Prices, dates by tickers.
    target_weights
        One row per decision date (close of that day). Rows must sum to at most 1.
    dollar_volume
        Average daily dollar volume, used for spread and impact. Only values up to
        the decision date are read.
    membership
        Boolean, dates by tickers: may this asset be held on this date?
    """
    if (target_weights < 0).to_numpy().any():
        raise ValueError("long-only engine: negative weights are not allowed")
    if (target_weights.sum(axis=1) > 1 + 1e-9).any():
        raise ValueError("weights add up to more than 100 %")

    tickers = list(close.columns)
    cash = float(initial_cash)
    units = pd.Series(0.0, index=tickers)
    last_price = pd.Series(np.nan, index=tickers)
    pending: pd.Series | None = None
    pending_date: pd.Timestamp | None = None
    equity, held, total_cost, trades = [], [], 0.0, 0

    for date in close.index:
        if pending is not None:
            price = open_.loc[date]
            mark = price.fillna(last_price)
            value = cash + float((units * mark).sum())
            wanted = pending.reindex(tickers).fillna(0.0)
            if membership is not None:
                wanted = wanted.where(membership.loc[pending_date], 0.0)
            delta = wanted * value - (units * mark).fillna(0.0)
            delta = delta[(delta.abs() > min_trade_weight * value) & price.notna()]

            # Sales first, so that the purchases are funded.
            for ticker, amount in delta.sort_values().items():
                adv = None if dollar_volume is None else dollar_volume.at[pending_date, ticker]
                cost = costs.trade_cost(amount, adv)
                if amount > 0 and amount + cost > cash:
                    scale = max(cash, 0.0) / (amount + cost)
                    amount, cost = amount * scale, cost * scale
                units[ticker] += amount / price[ticker]
                cash -= amount + cost
                total_cost += cost
                trades += 1
            pending = None

        last_price = close.loc[date].fillna(last_price)
        positions = (units * last_price).fillna(0.0)
        value = cash + float(positions.sum())
        equity.append(value)
        held.append(positions / value)

        if date in target_weights.index:
            pending, pending_date = target_weights.loc[date], date

    return Result(
        equity=pd.Series(equity, index=close.index, name="equity"),
        weights=pd.DataFrame(held, index=close.index),
        costs=total_cost,
        trades=trades,
    )
