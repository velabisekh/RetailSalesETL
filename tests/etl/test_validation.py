
from datetime import date

from etl.transform.validate_data import validate_sales_data


def get_valid_record():
    return {
        "transaction_id": "TXNTEST001",
        "sale_date": date(2026, 5, 6),
        "product_id": "P001",
        "product_name": "Laptop",
        "quantity": 2,
        "unit_price": 50000.0,
        "discount": 10.0,
        "total_amount": 90000.0
    }


def test_valid_sales_data():
    assert validate_sales_data([get_valid_record()]) is True


def test_empty_sales_data():
    assert validate_sales_data([]) is True


def test_invalid_quantity():
    record = get_valid_record()
    record["quantity"] = 0

    assert validate_sales_data([record]) is False


def test_invalid_discount():
    record = get_valid_record()
    record["discount"] = 150

    assert validate_sales_data([record]) is False


def test_invalid_sale_date():
    record = get_valid_record()
    record["sale_date"] = "2026-05-06"

    assert validate_sales_data([record]) is False


def test_duplicate_transaction_ids():
    record1 = get_valid_record()
    record2 = get_valid_record()

    record2["product_id"] = "P002"

    assert validate_sales_data([record1, record2]) is False


def test_missing_required_field():
    record = get_valid_record()
    del record["product_name"]

    assert validate_sales_data([record]) is False

def test_invalid_total_amount_calculation():
    record = get_valid_record()

    # Expected: 90000.00, but supplied amount is incorrect
    record["total_amount"] = 85000.0

    assert validate_sales_data([record]) is False


def test_valid_total_amount_calculation():
    record = get_valid_record()

    record["total_amount"] = 90000.0

    assert validate_sales_data([record]) is True
