"""Download, check and describe the data used by the example.

Prices are fetched from Yahoo Finance at run time and cached locally. They are not
redistributed with this repository.
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

FIELDS = ["Open", "Close", "Volume"]


def download(tickers: list[str], start: str, end: str, cache: Path) -> dict[str, pd.DataFrame]:
    """Return ``{field: dates x tickers}``, adjusted for splits and dividends."""
    if cache.exists():
        raw = pd.read_csv(cache, header=[0, 1], index_col=0, parse_dates=True)
    else:
        import yfinance as yf

        raw = yf.download(tickers, start=start, end=end, auto_adjust=True, progress=False)
        if raw.empty:
            raise RuntimeError("no data downloaded")
        raw = raw[FIELDS]
        cache.parent.mkdir(parents=True, exist_ok=True)
        raw.to_csv(cache)
    missing = [t for t in tickers if t not in raw["Close"] or raw["Close"][t].isna().all()]
    if missing:
        raise RuntimeError(f"no prices for: {missing}")
    return {field: raw[field][tickers] for field in FIELDS}


def quality_problems(close: pd.DataFrame, max_daily_move: float = 0.35) -> list[str]:
    """Cheap checks that catch most broken price series."""
    problems = []
    if not close.index.is_monotonic_increasing or close.index.has_duplicates:
        problems.append("dates are not unique and sorted")
    for ticker in close:
        series = close[ticker].dropna()
        if (series <= 0).any():
            problems.append(f"{ticker}: non-positive price")
        jumps = series.pct_change().abs()
        if (jumps > max_daily_move).any():
            problems.append(f"{ticker}: daily move above {max_daily_move:.0%}")
        gaps = close[ticker].loc[series.index[0] : series.index[-1]].isna().sum() if len(series) else 0
        if gaps:
            problems.append(f"{ticker}: {gaps} missing days inside its history")
    return problems


def membership(close: pd.DataFrame, min_history: int) -> pd.DataFrame:
    """Point-in-time universe: an asset enters once it has ``min_history`` prices.

    The rule uses only information available on each date.
    """
    return close.notna().cumsum() >= min_history
