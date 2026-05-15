---
name: technical-analysis
description: Computes technical indicators for stock data including MACD, RSI, moving averages, Bollinger Bands, ATR, and volume analysis. Generates trading signals based on indicator conditions. Trigger when the user requests technical indicators, chart patterns, or signal calculations.
---

# Technical Analysis

Computes and interprets technical indicators for financial time series data.

## Supported Indicators

- **Trend**: SMA, EMA, WMA, MACD, Parabolic SAR, ADX
- **Momentum**: RSI, Stochastic Oscillator, Williams %R, ROC, CCI
- **Volatility**: Bollinger Bands, ATR, Keltner Channels, Standard Deviation
- **Volume**: OBV, Volume Profile, Money Flow Index, VWAP
- **Patterns**: Doji, Hammer, Engulfing, Morning/Evening Star (basic candlestick patterns)

## Typical Workflow

1. Fetch K-line data for the target stock
2. Compute the requested indicator(s) on the price series
3. Generate signals: crossover events, overbought/oversold thresholds, divergence detection
4. Return results with brief interpretation

## Usage

```python
import pandas as pd
import numpy as np

def compute_macd(close: pd.Series, fast=12, slow=26, signal=9):
    ema_fast = close.ewm(span=fast).mean()
    ema_slow = close.ewm(span=slow).mean()
    macd_line = ema_fast - ema_slow
    signal_line = macd_line.ewm(span=signal).mean()
    histogram = macd_line - signal_line
    return macd_line, signal_line, histogram
```
