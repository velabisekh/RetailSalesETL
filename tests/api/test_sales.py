
from datetime import date, datetime
from decimal import Decimal
from unittest.mock import AsyncMock, patch

from fastapi.testclient import TestClient

from api.main import app


sample_sale = {
    "transaction_id": "TXNTEST001",
    "sale_date": date(2026, 5, 6),
    "customer_id": "CUST001",
    "product_id": "P001",
    "product_name": "Laptop",
    "category": "Electronics",
    "quantity": 2,
    "unit_price": Decimal("50000.00"),
    "discount": Decimal("10.00"),
    "total_amount": Decimal("90000.00"),
    "region": "South",
    "payment_method": "UPI",
    "created_at": datetime(2026, 5, 6, 10, 0, 0)
}


def test_get_all_sales():
    with patch(
        "api.routes.sales.sales_service.get_sales",
        new_callable=AsyncMock
    ) as mock_sales:

        mock_sales.return_value = [sample_sale]

        with TestClient(app) as client:
            response = client.get("/sales/")

        assert response.status_code == 200
        assert len(response.json()) == 1
        assert response.json()[0]["transaction_id"] == "TXNTEST001"


def test_get_sales_with_filters():
    with patch(
        "api.routes.sales.sales_service.get_sales",
        new_callable=AsyncMock
    ) as mock_sales:

        mock_sales.return_value = [sample_sale]

        with TestClient(app) as client:
            response = client.get(
                "/sales/?region=South&category=Electronics"
            )

        assert response.status_code == 200
        mock_sales.assert_awaited_once()


def test_get_sale_by_id():
    with patch(
        "api.routes.sales.sales_service.get_sale",
        new_callable=AsyncMock
    ) as mock_sale:

        mock_sale.return_value = sample_sale

        with TestClient(app) as client:
            response = client.get("/sales/TXNTEST001")

        assert response.status_code == 200
        assert response.json()["transaction_id"] == "TXNTEST001"


def test_sale_not_found():
    with patch(
        "api.routes.sales.sales_service.get_sale",
        new_callable=AsyncMock
    ) as mock_sale:

        mock_sale.return_value = None

        with TestClient(app) as client:
            response = client.get("/sales/INVALID001")

        assert response.status_code == 404
        assert response.json()["detail"] == "Sale transaction not found"


def test_invalid_limit():
    with TestClient(app) as client:
        response = client.get("/sales/?limit=0")

    assert response.status_code == 422
