from typing import Protocol
import pandas as pd

class DataLoader(Protocol):
    def load_returns(self, npz_path: str) -> pd.DataFrame:
        ...

    def load_pivoted_returns(self, long_df: pd.DataFrame) -> pd.DataFrame:
        ...
