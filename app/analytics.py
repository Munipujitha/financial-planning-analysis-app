import pandas as pd
from sqlalchemy.orm import Session

from app.models import FinancialRecord, BusinessUnit


def records_to_dataframe(db: Session) -> pd.DataFrame:
    query = (
        db.query(
            FinancialRecord.external_record_id,
            FinancialRecord.transaction_date,
            FinancialRecord.fiscal_month,
            BusinessUnit.name.label("business_unit"),
            BusinessUnit.region,
            FinancialRecord.category,
            FinancialRecord.sub_category,
            FinancialRecord.record_type,
            FinancialRecord.amount,
            FinancialRecord.source_system,
        )
        .join(BusinessUnit, FinancialRecord.business_unit_id == BusinessUnit.id)
    )

    rows = query.all()
    df = pd.DataFrame([row._asdict() for row in rows])
    return df


def filter_records(
    df: pd.DataFrame,
    business_unit: str | None = None,
    start_month: str | None = None,
    end_month: str | None = None,
) -> pd.DataFrame:
    filtered = df.copy()

    if business_unit and business_unit != "All":
        filtered = filtered[filtered["business_unit"] == business_unit]

    if start_month:
        filtered = filtered[filtered["fiscal_month"] >= start_month]

    if end_month:
        filtered = filtered[filtered["fiscal_month"] <= end_month]

    return filtered


def calculate_kpis(df: pd.DataFrame) -> dict:
    if df.empty:
        return {
            "total_revenue": 0,
            "total_expenses": 0,
            "total_budget": 0,
            "net_profit": 0,
            "profit_margin_percent": 0,
            "budget_variance": 0,
            "budget_utilization_percent": 0,
            "record_count": 0,
        }

    revenue = df.loc[df["record_type"] == "Revenue", "amount"].sum()
    expenses = df.loc[df["record_type"] == "Expense", "amount"].sum()
    budget = df.loc[df["record_type"] == "Budget", "amount"].sum()

    net_profit = revenue - expenses
    profit_margin = (net_profit / revenue * 100) if revenue else 0
    budget_variance = budget - expenses
    budget_utilization = (expenses / budget * 100) if budget else 0

    return {
        "total_revenue": round(float(revenue), 2),
        "total_expenses": round(float(expenses), 2),
        "total_budget": round(float(budget), 2),
        "net_profit": round(float(net_profit), 2),
        "profit_margin_percent": round(float(profit_margin), 2),
        "budget_variance": round(float(budget_variance), 2),
        "budget_utilization_percent": round(float(budget_utilization), 2),
        "record_count": int(len(df)),
    }


def monthly_summary(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty:
        return pd.DataFrame(
            columns=[
                "fiscal_month",
                "revenue",
                "expenses",
                "budget",
                "net_profit",
                "budget_variance",
                "profit_margin_percent",
            ]
        )

    pivot = (
        df.pivot_table(
            index="fiscal_month",
            columns="record_type",
            values="amount",
            aggfunc="sum",
            fill_value=0,
        )
        .reset_index()
        .rename_axis(None, axis=1)
    )

    for column in ["Revenue", "Expense", "Budget"]:
        if column not in pivot.columns:
            pivot[column] = 0

    pivot["net_profit"] = pivot["Revenue"] - pivot["Expense"]
    pivot["budget_variance"] = pivot["Budget"] - pivot["Expense"]
    pivot["profit_margin_percent"] = pivot.apply(
        lambda row: (row["net_profit"] / row["Revenue"] * 100) if row["Revenue"] else 0,
        axis=1,
    )

    pivot = pivot.rename(
        columns={
            "Revenue": "revenue",
            "Expense": "expenses",
            "Budget": "budget",
        }
    )

    return pivot.sort_values("fiscal_month")


def business_unit_summary(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty:
        return pd.DataFrame(
            columns=[
                "business_unit",
                "revenue",
                "expenses",
                "budget",
                "net_profit",
                "budget_variance",
                "profit_margin_percent",
                "record_count",
            ]
        )

    pivot = (
        df.pivot_table(
            index="business_unit",
            columns="record_type",
            values="amount",
            aggfunc="sum",
            fill_value=0,
        )
        .reset_index()
        .rename_axis(None, axis=1)
    )

    for column in ["Revenue", "Expense", "Budget"]:
        if column not in pivot.columns:
            pivot[column] = 0

    pivot["net_profit"] = pivot["Revenue"] - pivot["Expense"]
    pivot["budget_variance"] = pivot["Budget"] - pivot["Expense"]
    pivot["profit_margin_percent"] = pivot.apply(
        lambda row: (row["net_profit"] / row["Revenue"] * 100) if row["Revenue"] else 0,
        axis=1,
    )

    counts = df.groupby("business_unit").size().reset_index(name="record_count")
    pivot = pivot.merge(counts, on="business_unit", how="left")

    pivot = pivot.rename(
        columns={
            "Revenue": "revenue",
            "Expense": "expenses",
            "Budget": "budget",
        }
    )

    return pivot.sort_values("revenue", ascending=False)


def variance_analysis(df: pd.DataFrame) -> pd.DataFrame:
    summary = business_unit_summary(df)
    if summary.empty:
        return summary

    summary["variance_status"] = summary["budget_variance"].apply(
        lambda value: "Under Budget" if value >= 0 else "Over Budget"
    )

    return summary[
        [
            "business_unit",
            "budget",
            "expenses",
            "budget_variance",
            "budget_utilization_percent",
            "variance_status",
        ]
    ] if "budget_utilization_percent" in summary.columns else summary.assign(
        budget_utilization_percent=summary.apply(
            lambda row: (row["expenses"] / row["budget"] * 100) if row["budget"] else 0,
            axis=1,
        )
    )[
        [
            "business_unit",
            "budget",
            "expenses",
            "budget_variance",
            "budget_utilization_percent",
            "variance_status",
        ]
    ]
