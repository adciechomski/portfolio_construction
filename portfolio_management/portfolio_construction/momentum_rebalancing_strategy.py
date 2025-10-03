
import numpy as np
import pandas as pd

class MomentumRebalancingStrategy:
    """Month-end rebalancing strategy."""

    def build_weights(self, momentum: pd.DataFrame, top_pct: float = 0.3) -> pd.DataFrame:
        """At each month end, select top_pct assets by momentum and assign equal weights
        for every day until next rebalance. Returns a daily weights DataFrame aligned to momentum.index.
        """

        idx = momentum.index
        month_ends = idx.to_period('M').to_timestamp('M')
        weights = pd.DataFrame(0.0, index=momentum.index, columns=momentum.columns)

        rebal_dates = momentum.index[momentum.index.isin(month_ends)]
        if len(rebal_dates) == 0:
            rebal_dates = idx.groupby(month_ends).last()

        last_rebal = None
        for i, rd in enumerate(rebal_dates):
            start = rd
            end = rebal_dates[i+1] - pd.Timedelta(days=1) if i+1 < len(rebal_dates) else momentum.index[-1]
            scores = momentum.loc[rd]
            scores = scores.dropna()
            if scores.empty:
                continue
            n = max(1, int(np.floor(len(scores) * top_pct)))
            top = scores.nlargest(n).index
            w = 1.0 / len(top)
            weights.loc[start:end, top] = w

        return weights