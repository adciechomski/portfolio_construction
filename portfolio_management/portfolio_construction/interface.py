from typing import Protocol
import pandas as pd

class RebalancingStrategy(Protocol):
    def build_weights(self, momentum: pd.DataFrame, top_pct: float = 0.3) -> pd.DataFrame:
        ...
