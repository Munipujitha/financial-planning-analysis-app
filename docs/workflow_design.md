# Workflow Design

## Workflow 1: Data Upload

Input:
- CSV file with financial records.

Process:
- Read CSV using Pandas.
- Check required columns.
- Convert dates and amounts.
- Prepare records for database insertion.

Output:
- Cleaned data ready for SQL storage.

## Workflow 2: Data Validation

Validation rules:
- Required columns must exist.
- external_record_id must be unique.
- business_unit must be one of the 5 approved units.
- record_type must be Revenue, Expense, or Budget.
- amount must be numeric and non-negative.
- fiscal_month must follow YYYY-MM format.
- transaction_date must be valid.

Output:
- Error list if validation fails.
- Cleaned dataset if validation passes.

## Workflow 3: Financial Analysis

Metrics calculated:
- Total Revenue
- Total Expenses
- Total Budget
- Net Profit
- Profit Margin
- Budget Variance
- Budget Utilization
- Monthly Trends
- Business Unit Performance

Output:
- KPI dictionary.
- Monthly summary table.
- Business unit summary table.
- Variance analysis table.

## Workflow 4: Reporting Dashboard

Dashboard components:
- KPI cards
- Sidebar filters
- Monthly financial trend chart
- Business unit comparison chart
- Budget variance table
- Raw record preview

Output:
- Interactive Streamlit dashboard for finance users.
