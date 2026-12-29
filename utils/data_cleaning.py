"""Data cleaning and validation helpers for stock and quarterly revenue datasets."""

from __future__ import annotations

import pandas as pd


def clean_stock_dataframe(df: pd.DataFrame, company_name: str) -> tuple[pd.DataFrame, dict]:
    """Validate and normalize historical stock price DataFrame extracted from yfinance."""
    if df is None or df.empty:
        raise ValueError(f"{company_name} stock DataFrame is empty.")

    cleaned = df.copy()
    if "Date" not in cleaned.columns:
        cleaned = cleaned.reset_index()

    if "Date" not in cleaned.columns or "Close" not in cleaned.columns:
        raise ValueError(f"{company_name} stock DataFrame must contain 'Date' and 'Close' columns.")

    dates = pd.to_datetime(cleaned["Date"], utc=True, errors="coerce")
    invalid_dates = int(dates.isna().sum())
    if invalid_dates > 0:
        cleaned = cleaned.loc[~dates.isna()].copy()
        dates = pd.to_datetime(cleaned["Date"], utc=True)

    duplicate_dates = int(dates.duplicated().sum())
    missing_close = int(pd.to_numeric(cleaned["Close"], errors="coerce").isna().sum())

    stats = {
        "rows": int(len(cleaned)),
        "columns": int(len(cleaned.columns)),
        "column_names": list(cleaned.columns),
        "start_date": dates.min().strftime("%Y-%m-%d"),
        "end_date": dates.max().strftime("%Y-%m-%d"),
        "duplicate_dates": duplicate_dates,
        "missing_close": missing_close,
        "invalid_dates_removed": invalid_dates,
    }
    return cleaned, stats


def clean_revenue_dataframe(df: pd.DataFrame, company_name: str) -> tuple[pd.DataFrame, dict]:
    """Clean scraped quarterly revenue data by removing $, commas, and invalid/missing rows."""
    if df is None or df.empty:
        raise ValueError(f"Raw {company_name} revenue DataFrame is empty.")

    raw_rows = int(len(df))
    cleaned = df.copy()

    cleaned["Revenue"] = (
        cleaned["Revenue"]
        .astype(str)
        .str.replace(r"[\$,]", "", regex=True)
        .str.strip()
    )
    cleaned["Revenue"] = pd.to_numeric(cleaned["Revenue"], errors="coerce")
    cleaned["Date"] = pd.to_datetime(cleaned["Date"], errors="coerce")

    missing_or_invalid = int(cleaned["Date"].isna().sum() + cleaned["Revenue"].isna().sum())
    cleaned = cleaned.dropna(subset=["Date", "Revenue"]).drop_duplicates(subset=["Date"]).reset_index(drop=True)

    if cleaned.empty:
        raise ValueError(f"Cleaned {company_name} revenue DataFrame is empty after removing invalid rows.")

    cleaned["Date"] = cleaned["Date"].dt.strftime("%Y-%m-%d")

    stats = {
        "raw_rows": raw_rows,
        "rows": int(len(cleaned)),
        "columns": int(len(cleaned.columns)),
        "column_names": list(cleaned.columns),
        "dropped_rows": raw_rows - int(len(cleaned)),
        "missing_or_invalid_cells": missing_or_invalid,
        "start_date": str(cleaned["Date"].min()),
        "end_date": str(cleaned["Date"].max()),
        "revenue_dtype": str(cleaned["Revenue"].dtype),
        "unit": "Millions of US Dollars ($M)",
    }
    return cleaned, stats
