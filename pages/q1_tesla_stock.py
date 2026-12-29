"""Question 1: Extracting Tesla Stock Data Using yfinance."""

from utils.ui import render_stock_question_page

Q1_CODE = '''import yfinance as yf
import pandas as pd

tesla = yf.Ticker("TSLA")
tesla_data = tesla.history(period="max")
tesla_data.reset_index(inplace=True)
tesla_data.head()'''

render_stock_question_page(
    q_label="Question 1",
    marks=2,
    title="Extracting Tesla Stock Data Using yfinance",
    prompt_text=(
        "Using the yfinance library, create a Ticker object for Tesla (TSLA), "
        "extract maximum historical stock data, reset the index, and display the first five rows."
    ),
    explanation=(
        "1. Instantiate a `yfinance.Ticker('TSLA')` object.\n"
        "2. Call `.history(period='max')` to retrieve the complete daily OHLCV history since Tesla's 2010 IPO.\n"
        "3. Call `.reset_index(inplace=True)` so `Date` becomes a standard DataFrame column.\n"
        "4. Validate shape, columns, date range, duplicate dates, and missing closing prices, then export to `data/tesla_stock.csv`."
    ),
    ticker="TSLA",
    company_name="Tesla",
    dataset_key="tesla_stock",
    var_name="tesla_data",
    code_snippet=Q1_CODE,
)
