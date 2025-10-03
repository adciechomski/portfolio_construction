
import pandas as pd
from portfolio_management.data.data_loaders.interface import DataLoader
from portfolio_management.data.data_loaders.default_NPZ_loader import DefaultNPZLoader

class PortfolioReturnEvaluator:
    def __init__(self, data_loader: DataLoader = None):
        if data_loader is None:
            self.data_loader = DefaultNPZLoader()
        else:
            self.data_loader = data_loader

    def analyze_portfolio_returns_from_df(self, portfolio_weights: pd.DataFrame, returns_wide: pd.DataFrame) -> pd.Series:
        """Given daily weights and daily returns, method calculates portfolio daily returns."""

        w = portfolio_weights.reindex_like(returns_wide).fillna(0.0)
        r = returns_wide.reindex_like(w).fillna(0.0)
        portfolio_returns = (w * r).sum(axis=1)
        return portfolio_returns
    
    def analyze_portfolio_returns_from_path(self, portfolio_weights: pd.DataFrame, returns_path: str) -> pd.Series:
        
        returns_wide = self.data_loader.load_pivoted_returns(returns_path)
        return self.analyze_portfolio_returns_from_df(portfolio_weights, returns_wide)