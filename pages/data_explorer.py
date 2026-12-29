"""Interactive Data Explorer across all four extracted datasets."""

import pandas as pd
import streamlit as st

from utils import GME_REVENUE_URL, TESLA_REVENUE_URL
from utils.data_loader import load_revenue_data, load_stock_data
from utils.ui import dataframe_to_csv_bytes, render_metric_card, render_source_metadata

st.markdown(
    """
    <div class="question-box">
        <div class="question-badge">Interactive Data Explorer</div>
        <h2 style="margin: 0.2rem 0 0.4rem 0;">Explore All Four Financial Datasets</h2>
        <p style="margin: 0; color: #cbd5e1;">
            Search, filter, inspect schema metadata, and export any of the four cleaned CSV datasets.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

DATASETS = {
    "Tesla Historical Stock Data (TSLA)": ("stock", "TSLA", "Tesla", "tesla_stock", "tesla_stock.csv"),
    "Tesla Quarterly Revenue Data (TSLA)": ("rev", TESLA_REVENUE_URL, "Tesla Quarterly Revenue", "Tesla", "tesla_revenue", "tesla_revenue.csv"),
    "GameStop Historical Stock Data (GME)": ("stock", "GME", "GameStop", "gme_stock", "gme_stock.csv"),
    "GameStop Quarterly Revenue Data (GME)": ("rev", GME_REVENUE_URL, "GameStop Quarterly Revenue", "GameStop", "gme_revenue", "gme_revenue.csv"),
}

selected = st.selectbox("Select Dataset", list(DATASETS.keys()))
spec = DATASETS[selected]

try:
    if spec[0] == "stock":
        df, meta = load_stock_data(spec[1], spec[2], spec[3])
        csv_filename = spec[4]
    else:
        df, meta = load_revenue_data(spec[1], spec[2], spec[3], spec[4])
        csv_filename = spec[5]
except Exception as exc:
    st.error(f"Error loading dataset: {exc}")
    st.stop()

render_source_metadata(meta)

c1, c2, c3, c4 = st.columns(4)
with c1:
    render_metric_card("Total Rows", f"{len(df):,}", "Before filtering")
with c2:
    render_metric_card("Total Columns", f"{len(df.columns)}", "Schema fields")
with c3:
    render_metric_card("Start Date", str(meta.get("start_date", "N/A")))
with c4:
    render_metric_card("End Date", str(meta.get("end_date", "N/A")))

st.write("**Column Names:**", ", ".join(f"`{col}`" for col in df.columns))

# Filtering controls
col_search, col_dates = st.columns([1, 1])
with col_search:
    search_query = st.text_input("Search across rows (e.g., year like 2021 or value)", "").strip()

filtered = df.copy()
if "Date" in filtered.columns:
    date_series = pd.to_datetime(filtered["Date"], utc=True, errors="coerce").dt.tz_localize(None).dt.date
    min_d = date_series.min()
    max_d = date_series.max()
    with col_dates:
        date_range = st.date_input("Filter by Date Range", value=(min_d, max_d), min_value=min_d, max_value=max_d)
    if isinstance(date_range, tuple) and len(date_range) == 2:
        start_d, end_d = date_range
        filtered = filtered.loc[(date_series >= start_d) & (date_series <= end_d)]

if search_query:
    mask = filtered.astype(str).apply(lambda col: col.str.contains(search_query, case=False, na=False)).any(axis=1)
    filtered = filtered.loc[mask]

st.write(f"Showing **{len(filtered):,}** of **{len(df):,}** rows:")
st.dataframe(filtered, width="stretch", height=440)

st.download_button(
    label=f"Download Filtered CSV ({csv_filename})",
    data=dataframe_to_csv_bytes(filtered),
    file_name=csv_filename,
    mime="text/csv",
)
