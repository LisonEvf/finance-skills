---
name: portfolio-risk
description: Analyzes portfolio risk and performance metrics. Computes Value at Risk (VaR), Sharpe ratio, Sortino ratio, beta, correlation matrices, drawdown analysis, and position sizing recommendations. Trigger when the user requests risk analysis, portfolio optimization, or performance attribution.
---

# Portfolio Risk

Analyzes portfolio risk and recommends position sizing and diversification.

## Risk Metrics

- **VaR (Value at Risk)**: historical simulation, parametric, Monte Carlo methods
- **CVaR (Expected Shortfall)**: average loss beyond VaR threshold
- **Maximum Drawdown**: peak-to-trough decline with recovery analysis
- **Volatility**: annualized standard deviation of returns

## Performance Metrics

- **Sharpe Ratio**: excess return per unit of volatility
- **Sortino Ratio**: like Sharpe but only penalizes downside volatility
- **Calmar Ratio**: annual return / max drawdown
- **Information Ratio**: active return / tracking error

## Portfolio Analysis

- **Correlation matrix**: pairwise correlations between holdings
- **Beta**: sensitivity to market benchmark
- **Position concentration**: Herfindahl index, top-N weight analysis
- **Risk parity**: equal risk contribution weights

## Position Sizing

- **Fixed fraction**: risk fixed % of capital per trade
- **Kelly criterion**: optimal bet size based on win rate and payoff ratio
- **Volatility targeting**: size inversely proportional to recent volatility
