import pandas as pd

from app.analytics import (
    calculate_kpis,
    filter_records,
    monthly_summary,
    business_unit_summary,
    variance_analysis,
)


def sample_records():
    return pd.DataFrame(
        {
            "external_record_id": ["1", "2", "3", "4", "5", "6"],
            "transaction_date": pd.to_datetime(
                ["2024-01-10", "2024-01-11", "2024-01-12", "2024-02-10", "2024-02-11", "2024-02-12"]
            ),
            "fiscal_month": ["2024-01", "2024-01", "2024-01", "2024-02", "2024-02", "2024-02"],
            "business_unit": ["Sales", "Sales", "Sales", "Marketing", "Marketing", "Marketing"],
            "region": ["NA", "NA", "NA", "NA", "NA", "NA"],
            "category": ["Product Sales", "Payroll", "Budget Allocation", "Service Revenue", "Marketing Spend", "Budget Allocation"],
            "sub_category": ["Enterprise", "Salary", "Plan", "Support", "Ads", "Plan"],
            "record_type": ["Revenue", "Expense", "Budget", "Revenue", "Expense", "Budget"],
            "amount": [10000, 4000, 5000, 8000, 3000, 4500],
            "source_system": ["ERP", "ERP", "Planning", "ERP", "ERP", "Planning"],
        }
    )


def test_calculate_total_revenue():
    result = calculate_kpis(sample_records())
    assert result["total_revenue"] == 18000


def test_calculate_total_expenses():
    result = calculate_kpis(sample_records())
    assert result["total_expenses"] == 7000


def test_calculate_total_budget():
    result = calculate_kpis(sample_records())
    assert result["total_budget"] == 9500


def test_calculate_net_profit():
    result = calculate_kpis(sample_records())
    assert result["net_profit"] == 11000


def test_calculate_profit_margin():
    result = calculate_kpis(sample_records())
    assert round(result["profit_margin_percent"], 2) == 61.11


def test_calculate_budget_variance():
    result = calculate_kpis(sample_records())
    assert result["budget_variance"] == 2500


def test_calculate_budget_utilization():
    result = calculate_kpis(sample_records())
    assert round(result["budget_utilization_percent"], 2) == 73.68


def test_empty_dataframe_returns_zero_kpis():
    result = calculate_kpis(sample_records().iloc[0:0])
    assert result["total_revenue"] == 0
    assert result["record_count"] == 0


def test_filter_by_business_unit():
    filtered = filter_records(sample_records(), business_unit="Sales")
    assert set(filtered["business_unit"]) == {"Sales"}


def test_filter_by_month_range():
    filtered = filter_records(sample_records(), start_month="2024-02", end_month="2024-02")
    assert set(filtered["fiscal_month"]) == {"2024-02"}


def test_monthly_summary_has_two_rows():
    result = monthly_summary(sample_records())
    assert len(result) == 2


def test_business_unit_summary_has_two_units():
    result = business_unit_summary(sample_records())
    assert len(result) == 2


def test_variance_analysis_contains_status():
    result = variance_analysis(sample_records())
    assert "variance_status" in result.columns
