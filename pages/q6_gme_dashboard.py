"""Question 6: GameStop Stock and Revenue Dashboard."""

from utils import GME_REVENUE_URL
from utils.ui import render_dashboard_question_page

Q6_CODE = '''fig = make_graph(gme_data, gme_revenue, "GameStop")
fig.show()'''

render_dashboard_question_page(
    q_label="Question 6",
    marks=2,
    title="GameStop Stock and Revenue Dashboard",
    prompt_text=(
        "Reuse the make_graph(stock_data, revenue_data, stock) function with gme_data and gme_revenue "
        "to build an interactive GameStop Stock and Revenue Dashboard."
    ),
    explanation=(
        "By reusing `make_graph(gme_data, gme_revenue, 'GameStop')`, we plot GameStop's daily share price "
        "(including the 2021 retail volatility spike) in the top panel and its seasonal quarterly revenue "
        "cycles in the bottom panel."
    ),
    ticker="GME",
    company_name="GameStop",
    stock_key="gme_stock",
    rev_url=GME_REVENUE_URL,
    table_keyword="GameStop Quarterly Revenue",
    rev_key="gme_revenue",
    code_snippet=Q6_CODE,
)
