from fastapi.testclient import TestClient
from app.api import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_business_units_endpoint():
    response = client.get("/business-units")
    assert response.status_code == 200
    data = response.json()
    assert len(data["business_units"]) == 5
    assert "Sales" in data["business_units"]


def test_kpis_endpoint_returns_metrics():
    response = client.get("/kpis")
    assert response.status_code == 200

    data = response.json()

    assert "total_revenue" in data
    assert "net_profit" in data
    assert "record_count" in data
    assert data["record_count"] > 10000


def test_monthly_summary_endpoint_returns_list():
    response = client.get("/monthly-summary")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_variance_analysis_endpoint_returns_list():
    response = client.get("/variance-analysis")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
