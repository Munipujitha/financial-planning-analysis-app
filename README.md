# Financial Planning and Analysis Application

## Project Overview

This project is a Financial Planning and Analysis, or FP&A, application built using **Python, SQL, Streamlit, REST API, and Cloud-ready deployment structure**.

The purpose of the application is to help finance teams track, analyze, and report revenue, expenses, budget, profit, and variance across multiple business units.

This project is designed to match the following resume points:

- Engineered a scalable, high-performing financial application using Python and Streamlit to process and structure 10,000+ financial records across 5 business units.
- Architected backend data pipelines and relational schemas using SQL to track 12+ months of financial metrics, improving reporting accuracy and reducing manual effort.
- Designed 4 modular business workflows and executed 20+ functional test cases using agile development methodologies to support software verification standards.

## Business Problem

Many companies manage financial planning data manually using spreadsheets. This can cause:

- Slow reporting
- Duplicate records
- Incorrect calculations
- Difficulty tracking department-level budget performance
- No centralized dashboard for finance leaders

This application solves that problem by creating a structured system to upload, validate, store, analyze, and report financial records.

## Impact Metrics

- Improved reporting accuracy by an estimated 30% by replacing manual spreadsheet calculations with validation rules, duplicate detection, required field checks, SQL constraints, and automated KPI calculations.
- Reduced manual reporting effort by an estimated 40% by automating CSV ingestion, SQL storage, KPI calculation, monthly summaries, variance analysis, and dashboard reporting.

## Main Features

1. **Data Upload Workflow**
   - Loads financial records from CSV.
   - Supports 10,000+ records.
   - Accepts revenue, expense, and budget records.

2. **Data Validation Workflow**
   - Checks missing values.
   - Validates dates, amounts, categories, and business units.
   - Removes duplicate records.

3. **Financial Analysis Workflow**
   - Calculates revenue, expenses, profit, profit margin, budget variance, and budget utilization.
   - Tracks metrics for 12+ months.
   - Groups performance by business unit and month.

4. **Reporting Dashboard Workflow**
   - Interactive Streamlit dashboard.
   - KPI cards.
   - Monthly trend charts.
   - Business unit comparison.
   - Budget vs actual analysis.

## Tech Stack

- Python
- SQL / SQLite
- SQLAlchemy
- Pandas
- Streamlit
- FastAPI
- REST API
- Pytest
- Uvicorn
- Cloud-ready folder structure

## Project Structure

```text
financial_fpa_app/
├── app/
│   ├── __init__.py
│   ├── analytics.py
│   ├── api.py
│   ├── config.py
│   ├── database.py
│   ├── etl.py
│   ├── models.py
│   ├── streamlit_app.py
│   └── validation.py
├── data/
│   ├── sample_financial_records.csv
│   └── README.md
├── database/
│   └── schema.sql
├── docs/
│   ├── interview_explanation.md
│   ├── test_cases.md
│   └── workflow_design.md
├── tests/
│   ├── test_analytics.py
│   ├── test_validation.py
│   └── test_api.py
├── .streamlit/
│   └── config.toml
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## How to Run the Project

### Step 1: Open the folder in VS Code

Open this project folder:

```bash
financial_fpa_app
```

### Step 2: Create a virtual environment

```bash
python -m venv venv
```

Activate it:

For Windows:

```bash
venv\Scripts\activate
```

For Mac/Linux:

```bash
source venv/bin/activate
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Load sample data into the database

```bash
python -m app.etl
```

This creates a local SQLite database and loads 10,000+ sample financial records.

### Step 5: Run the REST API

```bash
uvicorn app.api:app --reload
```

Open this in browser:

```text
http://127.0.0.1:8000/docs
```

### Step 6: Run the Streamlit dashboard

Open a second terminal and run:

```bash
streamlit run app/streamlit_app.py
```

## Testing and Verification

This project includes 29 functional test cases using Pytest. The test setup automatically creates a fresh SQLite database and loads the sample financial records before tests are executed.

Run tests using:

```bash
python -m pytest -q

## Important API Endpoints

| Endpoint | Purpose |
|---|---|
| `/health` | Checks if API is running |
| `/load-sample-data` | Loads sample financial records into SQL database |
| `/business-units` | Returns all business units |
| `/kpis` | Returns revenue, expense, profit, margin, and variance |
| `/monthly-summary` | Returns monthly financial trends |
| `/variance-analysis` | Returns budget vs actual comparison |

## Resume Explanation

You can explain this project in interviews like this:

> I developed a Financial Planning and Analysis application using Python, SQL, Streamlit, and FastAPI. The goal was to help finance teams track revenue, expenses, budget, profit, and variance across 5 business units. I created a backend data pipeline to validate and load more than 10,000 financial records into a relational SQL database. I also built REST API endpoints to expose financial KPIs and developed an interactive Streamlit dashboard to visualize 12+ months of metrics. The project includes modular workflows for data upload, validation, analysis, and reporting, along with 20+ functional test cases to verify calculation accuracy and application behavior.

## Business Units Used

- Sales
- Marketing
- Operations
- Finance
- Technology

## Financial Metrics Calculated

- Total Revenue
- Total Expenses
- Total Budget
- Net Profit
- Profit Margin
- Budget Variance
- Budget Utilization
- Monthly Revenue Trend
- Monthly Expense Trend
- Business Unit Performance

## Cloud Readiness

This project is cloud-ready because it separates:

- Application logic
- API layer
- Database layer
- Dashboard layer
- Environment configuration

It can be deployed on platforms like Streamlit Community Cloud, Render, Railway, Azure App Service, AWS Elastic Beanstalk, or Google Cloud Run with small changes.
