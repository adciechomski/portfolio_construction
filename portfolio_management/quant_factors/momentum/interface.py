from typing import Protocol
import pandas as pd

class MomentumStrategy(Protocol):
    def compute_momentum_from_df(self, returns_wide: pd.DataFrame, lookback: int = 250) -> pd.DataFrame:
        ...

    def compute_momentum_from_path(self, path: str = None, lookback: int = 250) -> pd.DataFrame:
        ...