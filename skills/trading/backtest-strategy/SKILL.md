---
name: backtest-strategy
description: Runs backtests on trading strategies using historical market data. Calculates performance metrics including Sharpe ratio, maximum drawdown, win rate, total return, and generates equity curves. Trigger when the user requests backtesting, strategy simulation, or performance evaluation.
---

# Backtest Strategy

Runs backtests on trading strategies and provides performance analysis.

## Capabilities

- Backtest with historical K-line data at any interval
- Support for long/short, multi-stock portfolios
- Performance metrics: Sharpe ratio, max drawdown, win rate, total return, CAGR
- Equity curve generation
- Configurable parameters: initial capital, commission rate, slippage, position sizing

## Architecture

A backtest typically involves:
1. **DataLoader** — fetches historical data for the target instruments
2. **Strategy** — generates buy/sell signals based on defined rules
3. **Portfolio** — tracks positions, P&L, cash balance, and risk exposure
4. **Metrics** — computes performance statistics after the simulation
5. **Report** — visualizes results with charts and tables

## Key Checks

- Ensure no lookahead bias (future data must not leak into signal generation)
- Use out-of-sample periods for validation
- Account for transaction costs (commission + slippage)
- Handle corporate actions (splits, dividends) in price data
