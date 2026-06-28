from fastapi import FastAPI, Depends, Query
from sqlalchemy.orm import Session
from typing import Optional

from app.config import APP_NAME, VALID_BUSINESS_UNITS
from app.database import get_db_session, init_database
from app.etl import load_financial_records_to_db
from app.analytics import (
    records_to_dataframe,
    filter_records,
    calculate_kpis,
    monthly_summary,
    business_unit_summary,
    variance_analysis,
)

app = FastAPI(
    title=APP_NAME,
    description="REST API for financial planning, reporting, and analysis.",
    version="1.0.0",
)


@app.on_event("startup")
def startup_event():
    init_database()


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": APP_NAME,
    }


@app.post("/load-sample-data")
def load_sample_data():
    return load_financial_records_to_db()


@app.get("/business-units")
def get_business_units():
    return {"business_units": VALID_BUSINESS_UNITS}


@app.get("/kpis")
def get_kpis(
    business_unit: Optional[str] = Query(default=None),
    start_month: Optional[str] = Query(default=None, description="YYYY-MM"),
    end_month: Optional[str] = Query(default=None, description="YYYY-MM"),
    db: Session = Depends(get_db_session),
):
    df = records_to_dataframe(db)
    df = filter_records(df, business_unit, start_month, end_month)
    return calculate_kpis(df)


@app.get("/monthly-summary")
def get_monthly_summary(
    business_unit: Optional[str] = Query(default=None),
    start_month: Optional[str] = Query(default=None, description="YYYY-MM"),
    end_month: Optional[str] = Query(default=None, description="YYYY-MM"),
    db: Session = Depends(get_db_session),
):
    df = records_to_dataframe(db)
    df = filter_records(df, business_unit, start_month, end_month)
    result = monthly_summary(df)
    return result.to_dict(orient="records")


@app.get("/business-unit-summary")
def get_business_unit_summary(
    start_month: Optional[str] = Query(default=None, description="YYYY-MM"),
    end_month: Optional[str] = Query(default=None, description="YYYY-MM"),
    db: Session = Depends(get_db_session),
):
    df = records_to_dataframe(db)
    df = filter_records(df, None, start_month, end_month)
    result = business_unit_summary(df)
    return result.to_dict(orient="records")


@app.get("/variance-analysis")
def get_variance_analysis(
    start_month: Optional[str] = Query(default=None, description="YYYY-MM"),
    end_month: Optional[str] = Query(default=None, description="YYYY-MM"),
    db: Session = Depends(get_db_session),
):
    df = records_to_dataframe(db)
    df = filter_records(df, None, start_month, end_month)
    result = variance_analysis(df)
    return result.to_dict(orient="records")


@app.get("/records-preview")
def records_preview(
    limit: int = Query(default=20, le=100),
    db: Session = Depends(get_db_session),
):
    df = records_to_dataframe(db)
    return df.head(limit).to_dict(orient="records")
