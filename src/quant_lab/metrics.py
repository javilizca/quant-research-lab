"""Portfolio-level metrics."""

from __future__ import annotations

import numpy as np
import pandas as pd

DAYS = 252


def drawdown(equity: pd.Series) -> pd.Series:
    return equity / equity.cummax() - 1.0


def summary(equity: pd.Series) -> dict[str, float]:
    returns = equity.pct_change().dropna()
    years = len(returns) / DAYS
    monthly = equity.resample("ME").last().pct_change().dropna()
    std = returns.std()
    return {
        "CAGR": float((equity.iloc[-1] / equity.iloc[0]) ** (1 / years) - 1),
        "Sharpe": float(returns.mean() / std * np.sqrt(DAYS)) if std > 0 else float("nan"),
        "Max drawdown": float(drawdown(equity).min()),
        "Worst day": float(returns.min()),
        "Worst month": float(monthly.min()),
    }
