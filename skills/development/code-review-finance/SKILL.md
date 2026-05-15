---
name: code-review-finance
description: Reviews code with awareness of financial domain pitfalls: lookahead bias, data leakage, proper decimal handling, survivorship bias, overfitting, and correct backtesting methodology. Trigger when the user requests code review of trading or financial code.
---

# Code Review (Finance-Aware)

Reviews code for financial-domain-specific correctness issues beyond general code quality.

## What to Check

- **Lookahead bias**: verify that no future data is used in signal calculation at any bar
- **Data leakage**: ensure train/test separation has no information spillover across time
- **Decimal handling**: financial calculations should use `Decimal` or careful float handling, especially for prices and P&L
- **Survivorship bias**: delisted stocks must be included in historical universes
- **Overfitting**: parameter count vs. data point ratio, out-of-sample testing methodology
- **Transaction costs**: commissions, slippage, and market impact must be modeled
- **Bid/ask spread**: realistic execution prices, not mid-price
- **Dividend handling**: total return should include dividends, not just price changes

## Review Process

1. Read the strategy logic and understand the core idea
2. Trace the data flow from raw prices to final signals
3. Check for temporal integrity — no peeking at future data
4. Verify metric calculations against standard formulas
5. Assess overfitting risk from parameter count and search space
6. Report findings with severity: critical / warning / suggestion
