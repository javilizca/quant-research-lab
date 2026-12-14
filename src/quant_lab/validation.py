"""Walk-forward splits with purging and embargo.

When a label looks ``h`` days ahead, a training sample taken just before the test
period already contains part of what the model is asked to predict. Purging removes
those samples; the embargo leaves an extra gap for serial correlation.

Reference: M. Lopez de Prado, *Advances in Financial Machine Learning*, ch. 7.
"""

from __future__ import annotations

from collections.abc import Iterator

import numpy as np
import pandas as pd


def walk_forward(
    start: pd.Series,
    end: pd.Series,
    *,
    test_span: pd.DateOffset,
    min_train_span: pd.DateOffset,
    embargo: pd.Timedelta = pd.Timedelta(0),
) -> Iterator[tuple[np.ndarray, np.ndarray]]:
    """Yield ``(train_positions, test_positions)`` with an expanding train window.

    ``start`` and ``end`` give, for each sample, the first and last date its label
    depends on.
    """
    start = pd.to_datetime(start).reset_index(drop=True)
    end = pd.to_datetime(end).reset_index(drop=True)
    cutoff = start.min() + min_train_span
    while cutoff <= start.max():
        next_cutoff = cutoff + test_span
        test = np.flatnonzero((start >= cutoff) & (start < next_cutoff))
        train = np.flatnonzero((start < cutoff) & (end < cutoff - embargo))
        if len(train) and len(test):
            yield train, test
        cutoff = next_cutoff
