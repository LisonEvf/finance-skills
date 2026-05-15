---
name: report-generation
description: Generates structured trading performance reports. Includes performance metrics summary, equity curve, trade-by-trade log, monthly returns heatmap, and comparative benchmark analysis. Trigger when the user wants a summary or report of trading results.
---

# Report Generation

Generates comprehensive trading performance reports.

## Report Sections

1. **Executive Summary** — total return, Sharpe ratio, max drawdown, win rate
2. **Equity Curve** — portfolio value over time with annotations for key events
3. **Trade Log** — each trade with entry/exit dates, prices, P&L, holding period
4. **Monthly Returns** — calendar heatmap showing return by month
5. **Drawdown Analysis** — top-5 drawdowns with peak, trough, recovery, duration
6. **Benchmark Comparison** — vs. market index for the same period

## Output Formats

- **Console summary**: quick text summary with key metrics
- **CSV tables**: trade log and monthly returns for spreadsheet use
- **HTML report**: self-contained document with charts and tables
- **Markdown**: for README or documentation integration

## Trade Log Schema

```
trade_id, symbol, entry_date, exit_date, entry_price, exit_price,
direction, quantity, pnl, pnl_pct, holding_days, exit_reason
```
