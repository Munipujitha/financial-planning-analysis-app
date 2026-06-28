# Interview Explanation

## Simple Project Summary

This project is a Financial Planning and Analysis application. It helps a company track revenue, expenses, budgets, profit, and variance across multiple business units.

Instead of managing finance data manually in Excel, the application stores financial records in a SQL database, processes them using Python, exposes the results through REST API endpoints, and displays insights in a Streamlit dashboard.

## Why I Built This Project

The purpose of this project was to simulate a real business finance reporting system. Many companies need to compare actual expenses with planned budgets every month. Manual reporting can be slow and error-prone, so this project automates the process.

## What Problem It Solves

It helps finance teams answer questions like:

- Which business unit generated the highest revenue?
- Which department is over budget?
- What is the net profit for each month?
- How much did expenses change over time?
- What is the budget variance for each department?

## Technologies Used

- Python for data processing and business logic.
- SQL/SQLite for relational data storage.
- SQLAlchemy for database interaction.
- FastAPI for REST API development.
- Streamlit for the interactive dashboard.
- Pandas for financial calculations.
- Pytest for functional testing.

## Main Workflows

### 1. Data Upload

The application loads financial records from a CSV file. The sample dataset contains more than 10,000 financial records.

### 2. Data Validation

Before inserting data into the database, the application checks required columns, missing values, duplicate record IDs, valid business units, valid dates, and valid amounts.

### 3. Financial Analysis

The application calculates key metrics such as total revenue, expenses, budget, net profit, profit margin, budget variance, and budget utilization.

### 4. Reporting Dashboard

The Streamlit dashboard displays KPI cards, monthly trend charts, business unit comparisons, and budget variance tables.

## Interview Answer

You can say:

I built a Financial Planning and Analysis application using Python, SQL, Streamlit, FastAPI, and REST API concepts. The project processes more than 10,000 financial records across 5 business units. I designed a relational database schema with business unit and financial records tables. I created a backend ETL pipeline to validate, clean, and load financial data into the database. I also built API endpoints to retrieve KPIs, monthly summaries, and variance analysis. Finally, I developed a Streamlit dashboard for interactive reporting, allowing users to filter by business unit and month. I also created 20+ functional test cases to verify validation rules, calculations, API responses, and dashboard-related data outputs.

## One Line Explanation

This project automates financial reporting by converting raw finance records into structured SQL data, calculating KPIs, and showing business insights through a dashboard.
