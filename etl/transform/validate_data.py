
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

        # Validate numeric field types
        numeric_fields = [
            "quantity",
            "unit_price",
            "discount",
            "total_amount",
        ]

        if not all(
            isinstance(row[field], (int, float))
            and not isinstance(row[field], bool)
            for field in numeric_fields
        ):
            errors.append(f"Row {index}: Invalid numeric field")
            continue

        # Validate numeric values
        if row["quantity"] <= 0:
            errors.append(f"Row {index}: Invalid quantity")

        if row["unit_price"] < 0:
            errors.append(f"Row {index}: Invalid unit price")

        if not 0 <= row["discount"] <= 100:
            errors.append(f"Row {index}: Invalid discount")

        if row["total_amount"] < 0:
            errors.append(f"Row {index}: Invalid total amount")

        # Validate total amount calculation
        if (
            row["quantity"] > 0
            and row["unit_price"] >= 0
            and 0 <= row["discount"] <= 100
        ):
            expected_total = round(
                row["quantity"]
                * row["unit_price"]
                * (1 - row["discount"] / 100),
                2
            )

            if abs(row["total_amount"] - expected_total) > 0.01:
                errors.append(
                    f"Row {index}: Incorrect total amount. "
                    f"Expected {expected_total}, "
                    f"got {row['total_amount']}"
                )

        # Validate sale date
        if not isinstance(row["sale_date"], date):
            errors.append(f"Row {index}: Invalid sale date")

    # Display validation results
    if errors:
        print("Validation failed:")
        for error in errors:
            print(error)
        return False

    print(f"Validation successful: {len(records)} records")
    return True
