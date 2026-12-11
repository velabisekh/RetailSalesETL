
from decimal import Decimal
from unittest.mock import AsyncMock, patch

from fastapi.testclient import TestClient

from api.main import app


def test_sales_summary():
    sample_summary = {
        "total_transactions": 100,
        "total_quantity": 297,
        "total_revenue": Decimal("3100365.00"),
        "average_order_value": Decimal("31003.65")
    }

    with patch(
        "api.routes.analytics.sales_service.get_summary",
        new_callable=AsyncMock
    ) as mock_summary:

        mock_summary.return_value = sample_summary

        with TestClient(app) as client:
            response = client.get("/analytics/summary")

        assert response.status_code == 200
        assert response.json()["total_transactions"] == 100
        assert float(response.json()["total_revenue"]) == 3100365.00


def test_category_analytics():
    sample_data = [
        {
            "category": "Electronics",
            "total_transactions": 28,
            "total_quantity": 95,
            "total_revenue": Decimal("2529375.00")
        }
    ]

    with patch(
        "api.routes.analytics.sales_service.get_category_sales",
        new_callable=AsyncMock
    ) as mock_category:

        mock_category.return_value = sample_data

        with TestClient(app) as client:
            response = client.get("/analytics/category")

        assert response.status_code == 200
        assert response.json()[0]["category"] == "Electronics"


def test_region_analytics():
    sample_data = [
        {
            "region": "South",
            "total_transactions": 25,
            "total_quantity": 76,
            "total_revenue": Decimal("929640.00")
        }
    ]

    with patch(
        "api.routes.analytics.sales_service.get_region_sales",
        new_callable=AsyncMock
    ) as mock_region:

        mock_region.return_value = sample_data

        with TestClient(app) as client:
            response = client.get("/analytics/region")

        assert response.status_code == 200
        assert response.json()[0]["region"] == "South"


def test_monthly_analytics():
    sample_data = [
        {
            "sale_month": "2026-05",
            "total_transactions": 16,
            "total_revenue": Decimal("328142.50")
        }
    ]

    with patch(
        "api.routes.analytics.sales_service.get_monthly_sales",
        new_callable=AsyncMock
    ) as mock_monthly:

        mock_monthly.return_value = sample_data

        with TestClient(app) as client:
            response = client.get("/analytics/monthly")

        assert response.status_code == 200
        assert response.json()[0]["sale_month"] == "2026-05"
