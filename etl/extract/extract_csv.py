import csv
from pathlib import Path


def extract_sales_data(file_path: str) -> list[dict]:
    """
    Extract retail sales records from a CSV file.
    """
    csv_path = Path(file_path)

    if not csv_path.exists():
        raise FileNotFoundError(f"CSV file not found: {csv_path}")

    with csv_path.open("r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames:
            raise ValueError("CSV file is empty or missing headers")

        records = list(reader)

    print(f"Extracted {len(records)} sales records")

    return records


if __name__ == "__main__":
    data = extract_sales_data("data/raw/sales_data.csv")

    print("\nFirst 3 records:")
    for record in data[:3]:
        print(record)
