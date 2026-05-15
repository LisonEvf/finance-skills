---
name: data-cleaning
description: Cleans and preprocesses financial time series data. Handles missing values, outliers, corporate actions (splits, dividends), date alignment, and data quality checks. Trigger when the user has messy financial data or needs to prepare data for analysis.
---

# Data Cleaning

Prepares financial time series data for analysis by handling common data quality issues.

## Capabilities

- **Missing values**: forward fill, interpolation, drop, or flag
- **Outlier detection**: z-score method, IQR method, moving average deviation
- **Corporate actions**: adjust prices for stock splits and dividends
- **Date alignment**: merge multiple series on common trading dates
- **Data quality checks**: volume anomalies, price gaps, stale data, duplicate rows

## Typical Workflow

1. Load raw data into a DataFrame
2. Check for missing values and decide on fill strategy
3. Detect and handle outliers
4. Adjust for corporate actions using adjustment factors
5. Align multiple time series on a common date index
6. Validate: check for NaNs, gaps, suspicious jumps

## Edge Cases

- Non-trading days: align to trading calendar, not calendar days
- IPO/listing dates: trim data to actual trading history
- Suspended stocks: handle periods with no trading
- Pre/after-hours data: decide whether to include or filter out
