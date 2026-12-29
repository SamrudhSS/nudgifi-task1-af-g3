"""Download and preserve adjusted daily NSE prices for Task 1."""

from pathlib import Path

import pandas as pd
import yfinance as yf


START_DATE = "2016-01-01"
END_DATE_EXCLUSIVE = "2026-01-01"
TICKERS = [
    "RELIANCE.NS",
    "ONGC.NS",
    "NTPC.NS",
    "POWERGRID.NS",
    "BPCL.NS",
    "IOC.NS",
    "GAIL.NS",
    "COALINDIA.NS",
    "^NSEI",
]

ROOT = Path(__file__).resolve().parents[1]
RAW_PATH = ROOT / "data" / "raw_prices.csv"


def download_prices() -> pd.DataFrame:
    downloaded = yf.download(
        tickers=TICKERS,
        start=START_DATE,
        end=END_DATE_EXCLUSIVE,
        auto_adjust=True,
        actions=False,
        group_by="ticker",
        progress=False,
        threads=True,
    )
    if downloaded.empty:
        raise RuntimeError("Yahoo Finance returned no price data.")

    if isinstance(downloaded.columns, pd.MultiIndex):
        close_level = next(
            (
                level
                for level in range(downloaded.columns.nlevels)
                if "Close" in downloaded.columns.get_level_values(level)
            ),
            None,
        )
        if close_level is None:
            raise RuntimeError("The download did not contain adjusted Close prices.")
        prices = downloaded.xs("Close", axis=1, level=close_level)
    elif "Close" in downloaded.columns:
        prices = downloaded.loc[:, ["Close"]].copy()
        prices.columns = TICKERS
    else:
        raise RuntimeError("The download did not contain adjusted Close prices.")

    prices.index = pd.to_datetime(prices.index, utc=True).tz_localize(None).normalize()
    prices = prices.sort_index().reindex(columns=TICKERS)
    prices = prices.loc[
        (prices.index >= pd.Timestamp(START_DATE))
        & (prices.index < pd.Timestamp(END_DATE_EXCLUSIVE))
    ]

    missing_tickers = [ticker for ticker in TICKERS if prices[ticker].isna().all()]
    if missing_tickers:
        raise RuntimeError(f"No prices were returned for: {missing_tickers}")
    if prices.index.has_duplicates:
        raise RuntimeError("The downloaded data contains duplicate dates.")

    return prices


def main() -> None:
    prices = download_prices()
    RAW_PATH.parent.mkdir(parents=True, exist_ok=True)
    prices.to_csv(RAW_PATH, index_label="Date")
    print(f"Saved uncleaned adjusted prices: {RAW_PATH.relative_to(ROOT)}")
    print(f"Date coverage: {prices.index.min().date()} through {prices.index.max().date()}")
    print(f"Rows: {len(prices)}; instruments: {len(prices.columns)}")
    print(f"Missing cells preserved for cleaning: {int(prices.isna().sum().sum())}")


if __name__ == "__main__":
    main()
