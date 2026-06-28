import pandas as pd

from app.validation import validate_financial_records, clean_financial_records


def valid_dataframe():
    return pd.DataFrame(
        {
            "external_record_id": ["REC-1", "REC-2", "REC-3"],
            "transaction_date": ["2024-01-10", "2024-01-15", "2024-01-20"],
            "fiscal_month": ["2024-01", "2024-01", "2024-01"],
            "business_unit": ["Sales", "Marketing", "Technology"],
            "category": ["Product Sales", "Marketing Spend", "Software"],
            "sub_category": ["Enterprise", "Ads", "Licenses"],
            "record_type": ["Revenue", "Expense", "Budget"],
            "amount": [10000, 2500, 5000],
            "source_system": ["ERP", "ERP", "Planning"],
        }
    )


def test_valid_dataframe_has_no_errors():
    errors = validate_financial_records(valid_dataframe())
    assert errors == []


def test_missing_column_is_detected():
    df = valid_dataframe().drop(columns=["amount"])
    errors = validate_financial_records(df)
    assert any("Missing required columns" in error for error in errors)


def test_empty_dataset_is_detected():
    df = valid_dataframe().iloc[0:0]
    errors = validate_financial_records(df)
    assert "Dataset is empty." in errors


def test_duplicate_record_ids_are_detected():
    df = valid_dataframe()
    df.loc[1, "external_record_id"] = "REC-1"
    errors = validate_financial_records(df)
    assert any("duplicate" in error.lower() for error in errors)


def test_missing_values_are_detected():
    df = valid_dataframe()
    df.loc[0, "amount"] = None
    errors = validate_financial_records(df)
    assert any("missing" in error.lower() for error in errors)


def test_invalid_business_unit_is_detected():
    df = valid_dataframe()
    df.loc[0, "business_unit"] = "Invalid Unit"
    errors = validate_financial_records(df)
    assert any("Invalid business units" in error for error in errors)


def test_invalid_record_type_is_detected():
    df = valid_dataframe()
    df.loc[0, "record_type"] = "Forecast"
    errors = validate_financial_records(df)
    assert any("Invalid record types" in error for error in errors)


def test_invalid_category_is_detected():
    df = valid_dataframe()
    df.loc[0, "category"] = "Unknown Category"
    errors = validate_financial_records(df)
    assert any("Invalid categories" in error for error in errors)


def test_negative_amount_is_detected():
    df = valid_dataframe()
    df.loc[0, "amount"] = -100
    errors = validate_financial_records(df)
    assert any("negative" in error.lower() for error in errors)


def test_invalid_fiscal_month_format_is_detected():
    df = valid_dataframe()
    df.loc[0, "fiscal_month"] = "Jan-2024"
    errors = validate_financial_records(df)
    assert any("YYYY-MM" in error for error in errors)


def test_clean_financial_records_removes_invalid_rows():
    df = valid_dataframe()
    df.loc[0, "amount"] = -100
    cleaned = clean_financial_records(df)
    assert len(cleaned) == 2
