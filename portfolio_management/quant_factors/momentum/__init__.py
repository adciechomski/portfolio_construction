"""Momentum factor implementations.

Exports:
- LogMomentumStrategy: log-based, numerically stable implementation.
- ProductMomentumStrategy: direct rolling-product implementation, that may be causing some precision issues.
"""

from .log_momentum_strategy import LogMomentumStrategy
from .product_momentum_strategy import ProductMomentumStrategy

__all__ = ['LogMomentumStrategy', 'ProductMomentumStrategy']
