---
name: market-data
description: Fetches and processes real-time and historical stock market data from TDX protocol servers. Provides K-line data at multiple intervals, real-time quotes, and market overviews. Trigger when the user requests stock prices, market data, or financial instrument data.
---

# Market Data

Fetches stock market data from TDX (通达信) protocol servers.

## Capabilities

- **Real-time quotes**: current price, bid/ask, volume, turnover
- **K-line (OHLCV) data**: 1min, 5min, 15min, 30min, 60min, daily, weekly, monthly
- **Market categories**: Shanghai A, Shenzhen A, Growth Enterprise, Beijing A; futures, options, HK stocks
- **Market overview**: sector/industry board data, top gainers/losers

## Dependencies

Requires a TDX protocol client (e.g., `pytdx2` `QuotationClient`). The user's project at `tradinglearn/pytdx2` contains a working implementation.

## Usage Pattern

```python
from pytdx2.quotation.client import QuotationClient
client = QuotationClient()
client.connect().login()
klines = client.get_KLine_data(MARKET.SZ, "000001", PERIOD.DAY)
# Returns list of dicts: {date, open, high, low, close, volume, amount}
client.disconnect()
```

## Notes

- Price data is in original TDX format (divide by 100 for RMB)
- Always call `client.disconnect()` when done
- Respect server rate limits — avoid rapid repeated queries
