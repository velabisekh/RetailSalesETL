from datetime import date


def clean_sales_data(records: list[dict]) -> list[dict]:
    cleaned_records = []
    seen_transactions = set()

    for row in records:
        try:
            transaction_id = row["transaction_id"].strip()

            if not transaction_id or transaction_id in seen_transactions:
                continue

            quantity = int(row["quantity"])
            unit_price = float(row["unit_price"])
            discount = float(row.get("discount") or 0)

            if quantity <= 0 or unit_price < 0:
                continue

            if not 0 <= discount <= 100:
                continue

            sale_date = date.fromisoformat(row["sale_date"].strip())

            total_amount = round(
                quantity * unit_price * (1 - discount / 100), 2
            )

            cleaned_records.append({
                "transaction_id": transaction_id,
                "sale_date": sale_date,
                "customer_id": row["customer_id"].strip(),
                "product_id": row["product_id"].strip(),
                "product_name": row["product_name"].strip(),
                "category": row["category"].strip(),
                "quantity": quantity,
                "unit_price": unit_price,
                "discount": discount,
                "total_amount": total_amount,
                "region": row["region"].strip(),
                "payment_method": row["payment_method"].strip(),
            })

            seen_transactions.add(transaction_id)

        except (ValueError, KeyError, TypeError):
            continue

    print(f"Cleaned records: {len(cleaned_records)}")
    print(f"Rejected records: {len(records) - len(cleaned_records)}")

    return cleaned_records
