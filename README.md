# MarketScope — Stock & Revenue Analytics Platform

*"Explore Stocks. Analyze Revenue. Understand the Market."*

## Project Description
**MarketScope** is a complete, interactive **Streamlit** financial analytics platform and executable **Jupyter Notebook** built for the Coursera **Python Project for Data Science** hands-on lab: *"Analyzing Historical Stock/Revenue Data and Building a Dashboard"*. It analyzes **Tesla (`TSLA`)** and **GameStop (`GME`)** and preserves all seven original Coursera assignment questions, full Python solutions, live/validated datasets, interactive Plotly dashboards, CSV downloads, and verified screenshots.

## Objectives
- Extract historical daily stock prices for Tesla (`TSLA`) and GameStop (`GME`) using `yfinance`.
- Scrape historical quarterly revenue data from HTML web tables using `requests` and `BeautifulSoup`.
- Clean financial strings (`$`, `,`), convert numeric types, and handle missing or invalid rows using `pandas`.
- Build interactive two-panel stock and revenue dashboards using `Plotly` (`make_graph`).
- Deliver the MarketScope web platform alongside a verified, executed `.ipynb` notebook for Coursera submission.

## Technology Stack
- **Python 3.14**
- **Streamlit** — Multi-page MarketScope web application (`#101B2D` dark navy & `#19B5A5` teal theme)
- **Pandas** — Data cleaning, validation, filtering, and CSV export
- **yfinance** — Yahoo Finance historical stock data API
- **Requests & BeautifulSoup (`lxml`)** — HTML fetching and web scraping
- **Plotly** — Interactive stock and revenue dashboards
- **Jupyter Notebook (`nbformat`, `ipykernel`, `nbconvert`)** — Reproducible executed `.ipynb` deliverable

## Project Structure

```text
mini project cors/
├── app.py                         # MarketScope main app, homepage, header & sidebar navigation
├── requirements.txt               # Pinned Python dependencies
├── README.md                      # MarketScope documentation and setup guide
├── Stock_Revenue_Analysis.ipynb   # Executed Coursera Jupyter Notebook (Q1–Q7)
├── assets/
│   └── marketscope_logo.svg       # MarketScope SVG logo
├── .streamlit/
│   └── config.toml                # MarketScope dark-navy & teal theme configuration
├── pages/
│   ├── q1_tesla_stock.py          # Q1: Tesla Stock Data Extraction
│   ├── q2_tesla_revenue.py        # Q2: Tesla Revenue Data Extraction
│   ├── q3_gme_stock.py            # Q3: GameStop Stock Data Extraction
│   ├── q4_gme_revenue.py          # Q4: GameStop Revenue Data Extraction
│   ├── q5_tesla_dashboard.py      # Q5: Tesla Stock and Revenue Dashboard
│   ├── q6_gme_dashboard.py        # Q6: GameStop Stock and Revenue Dashboard
│   ├── q7_notebook_sharing.py     # Q7: Notebook Sharing & Screenshot Evidence
│   ├── data_explorer.py           # Interactive Data Explorer (search, filter, CSV export)
│   └── about.py                   # Project Overview & About MarketScope
├── utils/
│   ├── __init__.py                # Shared constants and file paths
│   ├── data_loader.py             # Live fetch + verified CSV cache management
│   ├── data_cleaning.py           # Stock and revenue validation & cleaning
│   ├── scraping.py                # Requests + BeautifulSoup quarterly revenue scraper
│   ├── charts.py                  # Plotly make_graph() and single-series preview charts
│   └── ui.py                      # MarketScope branding, CSS, and reusable page renderers
├── data/
│   ├── tesla_stock.csv
│   ├── tesla_revenue.csv
│   ├── gme_stock.csv
│   ├── gme_revenue.csv
│   └── metadata.json
└── screenshots/                   # Genuine screenshots of Q1–Q7
```

## Installation Steps

1. Open a terminal in the project root directory.
2. Create and activate a virtual environment:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
3. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```

## How to Launch MarketScope

```powershell
streamlit run app.py
```

## How to Execute the Notebook

```powershell
jupyter notebook Stock_Revenue_Analysis.ipynb
```
Or run headlessly from the terminal:
```powershell
jupyter nbconvert --to notebook --execute --inplace Stock_Revenue_Analysis.ipynb
```

## Data Sources
- **Stock Prices:** Yahoo Finance via `yfinance` (`TSLA`, `GME`, `period="max"`).
- **Quarterly Revenue ($US Millions):** Direct automated requests to `macrotrends.net` return HTTP `403 Forbidden`. To preserve real web scraping without fabricating values, quarterly revenue tables are scraped from the official Coursera IBM Data Science HTML archive:
  - Tesla: `https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-PY0220EN-SkillsNetwork/labs/project/revenue.htm`
  - GameStop: `https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-PY0220EN-SkillsNetwork/labs/project/stock.html`

## Explanation of All Seven Coursera Questions
1. **Q1 (2 Marks):** Extract Tesla (`TSLA`) maximum historical stock data via `yfinance`, reset index, inspect `head()`, shape, columns, and export `data/tesla_stock.csv`.
2. **Q2 (1 Mark):** Scrape Tesla quarterly revenue via `requests` + `BeautifulSoup`, strip `$` and `,`, convert to numeric, drop invalid/empty rows, display `tail()`, and export `data/tesla_revenue.csv`.
3. **Q3 (2 Marks):** Extract GameStop (`GME`) maximum historical stock data via `yfinance`, reset index, inspect `head()`, shape, columns, and export `data/gme_stock.csv`.
4. **Q4 (1 Mark):** Scrape GameStop quarterly revenue via `requests` + `BeautifulSoup`, clean currency formatting, convert to numeric, display `tail()`, and export `data/gme_revenue.csv`.
5. **Q5 (2 Marks):** Implement `make_graph(stock_data, revenue_data, stock)` in Plotly to render the **Tesla Stock and Revenue Dashboard**.
6. **Q6 (2 Marks):** Reuse `make_graph()` with `gme_data` and `gme_revenue` to render the **GameStop Stock and Revenue Dashboard**.
7. **Q7 (2 Marks):** Provide the executed `.ipynb` notebook, sharing instructions (Jupyter, Colab, Coursera/GitHub), and verified screenshots.
