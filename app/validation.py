import pandas as pd
from app.config import VALID_BUSINESS_UNITS, VALID_RECORD_TYPES, VALID_CATEGORIES

REQUIRED_COLUMNS = [
    "external_record_id",
    "transaction_date",
    "fiscal_month",
    "business_unit",
    "category",
    "sub_category",
    "record_type",
    "amount",
    "source_system",
]


def validate_columns(df: pd.DataFrame) -> list[str]:
    errors = []
    missing_columns = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing_columns:
        errors.append(f"Missing required columns: {', '.join(missing_columns)}")
    return errors


def validate_financial_records(df: pd.DataFrame) -> list[str]:
    errors = []
    errors.extend(validate_columns(df))

    if errors:
        return errors

    if df.empty:
        errors.append("Dataset is empty.")

    duplicate_count = df["external_record_id"].duplicated().sum()
    if duplicate_count > 0:
        errors.append(f"Found {duplicate_count} duplicate external_record_id values.")

    missing_count = df[REQUIRED_COLUMNS].isnull().sum().sum()
    if missing_count > 0:
        errors.append(f"Found {missing_count} missing required values.")

    invalid_units = sorted(set(df["business_unit"]) - set(VALID_BUSINESS_UNITS))
    if invalid_units:
        errors.append(f"Invalid business units found: {invalid_units}")

    invalid_record_types = sorted(set(df["record_type"]) - set(VALID_RECORD_TYPES))
    if invalid_record_types:
        errors.append(f"Invalid record types found: {invalid_record_types}")

    invalid_categories = sorted(set(df["category"]) - set(VALID_CATEGORIES))
    if invalid_categories:
        errors.append(f"Invalid categories found: {invalid_categories}")

    try:
        pd.to_datetime(df["transaction_date"])
    except Exception:
        errors.append("transaction_date contains invalid date values.")

    try:
        pd.to_numeric(df["amount"])
    except Exception:
        errors.append("amount contains non-numeric values.")

    if "amount" in df.columns:
        numeric_amounts = pd.to_numeric(df["amount"], errors="coerce")
        if (numeric_amounts < 0).any():
            errors.append("amount contains negative values.")

    fiscal_month_pattern = r"^\d{4}-\d{2}$"
    invalid_months = ~df["fiscal_month"].astype(str).str.match(fiscal_month_pattern)
    if invalid_months.any():
        errors.append("fiscal_month must use YYYY-MM format.")

    return errors


def clean_financial_records(df: pd.DataFrame) -> pd.DataFrame:
    cleaned = df.copy()

    cleaned = cleaned.drop_duplicates(subset=["external_record_id"])
    cleaned = cleaned.dropna(subset=REQUIRED_COLUMNS)

    cleaned["transaction_date"] = pd.to_datetime(cleaned["transaction_date"]).dt.date
    cleaned["amount"] = pd.to_numeric(cleaned["amount"], errors="coerce")
    cleaned = cleaned.dropna(subset=["amount"])

    cleaned = cleaned[cleaned["business_unit"].isin(VALID_BUSINESS_UNITS)]
    cleaned = cleaned[cleaned["record_type"].isin(VALID_RECORD_TYPES)]
    cleaned = cleaned[cleaned["category"].isin(VALID_CATEGORIES)]
    cleaned = cleaned[cleaned["amount"] >= 0]

    return cleaned
