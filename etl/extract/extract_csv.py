
import csv
from pathlib import Path


REQUIRED_COLUMNS = [
    "transaction_id",
    "sale_date",
    "customer_id",
    "product_id",
    "product_name",
    "category",
    "quantity",
    "unit_price",
    "discount",
    "total_amount",
    "region",
    "payment_method",
]


def extract_sales_data(file_path: str) -> list[dict]:
    """
    Extract retail sales records from a CSV file.
    """

    csv_path = Path(file_path)

    # Check CSV file existence
    if not csv_path.exists():
        raise FileNotFoundError(
            f"CSV file not found: {csv_path}"
        )

    with csv_path.open(
        "r",
        encoding="utf-8-sig",
        newline=""
    ) as file:

        reader = csv.DictReader(file)

        # Check headers
        if not reader.fieldnames:
            raise ValueError(
                "CSV file is empty or missing headers"
            )

        # Remove whitespace from column names
        headers = [
            header.strip() if header else ""
            for header in reader.fieldnames
        ]

        # Check duplicate columns
        if len(headers) != len(set(headers)):
            raise ValueError(
                "CSV contains duplicate column names"
            )

        # Check missing required columns
        missing_columns = [
            column
            for column in REQUIRED_COLUMNS
            if column not in headers
        ]

        if missing_columns:
            raise ValueError(
                f"Missing required columns: {missing_columns}"
            )

        reader.fieldnames = headers

        # Extract records
        records = list(reader)

    print(f"Extracted {len(records)} sales records")

    return records


if __name__ == "__main__":
    data = extract_sales_data(
        "data/raw/sales_data.csv"
    )

    print("\nFirst 3 records:")
    for record in data[:3]:
        print(record)
