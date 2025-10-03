import matplotlib.pyplot as plt
from portfolio_management.data.data_loaders.default_NPZ_loader import DefaultNPZLoader
from portfolio_management.data.data_loaders.smart_NPZ_loader import SmartNPZLoader
from portfolio_management.portfolio_analytics.portfolio_return_evaluation import PortfolioReturnEvaluator
from portfolio_management.portfolio_construction.momentum_rebalancing_strategy import MomentumRebalancingStrategy
from portfolio_management.quant_factors.momentum.product_momentum_strategy import ProductMomentumStrategy
from portfolio_management.quant_factors.momentum.log_momentum_strategy import LogMomentumStrategy


def research_process(data_source_path: str = 'returns.npz', loader: str = 'default', fill_na: bool = True) -> None:

    # Chooseing data loader
    if loader == 'smart':
        data_loader = SmartNPZLoader(fill_nan_returns=fill_na)
    else:
        data_loader = DefaultNPZLoader(fill_nan_returns=fill_na)

    returns_wide_per_asset_df = data_loader.load_pivoted_returns(data_source_path)

    momentum_strategy1 = LogMomentumStrategy(data_loader=None)
    momentum_strategy2 = ProductMomentumStrategy(data_loader=data_loader)

    momentum1 = momentum_strategy1.compute_momentum_from_path(data_source_path, lookback=250)
    momentum2 = momentum_strategy2.compute_momentum_from_df(returns_wide_per_asset_df, lookback=250)
    # assert momentum1.equals(momentum2), "Momentum results differ between path and DataFrame input due to floating point precision issues"

    portfolio_construction_strategy = MomentumRebalancingStrategy()
    portfolio_solution = portfolio_construction_strategy.build_weights(momentum1, top_pct=0.3)

    portfolio_performance = PortfolioReturnEvaluator()

    #here we can choose to load returns from path or use preloaded returns DataFrame    portfolio_returns = portfolio_performance.analyze_portfolio_returns_from_path(portfolio_solution, data_source_path)
    portfolio_returns = portfolio_performance.analyze_portfolio_returns_from_df(portfolio_solution, returns_wide_per_asset_df)
    cumulative_return = (1 + portfolio_returns).cumprod()

    out = 'cumulative_return.png'
    plt.figure(figsize=(9, 5))
    plt.plot(cumulative_return.index, cumulative_return.values, label='Momentum Top30%')
    plt.ylabel('Cumulative Return')
    plt.xlabel('Date')
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(out)
    print(f'saved cumulative return plot to {out}')


if __name__ == '__main__':
    research_process('returns.npz', "degault", fill_na=True)