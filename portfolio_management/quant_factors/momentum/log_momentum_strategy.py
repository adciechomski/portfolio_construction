import numpy as np
import pandas as pd
from portfolio_management.data.data_loaders.interface import DataLoader
from portfolio_management.data.data_loaders.default_NPZ_loader import DefaultNPZLoader

class LogMomentumStrategy:

    def __init__(self, data_loader: DataLoader = None):
        if data_loader is None:
            self.data_loader = DefaultNPZLoader()
        else:
            self.data_loader = data_loader

    def compute_momentum_from_df(self, returns_wide: pd.DataFrame, lookback: int = 250) -> pd.DataFrame:
        """Given cross-sectional panda frame, Log momentum is computed as exp(sum(log(1+r))) - 1 over the lookback period ,"""
        log1p = np.log1p(returns_wide)
        roll = log1p.rolling(window=lookback, min_periods=lookback).sum()
        return np.expm1(roll)
    
    def compute_momentum_from_path(self, path: str = None, lookback: int = 250) -> pd.DataFrame: 
        """Given file path, Log momentum is computed as exp(sum(log(1+r))) - 1 over the lookback period """
        returns_wide = self.data_loader.load_pivoted_returns(path)
        return self.compute_momentum_from_df(returns_wide, lookback)