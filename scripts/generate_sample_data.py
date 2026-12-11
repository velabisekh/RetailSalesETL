import csv
import random
from datetime import date, timedelta
from pathlib import Path

random.seed(42)

OUTPUT_FILE = Path("data/raw/sales_data.csv")

products = [
    ("P001", "Laptop", "Electronics", 55000),
    ("P002", "Mobile Phone", "Electronics", 25000),
    ("P003", "Headphones", "Electronics", 2500),
    ("P004", "Office Chair", "Furniture", 6500),
    ("P005", "Desk", "Furniture", 8500),
    ("P006", "Notebook", "Stationery", 100),
    ("P007", "Pen Pack", "Stationery", 150),
    ("P008", "Backpack", "Accessories", 1800),
    ("P009", "Wrist Watch", "Accessories", 3500),
    ("P010", "Water Bottle", "Accessories", 500),
]

regions = ["North", "South", "East", "West"]
payment_methods = ["Cash", "Credit Card", "Debit Card", "UPI"]

OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

with OUTPUT_FILE.open("w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow([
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
    ])

    start_date = date(2026, 1, 1)

    for i in range(1, 101):
        product = random.choice(products)
        product_id, product_name, category, unit_price = product

        quantity = random.randint(1, 5)
        discount = random.choice([0, 0, 5, 10, 15])
        total_amount = round(
            quantity * unit_price * (1 - discount / 100), 2
        )

        sale_date = start_date + timedelta(days=random.randint(0, 343))

        writer.writerow([
            f"TXN{i:04d}",
            sale_date.isoformat(),
            f"CUST{random.randint(1, 30):03d}",
            product_id,
            product_name,
            category,
            quantity,
            unit_price,
            discount,
            total_amount,
            random.choice(regions),
            random.choice(payment_methods),
        ])

print(f"Successfully generated 100 sales records: {OUTPUT_FILE}")
