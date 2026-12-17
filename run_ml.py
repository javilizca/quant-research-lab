"""Do machine-learning models rank these assets better than a simple rule or chance?

    python run_ml.py
"""

from __future__ import annotations

import numpy as np
import pandas as pd
from run_example import load, table
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression

from quant_lab import ml, strategy
from quant_lab.engine import run_backtest
from quant_lab.metrics import summary
from quant_lab.signals import information_profile

HORIZON = 21
TOP = 3
RANDOM_PORTFOLIOS = 200
# Fixed before running, not tuned.
MODELS = {
    "Logistic regression": lambda: LogisticRegression(),
    "Gradient boosting": lambda: HistGradientBoostingClassifier(
        max_depth=3, learning_rate=0.05, max_iter=100, min_samples_leaf=500, random_state=0
    ),
}


def main() -> None:
    _, close, open_, dollar_volume, universe, costs = load()
    scores = {name: ml.walk_forward_scores(close, open_, make) for name, make in MODELS.items()}
    scores["Momentum rule"] = close.shift(21) / close.shift(252) - 1

    # All three are judged on the same dates: those where every model has a prediction.
    common = universe.all(axis=1)
    for score in scores.values():
        common &= score.notna().all(axis=1)
    first = common.idxmax()

    print(f"Top {TOP} against all assets over {HORIZON} days, from {first:%Y-%m-%d}")
    for name, score in scores.items():
        r = information_profile(score.where(common, axis=0), open_, HORIZON, top=TOP)
        print(
            f"  {name:20s} excess {r['excess_bps']:6.1f} bps  "
            f"random 90 % [{r['control_low_bps']:.1f}, {r['control_high_bps']:.1f}]  "
            f"p {r['p_random']:.2f}  n {r['observations']}"
        )

    month_ends = strategy.month_ends(close.index)
    dates = month_ends[common.loc[month_ends]]
    weights = {}
    for name, score in scores.items():
        ranks = score.loc[dates].rank(axis=1, ascending=False, method="first")
        weights[name] = (ranks <= TOP).astype(float) / TOP
    weights["Equal weight"] = strategy.equal_weights(close, universe).loc[dates]


    def backtest(w):
        return run_backtest(
            open_.loc[dates[0] :],
            close.loc[dates[0] :],
            w,
            costs,
            dollar_volume=dollar_volume.loc[dates[0] :],
            membership=universe.loc[dates[0] :],
        )

    results = {name: backtest(w) for name, w in weights.items()}
    print(f"\nMonthly portfolios after costs, {dates[0]:%Y-%m-%d} to {close.index[-1]:%Y-%m-%d}")
    print(table(results).to_string())

    # The same portfolio with the three assets drawn at random each month.
    rng = np.random.default_rng(0)
    rows = []
    for _ in range(RANDOM_PORTFOLIOS):
        score = pd.DataFrame(rng.random((len(dates), close.shape[1])), dates, close.columns)
        drawn = (score.rank(axis=1, ascending=False, method="first") <= TOP).astype(float) / TOP
        r = backtest(drawn)
        rows.append({**summary(r.equity), "Orders/year": r.trades / (len(r.equity) / 252)})
    random = pd.DataFrame(rows)
    print(f"\nRandom picks, median of {RANDOM_PORTFOLIOS}")
    print(random.median().round(3).to_string())
    for name in weights:
        share = (random["Sharpe"] >= summary(results[name].equity)["Sharpe"]).mean()
        print(f"  share of random portfolios with a Sharpe as high as {name}: {share:.2f}")


if __name__ == "__main__":
    main()
