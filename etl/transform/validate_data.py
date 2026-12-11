from datetime import date


REQUIRED_FIELDS = [
    "transaction_id",
    "sale_date",
    "product_id",
    "product_name",
    "quantity",
    "unit_price",
    "discount",
    "total_amount",
]


def validate_sales_data(records: list[dict]) -> bool:
    errors = []

    for index, row in enumerate(records, start=1):
        for field in REQUIRED_FIELDS:
            if row.get(field) is None or row.get(field) == "":
                errors.append(f"Row {index}: Missing {field}")

        if row["quantity"] <= 0:
            errors.append(f"Row {index}: Invalid quantity")

        if row["unit_price"] < 0:
            errors.append(f"Row {index}: Invalid unit price")

        if not 0 <= row["discount"] <= 100:
            errors.append(f"Row {index}: Invalid discount")

        if row["total_amount"] < 0:
            errors.append(f"Row {index}: Invalid total amount")

        if not isinstance(row["sale_date"], date):
            errors.append(f"Row {index}: Invalid sale date")

    if errors:
        print("Validation failed:")
        for error in errors:
            print(error)
        return False

    print(f"Validation successful: {len(records)} records")
    return True
