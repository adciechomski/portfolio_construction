from typing import Protocol
import pandas as pd

class PortfolioEvaluator(Protocol):
    def analyze_portfolio_returns_from_df(self, portfolio_weights: pd.DataFrame, returns_wide: pd.DataFrame) -> pd.Series:
        ...
    
    def analyze_portfolio_returns_from_path(self, portfolio_weights: pd.DataFrame, returns_path: str) -> pd.Series:
        ...