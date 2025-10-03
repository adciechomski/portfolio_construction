import pandas as pd
import numpy as np
from portfolio_management.data.data_loaders.interface import DataLoader
from portfolio_management.data.data_loaders.default_NPZ_loader import DefaultNPZLoader

class ProductMomentumStrategy:

    def __init__(self, data_loader: DataLoader = None):
        if data_loader is None:
            self.data_loader = DefaultNPZLoader()
        else:
            self.data_loader = data_loader

    def compute_momentum_from_df(self, returns_wide: pd.DataFrame, lookback: int = 250) -> pd.DataFrame:
        """Given cross-sectional panda frame, Product momentum is computed as prod(1+r) - 1 over the lookback period """
        rw = returns_wide.astype(float)
        momentum = (1 + rw).rolling(window=lookback, min_periods=lookback).apply(lambda x: np.prod(x), raw=True) - 1
        return momentum

    def compute_momentum_from_path(self, path: str = None, lookback: int = 250) -> pd.DataFrame: 
        """Given file path, Product momentum is computed as prod(1+r) - 1 over the lookback period """
        returns_wide = self.data_loader.load_pivoted_returns(path)     
        return self.compute_momentum_from_df(returns_wide, lookback)