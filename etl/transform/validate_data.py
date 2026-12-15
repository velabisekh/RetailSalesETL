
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
    seen_transaction_ids = set()

    for index, row in enumerate(records, start=1):

        # Check required fields
        for field in REQUIRED_FIELDS:
            if row.get(field) is None or row.get(field) == "":
                errors.append(f"Row {index}: Missing {field}")

        # Skip remaining checks if required fields are missing
        if any(
            row.get(field) is None or row.get(field) == ""
            for field in REQUIRED_FIELDS
        ):
            continue

        # Check duplicate transaction IDs
        transaction_id = row["transaction_id"]

        if transaction_id in seen_transaction_ids:
            errors.append(
                f"Row {index}: Duplicate transaction ID: {transaction_id}"
            )
        else:
            seen_transaction_ids.add(transaction_id)

        # Validate numeric fields
        if row["quantity"] <= 0:
            errors.append(f"Row {index}: Invalid quantity")

        if row["unit_price"] < 0:
            errors.append(f"Row {index}: Invalid unit price")

        if not 0 <= row["discount"] <= 100:
            errors.append(f"Row {index}: Invalid discount")

        if row["total_amount"] < 0:
            errors.append(f"Row {index}: Invalid total amount")

        # Validate sale date
        if not isinstance(row["sale_date"], date):
            errors.append(f"Row {index}: Invalid sale date")

    if errors:
        print("Validation failed:")
        for error in errors:
            print(error)
        return False

    print(f"Validation successful: {len(records)} records")
    return True
