import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression

from quant_lab.ml import walk_forward_scores


def test_changing_the_future_does_not_change_past_scores():
    rng = np.random.default_rng(0)
    index = pd.bdate_range("2012-01-01", periods=1500)
    close = pd.DataFrame(
        100 * np.exp(rng.normal(0, 0.01, (1500, 4)).cumsum(axis=0)), index=index, columns=list("ABCD")
    )
    cut = index[1200]
    altered = close.copy()
    later = index > cut
    altered.loc[later] *= rng.uniform(0.5, 2.0, (later.sum(), 4))

    before = walk_forward_scores(close, close, LogisticRegression)
    after = walk_forward_scores(altered, altered, LogisticRegression)
    pd.testing.assert_frame_equal(before.loc[:cut], after.loc[:cut])
    assert before.loc[:cut].notna().any().any()
