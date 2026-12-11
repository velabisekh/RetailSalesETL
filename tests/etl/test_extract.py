
import pytest

from etl.extract.extract_csv import extract_sales_data


def test_extract_sales_data():
    records = extract_sales_data("data/raw/sales_data.csv")

    assert len(records) == 100
    assert isinstance(records, list)
    assert "transaction_id" in records[0]
    assert "sale_date" in records[0]


def test_extract_invalid_file():
    with pytest.raises(FileNotFoundError):
        extract_sales_data("data/raw/invalid_file.csv")


def test_extract_record_values():
    records = extract_sales_data("data/raw/sales_data.csv")

    first_record = records[0]

    assert first_record["transaction_id"].startswith("TXN")
    assert first_record["product_name"] != ""
