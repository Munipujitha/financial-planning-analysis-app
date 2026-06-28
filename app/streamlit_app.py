import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st
import pandas as pd
import plotly.express as px

from app.database import init_database, SessionLocal
from app.etl import load_financial_records_to_db
from app.analytics import (
    records_to_dataframe,
    filter_records,
    calculate_kpis,
    monthly_summary,
    business_unit_summary,
    variance_analysis,
)
from app.config import VALID_BUSINESS_UNITS


st.set_page_config(
    page_title="FP&A Dashboard",
    page_icon="💰",
    layout="wide",
)


st.title("Financial Planning and Analysis Dashboard")
st.write(
    "Analyze revenue, expenses, budget, profit, and variance across 5 business units."
)


init_database()


with st.sidebar:
    st.header("Data Controls")

    if st.button("Load Sample Data"):
        try:
            result = load_financial_records_to_db()
            st.success(
                f"Data loaded successfully. Inserted: {result['inserted_count']}, "
                f"Skipped duplicates: {result['skipped_duplicates']}"
            )
        except Exception as exc:
            st.error(f"Unable to load data: {exc}")

    st.header("Filters")
    selected_unit = st.selectbox("Business Unit", ["All"] + VALID_BUSINESS_UNITS)
    start_month = st.text_input("Start Month", value="2024-01")
    end_month = st.text_input("End Month", value="2025-03")


db = SessionLocal()

try:
    df = records_to_dataframe(db)
finally:
    db.close()


if df.empty:
    st.warning("No records found. Click 'Load Sample Data' in the sidebar first.")
    st.stop()


filtered_df = filter_records(df, selected_unit, start_month, end_month)

kpis = calculate_kpis(filtered_df)


col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Revenue", f"${kpis['total_revenue']:,.0f}")
col2.metric("Total Expenses", f"${kpis['total_expenses']:,.0f}")
col3.metric("Net Profit", f"${kpis['net_profit']:,.0f}")
col4.metric("Profit Margin", f"{kpis['profit_margin_percent']:.2f}%")


col5, col6, col7, col8 = st.columns(4)
col5.metric("Total Budget", f"${kpis['total_budget']:,.0f}")
col6.metric("Budget Variance", f"${kpis['budget_variance']:,.0f}")
col7.metric("Budget Utilization", f"{kpis['budget_utilization_percent']:.2f}%")
col8.metric("Records Processed", f"{kpis['record_count']:,}")


st.divider()


monthly_df = monthly_summary(filtered_df)
unit_df = business_unit_summary(filtered_df)
variance_df = variance_analysis(filtered_df)


st.subheader("Monthly Financial Trend")
fig_monthly = px.line(
    monthly_df,
    x="fiscal_month",
    y=["revenue", "expenses", "budget"],
    markers=True,
    title="Revenue, Expenses, and Budget by Month",
)
st.plotly_chart(fig_monthly, use_container_width=True)


st.subheader("Business Unit Performance")
fig_unit = px.bar(
    unit_df,
    x="business_unit",
    y=["revenue", "expenses", "budget"],
    barmode="group",
    title="Business Unit Financial Comparison",
)
st.plotly_chart(fig_unit, use_container_width=True)


st.subheader("Budget Variance Analysis")
st.dataframe(variance_df, use_container_width=True)


st.subheader("Monthly Summary Table")
st.dataframe(monthly_df, use_container_width=True)


st.subheader("Raw Financial Records Preview")
st.dataframe(filtered_df.head(100), use_container_width=True)