"""Data loading, live extraction, and verified-cache fallback management."""

from __future__ import annotations

import json
import warnings
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import yfinance as yf

from utils import (
    DATA_DIR,
    DATASET_FILES,
    GME_REVENUE_URL,
    METADATA_PATH,
    TESLA_REVENUE_URL,
)
from utils.data_cleaning import clean_revenue_dataframe, clean_stock_dataframe
from utils.scraping import scrape_quarterly_revenue

warnings.filterwarnings("ignore", category=pd.errors.Pandas4Warning)


def _read_metadata() -> dict:
    if METADATA_PATH.exists():
        try:
            return json.loads(METADATA_PATH.read_text(encoding="utf-8"))
        except Exception:
            return {}
    return {}


def _write_metadata(key: str, meta: dict) -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    all_meta = _read_metadata()
    all_meta[key] = meta
    METADATA_PATH.write_text(json.dumps(all_meta, indent=2), encoding="utf-8")


def _file_mtime_utc(path: Path) -> str:
    ts = datetime.fromtimestamp(path.stat().st_mtime, tz=timezone.utc)
    return ts.strftime("%Y-%m-%d %H:%M:%S UTC")


def load_stock_data(
    ticker_symbol: str,
    company_name: str,
    dataset_key: str,
    force_refresh: bool = False,
) -> tuple[pd.DataFrame, dict]:
    """Load stock data from verified CSV cache or fetch fresh history from yfinance."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    csv_path = DATASET_FILES[dataset_key]
    stored_meta = _read_metadata().get(dataset_key, {})

    if csv_path.exists() and not force_refresh:
        df = pd.read_csv(csv_path)
        cleaned_df, stats = clean_stock_dataframe(df, company_name)
        meta = {
            **stats,
            **stored_meta,
            "source": f"Yahoo Finance API (yfinance) — Ticker '{ticker_symbol}'",
            "retrieved_at": stored_meta.get("retrieved_at", _file_mtime_utc(csv_path)),
            "is_cached": True,
            "csv_path": str(csv_path),
        }
        return cleaned_df, meta

    try:
        ticker = yf.Ticker(ticker_symbol)
        raw_df = ticker.history(period="max")
        raw_df.reset_index(inplace=True)
        cleaned_df, stats = clean_stock_dataframe(raw_df, company_name)
        cleaned_df.to_csv(csv_path, index=False)
        meta = {
            **stats,
            "source": f"Yahoo Finance API (yfinance) — Ticker '{ticker_symbol}'",
            "retrieved_at": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
            "is_cached": False,
            "csv_path": str(csv_path),
        }
        _write_metadata(dataset_key, meta)
        return cleaned_df, meta
    except Exception as exc:
        if csv_path.exists():
            df = pd.read_csv(csv_path)
            cleaned_df, stats = clean_stock_dataframe(df, company_name)
            meta = {
                **stats,
                **stored_meta,
                "source": f"Yahoo Finance API (yfinance) — Ticker '{ticker_symbol}'",
                "retrieved_at": stored_meta.get("retrieved_at", _file_mtime_utc(csv_path)),
                "is_cached": True,
                "fallback_notice": f"Live refresh failed ({exc}); displaying verified cached CSV.",
                "csv_path": str(csv_path),
            }
            return cleaned_df, meta
        raise RuntimeError(f"Failed to load {company_name} stock data and no verified cache exists: {exc}") from exc


def load_revenue_data(
    url: str,
    table_keyword: str,
    company_name: str,
    dataset_key: str,
    force_refresh: bool = False,
) -> tuple[pd.DataFrame, dict]:
    """Load quarterly revenue from verified CSV cache or scrape live via BeautifulSoup."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    csv_path = DATASET_FILES[dataset_key]
    stored_meta = _read_metadata().get(dataset_key, {})

    if csv_path.exists() and not force_refresh:
        df = pd.read_csv(csv_path)
        cleaned_df, stats = clean_revenue_dataframe(df, company_name)
        meta = {
            **stats,
            **stored_meta,
            "source": stored_meta.get("source", f"Web Scraping (BeautifulSoup) — {url}"),
            "source_url": url,
            "source_note": stored_meta.get(
                "source_note",
                "Direct automated requests to macrotrends.net return HTTP 403 Forbidden; "
                "using the official Coursera IBM Data Science archived HTML table.",
            ),
            "retrieved_at": stored_meta.get("retrieved_at", _file_mtime_utc(csv_path)),
            "is_cached": True,
            "csv_path": str(csv_path),
        }
        return cleaned_df, meta

    try:
        cleaned_df, meta = scrape_quarterly_revenue(url, table_keyword, company_name)
        cleaned_df.to_csv(csv_path, index=False)
        meta["csv_path"] = str(csv_path)
        _write_metadata(dataset_key, meta)
        return cleaned_df, meta
    except Exception as exc:
        if csv_path.exists():
            df = pd.read_csv(csv_path)
            cleaned_df, stats = clean_revenue_dataframe(df, company_name)
            meta = {
                **stats,
                **stored_meta,
                "source": stored_meta.get("source", f"Web Scraping (BeautifulSoup) — {url}"),
                "source_url": url,
                "retrieved_at": stored_meta.get("retrieved_at", _file_mtime_utc(csv_path)),
                "is_cached": True,
                "fallback_notice": f"Live scrape failed ({exc}); displaying verified cached CSV.",
                "csv_path": str(csv_path),
            }
            return cleaned_df, meta
        raise RuntimeError(f"Failed to scrape {company_name} revenue data and no verified cache exists: {exc}") from exc


def load_all_datasets(force_refresh: bool = False) -> dict:
    """Convenience loader for all four datasets."""
    tsla_stock, tsla_stock_meta = load_stock_data("TSLA", "Tesla", "tesla_stock", force_refresh)
    tsla_rev, tsla_rev_meta = load_revenue_data(
        TESLA_REVENUE_URL, "Tesla Quarterly Revenue", "Tesla", "tesla_revenue", force_refresh
    )
    gme_stock, gme_stock_meta = load_stock_data("GME", "GameStop", "gme_stock", force_refresh)
    gme_rev, gme_rev_meta = load_revenue_data(
        GME_REVENUE_URL, "GameStop Quarterly Revenue", "GameStop", "gme_revenue", force_refresh
    )
    return {
        "tesla_stock": (tsla_stock, tsla_stock_meta),
        "tesla_revenue": (tsla_rev, tsla_rev_meta),
        "gme_stock": (gme_stock, gme_stock_meta),
        "gme_revenue": (gme_rev, gme_rev_meta),
    }
