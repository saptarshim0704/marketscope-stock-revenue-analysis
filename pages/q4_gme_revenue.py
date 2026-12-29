"""Question 4: Extracting GameStop Revenue Data Using Web Scraping."""

from utils import GME_REVENUE_URL
from utils.ui import render_revenue_question_page

Q4_CODE = f'''import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "{GME_REVENUE_URL}"
html_data = requests.get(url, timeout=20).text
soup = BeautifulSoup(html_data, "lxml")

gme_revenue = pd.DataFrame(columns=["Date", "Revenue"])
for row in soup.find_all("tbody")[1].find_all("tr"):
    cols = row.find_all("td")
    date = cols[0].text.strip()
    revenue = cols[1].text.strip()
    gme_revenue = pd.concat(
        [gme_revenue, pd.DataFrame({{"Date": [date], "Revenue": [revenue]}})],
        ignore_index=True,
    )

gme_revenue["Revenue"] = gme_revenue["Revenue"].str.replace(r"[\\$,]", "", regex=True)
gme_revenue["Revenue"] = pd.to_numeric(gme_revenue["Revenue"], errors="coerce")
gme_revenue.dropna(inplace=True)
gme_revenue.tail()'''

render_revenue_question_page(
    q_label="Question 4",
    marks=1,
    title="Extracting GameStop Revenue Data Using Web Scraping",
    prompt_text=(
        "Use requests and BeautifulSoup to scrape GameStop's historical quarterly revenue table, "
        "clean dollar signs and commas, convert values to numeric, and display the last five rows."
    ),
    explanation=(
        "1. Retrieve the webpage via `requests.get()` and verify HTTP `200 OK`.\n"
        "2. Parse HTML with `BeautifulSoup` and extract the **GameStop Quarterly Revenue (Millions of US $)** table.\n"
        "3. Clean currency formatting (`$`, `,`), convert to numeric values, validate against missing/duplicate records.\n"
        "4. Display `gme_revenue.tail()` and save the cleaned dataset to `data/gme_revenue.csv`."
    ),
    url=GME_REVENUE_URL,
    table_keyword="GameStop Quarterly Revenue",
    company_name="GameStop",
    dataset_key="gme_revenue",
    var_name="gme_revenue",
    code_snippet=Q4_CODE,
)
