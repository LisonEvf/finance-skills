---
name: visualization
description: Creates financial charts and visualizations. Supports candlestick charts, equity curves, indicator overlays, correlation heatmaps, and distribution plots. Trigger when the user wants to visualize financial data or trading results.
---

# Visualization

Creates financial charts using matplotlib for static or interactive output.

## Chart Types

- **Price charts**: candlestick, OHLC, line chart, mountain/area
- **Indicator overlays**: MACD subplot, RSI panel, Bollinger Bands on price
- **Performance**: equity curve, drawdown chart, rolling returns
- **Analysis**: correlation heatmap, return distribution histogram, scatter matrix
- **Comparison**: multi-stock overlay, benchmark comparison

## Plotting Guidelines

- Use dark or light themes consistently
- Label axes with dates and values
- Add volume bars as a subplot for price charts
- Highlight buy/sell signals on the price chart
- Use annotations sparingly for key events

## Example

```python
import matplotlib.pyplot as plt
import mplfinance as mpf

mpf.plot(ohlc_data, type='candle', volume=True,
         title='AAPL Daily', style='charles')
```
