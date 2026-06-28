from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DATABASE_DIR = BASE_DIR

APP_NAME = "Financial Planning and Analysis Application"

DATABASE_URL = os.getenv("DATABASE_URL", f"sqlite:///{BASE_DIR / 'financial_fpa.db'}")

SAMPLE_DATA_PATH = DATA_DIR / "sample_financial_records.csv"

VALID_BUSINESS_UNITS = [
    "Sales",
    "Marketing",
    "Operations",
    "Finance",
    "Technology",
]

VALID_RECORD_TYPES = [
    "Revenue",
    "Expense",
    "Budget",
]

VALID_CATEGORIES = [
    "Product Sales",
    "Service Revenue",
    "Payroll",
    "Marketing Spend",
    "Software",
    "Cloud Infrastructure",
    "Office Operations",
    "Consulting",
    "Travel",
    "Training",
    "Budget Allocation",
]
