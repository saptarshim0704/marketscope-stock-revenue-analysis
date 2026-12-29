"""Question 3: Extracting GameStop Stock Data Using yfinance."""

from utils.ui import render_stock_question_page

Q3_CODE = '''import yfinance as yf
import pandas as pd

gme = yf.Ticker("GME")
gme_data = gme.history(period="max")
gme_data.reset_index(inplace=True)
gme_data.head()'''

render_stock_question_page(
    q_label="Question 3",
    marks=2,
    title="Extracting GameStop Stock Data Using yfinance",
    prompt_text=(
        "Using the yfinance library, create a Ticker object for GameStop (GME), "
        "extract maximum historical stock data, reset the index, and display the first five rows."
    ),
    explanation=(
        "1. Instantiate `yfinance.Ticker('GME')`.\n"
        "2. Call `.history(period='max')` to download all historical trading days since 2002.\n"
        "3. Reset the index so `Date` is preserved as a regular column.\n"
        "4. Validate shape, columns, date range, and save the cleaned dataset to `data/gme_stock.csv`."
    ),
    ticker="GME",
    company_name="GameStop",
    dataset_key="gme_stock",
    var_name="gme_data",
    code_snippet=Q3_CODE,
)
