"""Shared utilities for the MarketScope Stock & Revenue Analytics Platform."""

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
SCREENSHOTS_DIR = PROJECT_ROOT / "screenshots"
NOTEBOOK_PATH = PROJECT_ROOT / "Stock_Revenue_Analysis.ipynb"
METADATA_PATH = DATA_DIR / "metadata.json"

TESLA_REVENUE_URL = (
    "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/"
    "IBMDeveloperSkillsNetwork-PY0220EN-SkillsNetwork/labs/project/revenue.htm"
)
GME_REVENUE_URL = (
    "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/"
    "IBMDeveloperSkillsNetwork-PY0220EN-SkillsNetwork/labs/project/stock.html"
)

DATASET_FILES = {
    "tesla_stock": DATA_DIR / "tesla_stock.csv",
    "tesla_revenue": DATA_DIR / "tesla_revenue.csv",
    "gme_stock": DATA_DIR / "gme_stock.csv",
    "gme_revenue": DATA_DIR / "gme_revenue.csv",
}
