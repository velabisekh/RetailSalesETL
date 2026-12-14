
import csv
import random
from datetime import date
from pathlib import Path

OUTPUT_FILE = Path("data/raw/sales_data.csv")

PRODUCTS = [
    ("P001", "Laptop", "Electronics", 50000),
    ("P002", "Mobile Phone", "Electronics", 25000),
    ("P003", "Headphones", "Electronics", 3000),
    ("P004", "Office Chair", "Furniture", 7500),
    ("P005", "Desk", "Furniture", 12000),
    ("P006", "Notebook", "Stationery", 100),
    ("P007", "Pen Pack", "Stationery", 150),
    ("P008", "Backpack", "Accessories", 1200),
    ("P009", "Wrist Watch", "Accessories", 2500),
    ("P010", "Water Bottle", "Accessories", 350),
]

REGIONS = ["North", "South", "East", "West"]
PAYMENT_METHODS = ["Cash", "UPI", "Debit Card", "Credit Card"]


def generate_daily_sales():
    today = date.today()
    rng = random.Random(today.isoformat())

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    records = []

    for number in range(1, 11):
        product = rng.choice(PRODUCTS)
        product_id, product_name, category, unit_price = product

        quantity = rng.randint(1, 5)
        discount = rng.choice([0, 5, 10, 15])

        records.append({
            "transaction_id": f"GEN-{today:%Y%m%d}-{number:03d}",
            "sale_date": today.isoformat(),
            "customer_id": f"C{rng.randint(101, 150):03d}",
            "product_id": product_id,
            "product_name": product_name,
            "category": category,
            "quantity": quantity,
            "unit_price": unit_price,
            "discount": discount,
            "total_amount": round(quantity * unit_price * (1 - discount / 100), 2),
            "region": rng.choice(REGIONS),
            "payment_method": rng.choice(PAYMENT_METHODS),
        })

    fieldnames = [
        "transaction_id", "sale_date", "customer_id",
        "product_id", "product_name", "category",
        "quantity", "unit_price", "discount","total_amount",
        "region", "payment_method",
    ]

    existing_ids = set()

    if OUTPUT_FILE.exists():
        with OUTPUT_FILE.open("r", encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file)
            existing_ids = {
                row["transaction_id"] for row in reader
            }

    records = [
        row for row in records
        if row["transaction_id"] not in existing_ids
    ]

    if not records:
        print("Today's sales records already exist. Skipping generation.")
        return

    file_exists = OUTPUT_FILE.exists() and OUTPUT_FILE.stat().st_size > 0

    with OUTPUT_FILE.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        if not file_exists:
            writer.writeheader()

        writer.writerows(records)

    print(f"Generated {len(records)} daily sales records.")
    print(f"Date: {today}")
    print(f"CSV file: {OUTPUT_FILE}")


if __name__ == "__main__":
    generate_daily_sales()

