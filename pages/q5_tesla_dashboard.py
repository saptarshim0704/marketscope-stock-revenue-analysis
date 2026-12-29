"""Question 5: Tesla Stock and Revenue Dashboard."""

from utils import TESLA_REVENUE_URL
from utils.ui import render_dashboard_question_page

Q5_CODE = '''from plotly.subplots import make_subplots
import plotly.graph_objects as go
import pandas as pd

def make_graph(stock_data, revenue_data, stock):
    stock_df = stock_data.copy()
    rev_df = revenue_data.copy()
    stock_df["Date"] = pd.to_datetime(stock_df["Date"], utc=True).dt.tz_localize(None)
    stock_df = stock_df.sort_values("Date")
    rev_df["Date"] = pd.to_datetime(rev_df["Date"])
    rev_df = rev_df.sort_values("Date")

    fig = make_subplots(
        rows=2, cols=1, shared_xaxes=False, vertical_spacing=0.18,
        subplot_titles=(f"{stock} Historical Share Price", f"{stock} Historical Quarterly Revenue"),
    )
    fig.add_trace(
        go.Scatter(x=stock_df["Date"], y=stock_df["Close"], name="Share Price ($US)"),
        row=1, col=1,
    )
    fig.add_trace(
        go.Scatter(x=rev_df["Date"], y=rev_df["Revenue"], mode="lines+markers", name="Quarterly Revenue ($US Millions)"),
        row=2, col=1,
    )
    fig.update_xaxes(title_text="Date", row=1, col=1)
    fig.update_xaxes(title_text="Date", row=2, col=1)
    fig.update_yaxes(title_text="Price ($US)", row=1, col=1)
    fig.update_yaxes(title_text="Revenue ($US Millions)", row=2, col=1)
    fig.update_layout(title_text=f"{stock} Stock and Revenue Dashboard", height=760)
    return fig

fig = make_graph(tesla_data, tesla_revenue, "Tesla")
fig.show()'''

render_dashboard_question_page(
    q_label="Question 5",
    marks=2,
    title="Tesla Stock and Revenue Dashboard",
    prompt_text=(
        "Use the make_graph(stock_data, revenue_data, stock) function to graph Tesla's historical "
        "stock price and historical quarterly revenue in an interactive two-panel Plotly dashboard."
    ),
    explanation=(
        "The `make_graph()` function normalizes timezone-aware stock dates, sorts both `tesla_data` and "
        "`tesla_revenue` chronologically, and builds a synchronized two-panel Plotly figure comparing daily "
        "closing share price (`$US`) against quarterly revenue (`$US Millions`)."
    ),
    ticker="TSLA",
    company_name="Tesla",
    stock_key="tesla_stock",
    rev_url=TESLA_REVENUE_URL,
    table_keyword="Tesla Quarterly Revenue",
    rev_key="tesla_revenue",
    code_snippet=Q5_CODE,
)
