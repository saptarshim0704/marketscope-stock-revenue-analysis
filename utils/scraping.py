"""Web scraping helpers using requests and BeautifulSoup for quarterly revenue tables."""

from __future__ import annotations

from datetime import datetime, timezone

import pandas as pd
import requests
from bs4 import BeautifulSoup

from utils.data_cleaning import clean_revenue_dataframe

DEFAULT_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    )
}


def scrape_quarterly_revenue(url: str, table_keyword: str, company_name: str) -> tuple[pd.DataFrame, dict]:
    """Fetch HTML page, verify HTTP 200, extract quarterly revenue table, and clean records."""
    try:
        response = requests.get(url, headers=DEFAULT_HEADERS, timeout=20)
        status_code = response.status_code
        response.raise_for_status()
    except requests.RequestException as exc:
        raise RuntimeError(f"Network/HTTP error retrieving {company_name} revenue from {url}: {exc}") from exc

    soup = BeautifulSoup(response.text, "lxml")

    target_table = None
    for table in soup.find_all("table"):
        header_cell = table.find("th")
        if header_cell and table_keyword.lower() in header_cell.get_text(strip=True).lower():
            target_table = table
            break

    if target_table is None:
        raise ValueError(f"Could not locate table matching '{table_keyword}' in {url}.")

    tbody = target_table.find("tbody") or target_table
    records = []
    for row in tbody.find_all("tr"):
        cols = [cell.get_text(strip=True) for cell in row.find_all("td")]
        if len(cols) >= 2:
            records.append({"Date": cols[0], "Revenue": cols[1]})

    raw_df = pd.DataFrame(records, columns=["Date", "Revenue"])
    cleaned_df, stats = clean_revenue_dataframe(raw_df, company_name)

    meta = {
        **stats,
        "source": f"Web Scraping (BeautifulSoup) — {url}",
        "source_url": url,
        "source_note": (
            "Direct automated requests to macrotrends.net return HTTP 403 Forbidden; "
            "using the official Coursera IBM Data Science archived HTML table mirroring Macrotrends data."
        ),
        "http_status": status_code,
        "retrieved_at": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
        "is_cached": False,
    }
    return cleaned_df, meta
