"""Question 2: Extracting Tesla Revenue Data Using Web Scraping."""

from utils import TESLA_REVENUE_URL
from utils.ui import render_revenue_question_page

Q2_CODE = f'''import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "{TESLA_REVENUE_URL}"
html_data = requests.get(url, timeout=20).text
soup = BeautifulSoup(html_data, "lxml")

tesla_revenue = pd.DataFrame(columns=["Date", "Revenue"])
for row in soup.find_all("tbody")[1].find_all("tr"):
    cols = row.find_all("td")
    date = cols[0].text.strip()
    revenue = cols[1].text.strip()
    tesla_revenue = pd.concat(
        [tesla_revenue, pd.DataFrame({{"Date": [date], "Revenue": [revenue]}})],
        ignore_index=True,
    )

tesla_revenue["Revenue"] = tesla_revenue["Revenue"].str.replace(r"[\\$,]", "", regex=True)
tesla_revenue["Revenue"] = pd.to_numeric(tesla_revenue["Revenue"], errors="coerce")
tesla_revenue.dropna(inplace=True)
tesla_revenue.tail()'''

render_revenue_question_page(
    q_label="Question 2",
    marks=1,
    title="Extracting Tesla Revenue Data Using Web Scraping",
    prompt_text=(
        "Use requests and BeautifulSoup to scrape Tesla's historical quarterly revenue table, "
        "clean dollar signs and commas, remove missing or invalid rows, and display the last five rows."
    ),
    explanation=(
        "1. Retrieve the webpage via `requests.get()` and verify HTTP `200 OK`.\n"
        "2. Parse HTML with `BeautifulSoup` and locate the **Tesla Quarterly Revenue (Millions of US $)** table.\n"
        "3. Strip `$` and `,` characters, convert `Revenue` to numeric (`pd.to_numeric`), and remove invalid/empty records (such as `2009-12-31`).\n"
        "4. Inspect `tesla_revenue.tail()` and save the cleaned dataset to `data/tesla_revenue.csv`."
    ),
    url=TESLA_REVENUE_URL,
    table_keyword="Tesla Quarterly Revenue",
    company_name="Tesla",
    dataset_key="tesla_revenue",
    var_name="tesla_revenue",
    code_snippet=Q2_CODE,
)
