# Data Cleaning Log

## 1. Dataset Information

| Property | Details |
|---|---|
| Source file | data/raw_prices.csv |
| Output file | data/cleaned_prices.csv |
| Data source | Yahoo Finance |
| Price type | Adjusted closing prices |
| Original rows | 2470 |
| Final rows | 2464 |
| Original columns | 9 |
| Final columns | 9 |
| Date range | 2016-01-04 to 2025-12-31 |

## 2. Initial Data Inspection

| Check | Result |
|---|---:|
| Missing cells | 6 |
| Duplicate dates | 0 |
| Duplicate columns | 0 |
| Duplicate rows | 0 |
| Non-positive prices | 0 |

All six missing cells were found in the Nifty 50 (`^NSEI`) column.

## 3. Missing-Value Treatment

The dataset was aligned to dates with valid Nifty 50 observations.

No forward-filling, backward-filling, or artificial price estimation was performed.

| Excluded date | Instrument with missing value | Reason | Action |
|---|---|---|---|
| 2016-01-01 | ^NSEI | Missing benchmark value | Exclude entire date from common index |
| 2016-08-12 | ^NSEI | Missing benchmark value | Exclude entire date from common index |
| 2018-01-01 | ^NSEI | Missing benchmark value | Exclude entire date from common index |
| 2019-01-01 | ^NSEI | Missing benchmark value | Exclude entire date from common index |
| 2019-10-27 | ^NSEI | Missing benchmark value | Exclude entire date from common index |
| 2020-11-14 | ^NSEI | Missing benchmark value | Exclude entire date from common index |

Six complete date rows were excluded from the common dataset. This also excluded 48 otherwise valid energy-stock observations on those dates.

Total rows removed: 6.

## 4. Unusual Price Movement Investigation

| Property | Result |
|---|---|
| Screening threshold | ±10% daily price change |
| Flagged observations | 42 |
| Observations deleted | 0 |
| Observations adjusted | 0 |

The flagged movements were retained because large price changes alone do not establish data corruption.

Notable periods included October 2018, March 2020, and June 2024. These movements were consistent with broader market volatility and were not automatically treated as errors.

The screening results are investigation flags, not confirmed data errors.

## 5. Duplicate and Invalid Value Treatment

| Issue | Initial findings | Action |
|---|---:|---|
| Duplicate dates | 0 | No action required |
| Duplicate columns | 0 | No action required |
| Completely duplicated rows | 0 | No action required |
| Zero or negative prices | 0 | No action required |

No duplicate or invalid price observations required removal or replacement.

## 6. Final Validation

The following assertions passed:

- Exactly nine expected instrument columns are present.
- Date index is unique.
- Date index is sorted in ascending order.
- No missing values remain.
- All prices are strictly positive.
- All instruments share the same date index.
- No duplicate columns exist.
- Dates match valid Nifty 50 observations.
- Exactly six rows were excluded.

## 7. Final Row Count Summary

| Description | Rows |
|---|---:|
| Original dataset | 2470 |
| Excluded dates | 6 |
| Final cleaned dataset | 2464 |

## 8. Data Integrity

The original `data/raw_prices.csv` was used as read-only input and was not modified.

The cleaned dataset was saved separately as `data/cleaned_prices.csv`.

All cleaning decisions were performed using reproducible Python code in `notebooks/02_clean.ipynb`.
