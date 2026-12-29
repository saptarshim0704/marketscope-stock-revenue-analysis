"""Project Overview & About MarketScope."""

import streamlit as st

st.markdown(
    '<div class="question-box">'
    '<div class="question-badge">Project Overview</div>'
    '<h2 style="margin:0.2rem 0 0.4rem 0;">MarketScope — Stock &amp; Revenue Analytics Platform</h2>'
    '<p style="margin:0;color:#CBD5E1;">'
    '<em>"Explore Stocks. Analyze Revenue. Understand the Market."</em> — Technical overview, data methodology, and Coursera assignment details.'
    '</p></div>',
    unsafe_allow_html=True,
)

col1, col2 = st.columns(2)

with col1:
    st.subheader("Project Introduction & Objectives")
    st.markdown(
        """
        **MarketScope** is a financial analytics web platform and reproducible Jupyter Notebook project built for Coursera's
        **Analyzing Historical Stock/Revenue Data and Building a Dashboard** hands-on lab.
        Its core objectives are to:
        - Extract live historical stock market data using Python APIs (`yfinance`).
        - Collect corporate quarterly revenue data from HTML web tables using `requests` and `BeautifulSoup`.
        - Clean, validate, and structure financial time-series data in `pandas`.
        - Visualize stock performance alongside underlying revenue growth using interactive `Plotly` dashboards.
        - Provide a verified, executed Jupyter Notebook (`Stock_Revenue_Analysis.ipynb`) ready for Coursera submission.
        """
    )

    st.subheader("Why Tesla & GameStop Were Selected")
    st.markdown(
        """
        - **Tesla (`TSLA`):** Represents a high-growth automotive and clean-energy company whose long-term share price appreciation closely tracked multi-year revenue expansion.
        - **GameStop (`GME`):** Represents a specialty retailer whose dramatic 2021 stock price surge diverged sharply from its seasonal quarterly revenue cycle — providing an insightful contrast between market momentum and fundamentals.
        """
    )

with col2:
    st.subheader("Data Sources & Integrity")
    st.markdown(
        """
        - **Stock Prices:** Extracted directly from Yahoo Finance via `yfinance` (`period="max"`), covering daily `Open`, `High`, `Low`, `Close`, `Volume`, `Dividends`, and `Stock Splits`.
        - **Quarterly Revenue ($US Millions):** Direct requests to `macrotrends.net` return HTTP `403 Forbidden` due to automated bot protection. To preserve the authentic web-scraping workflow without fabricating data, revenue tables are scraped from the official Coursera IBM Data Science HTML archive (`revenue.htm` and `stock.html`).
        - **Caching & Transparency:** Verified datasets are saved in `data/` with UTC retrieval timestamps stored in `data/metadata.json`.
        """
    )

    st.subheader("Python Libraries Used")
    st.markdown(
        """
        - **Streamlit** — Multi-page dark-navy MarketScope web interface and CSV/notebook downloads
        - **yfinance** — Yahoo Finance historical stock retrieval
        - **Requests & BeautifulSoup (`lxml`)** — HTTP fetching and HTML table parsing
        - **Pandas** — Currency cleaning, numeric conversion, date normalization, validation
        - **Plotly** — Interactive dashboards (`make_graph` and previews)
        - **Jupyter / nbformat / nbconvert** — Reproducible executed `.ipynb` notebook
        """
    )

st.subheader("Data Cleaning & Dashboard Methodology")
st.markdown(
    """
    1. **Stock Data Cleaning:** Resets the `DatetimeIndex` to a `Date` column, normalizes timezone offsets when plotting, checks for duplicate dates and missing `Close` prices, and stores clean CSVs.
    2. **Revenue Data Cleaning:** Strips `$` and `,` characters using regex, converts strings to numeric values (`pd.to_numeric`), parses `Date`, and drops empty or malformed rows (for example, Tesla's missing `2009-12-31` entry).
    3. **Dashboard Methodology:** The `make_graph(stock_data, revenue_data, stock)` function validates non-empty inputs, sorts both time series chronologically, and renders synchronized vertical subplots with interactive timeframe selectors and unified hover tooltips.
    """
)

st.subheader("Project Limitations")
st.markdown(
    """
    - **Archived Revenue Coverage:** Because `macrotrends.net` blocks automated scraping (`403 Forbidden`), the scraped Coursera HTML tables cover quarterly revenue through `2022-09-30` for Tesla and `2020-04-30` for GameStop, while `yfinance` stock data extends to the latest trading day.
    - **Currency & Units:** Revenue values are reported in **Millions of US Dollars ($M)**, whereas stock prices are daily **US Dollars ($)** per share.
    - **Educational Disclaimer:** MarketScope is an educational Python financial data analysis project and does not provide financial or investment advice.
    """
)
