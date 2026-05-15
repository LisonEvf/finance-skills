---
name: strategy-development
description: Designs and implements new trading strategies. Covers signal generation, entry/exit logic, position sizing, and risk management rules. Trigger when the user wants to create, modify, or formalize a trading strategy.
---

# Strategy Development

Helps design, implement, and formalize trading strategies.

## Process

1. **Requirements gathering** — timeframe, instruments, risk tolerance, return targets
2. **Signal logic design** — entry conditions, exit conditions, filters
3. **Position sizing** — fixed fraction, Kelly criterion, volatility-based sizing
4. **Risk management** — stop-loss, take-profit, trailing stops, max position limits
5. **Implementation** — code the strategy in Python with clean structure
6. **Validation** — sanity checks, walk-forward analysis, overfitting prevention

## Strategy Template

```python
class TradingStrategy:
    def __init__(self, params):
        self.params = params

    def generate_signals(self, data: pd.DataFrame) -> pd.Series:
        """Return 1 (long), -1 (short), 0 (flat) for each bar."""
        raise NotImplementedError

    def position_size(self, capital: float, price: float, signal: int) -> int:
        """Return number of shares to trade."""
        raise NotImplementedError
```

## Key Principles

- Avoid lookahead bias — never use future data in signal calculation
- Test on out-of-sample data separate from parameter optimization
- Account for transaction costs and slippage
- Keep strategies explainable — complex models are harder to trust
