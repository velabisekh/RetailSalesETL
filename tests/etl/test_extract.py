
import pytest

from etl.extract.extract_csv import extract_sales_data


def create_sample_csv(tmp_path):
    csv_file = tmp_path / "sales.csv"

    csv_file.write_text(
        "transaction_id,sale_date,customer_id,product_id,"
        "product_name,category,quantity,unit_price,discount,"
        "total_amount,region,payment_method\n"
        "TXN001,2026-12-15,C001,P001,Laptop,Electronics,"
        "1,50000,0,50000,South,Cash\n",
        encoding="utf-8"
    )

    return csv_file


def test_extract_sales_data(tmp_path):
    csv_file = create_sample_csv(tmp_path)

    records = extract_sales_data(str(csv_file))

    assert len(records) == 1
    assert isinstance(records, list)
    assert "transaction_id" in records[0]
    assert "sale_date" in records[0]


def test_extract_invalid_file():
    with pytest.raises(FileNotFoundError):
        extract_sales_data("data/raw/invalid_file.csv")


def test_extract_record_values(tmp_path):
    csv_file = create_sample_csv(tmp_path)

    records = extract_sales_data(str(csv_file))

    first_record = records[0]

    assert first_record["transaction_id"].startswith("TXN")
    assert first_record["product_name"] != ""


def test_extract_empty_csv(tmp_path):
    csv_file = tmp_path / "empty.csv"
    csv_file.write_text("", encoding="utf-8")

    with pytest.raises(ValueError, match="empty or missing headers"):
        extract_sales_data(str(csv_file))


def test_extract_missing_columns(tmp_path):
    csv_file = tmp_path / "missing.csv"

    csv_file.write_text(
        "transaction_id,sale_date\n"
        "TXN001,2026-12-15\n",
        encoding="utf-8"
    )

    with pytest.raises(ValueError, match="Missing required columns"):
        extract_sales_data(str(csv_file))


def test_extract_duplicate_columns(tmp_path):
    csv_file = tmp_path / "duplicate.csv"

    csv_file.write_text(
        "transaction_id,sale_date,transaction_id\n"
        "TXN001,2026-12-15,TXN002\n",
        encoding="utf-8"
    )

    with pytest.raises(ValueError, match="duplicate column names"):
        extract_sales_data(str(csv_file))


def test_extract_blank_lines(tmp_path):
    csv_file = tmp_path / "blank.csv"

    csv_file.write_text(
        "transaction_id,sale_date,customer_id,product_id,"
        "product_name,category,quantity,unit_price,discount,"
        "total_amount,region,payment_method\n"
        "\n"
        "TXN001,2026-12-15,C001,P001,Laptop,Electronics,"
        "1,50000,0,50000,South,Cash\n"
        "\n",
        encoding="utf-8"
    )

    records = extract_sales_data(str(csv_file))

    assert len(records) == 1
    assert records[0]["transaction_id"] == "TXN001"
