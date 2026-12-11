
from datetime import date

from etl.transform.clean_sales import clean_sales_data


def get_sample_record():
    return {
        "transaction_id": "TXNTEST001",
        "sale_date": "2026-05-06",
        "customer_id": "CUST001",
        "product_id": "P001",
        "product_name": "Laptop",
        "category": "Electronics",
        "quantity": "2",
        "unit_price": "50000",
        "discount": "10",
        "region": "South",
        "payment_method": "UPI"
    }


def test_clean_sales_data():
    cleaned = clean_sales_data([get_sample_record()])

    assert len(cleaned) == 1
    assert cleaned[0]["quantity"] == 2
    assert cleaned[0]["unit_price"] == 50000.0
    assert cleaned[0]["discount"] == 10.0
    assert cleaned[0]["total_amount"] == 90000.0
    assert cleaned[0]["sale_date"] == date(2026, 5, 6)


def test_duplicate_transaction_skipped():
    record = get_sample_record()

    cleaned = clean_sales_data([record, record])

    assert len(cleaned) == 1


def test_invalid_quantity_skipped():
    record = get_sample_record()
    record["quantity"] = "0"

    cleaned = clean_sales_data([record])

    assert len(cleaned) == 0


def test_invalid_discount_skipped():
    record = get_sample_record()
    record["discount"] = "150"

    cleaned = clean_sales_data([record])

    assert len(cleaned) == 0
