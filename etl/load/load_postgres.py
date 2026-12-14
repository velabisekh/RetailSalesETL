# import asyncio
# import asyncpg
# import os
# from dotenv import load_dotenv

# load_dotenv()


# async def load_sales_data(records: list[dict]):
#     # conn = await asyncpg.connect(
#     #     host=os.getenv("DB_HOST", "localhost"),
#     #     port=int(os.getenv("DB_PORT", "5432")),
#     #     user=os.getenv("DB_USER"),
#     #     password=os.getenv("DB_PASSWORD"),
#     #     database=os.getenv("DB_NAME"),
#     # )

#     database_url = os.getenv("DATABASE_URL")

#     if database_url:
#         conn = await asyncpg.connect(
#             dsn=database_url,
#             ssl="require"
#         )
#     else:
#         conn = await asyncpg.connect(
#             host=os.getenv("DB_HOST", "localhost"),
#             port=int(os.getenv("DB_PORT", "5432")),
#             user=os.getenv("DB_USER"),
#             password=os.getenv("DB_PASSWORD"),
#             database=os.getenv("DB_NAME"),
#             ssl=os.getenv("DB_SSL", "prefer")
#         )

#     try:
#         query = """
#             INSERT INTO public.sales (
#                 transaction_id, sale_date, customer_id,
#                 product_id, product_name, category,
#                 quantity, unit_price, discount,
#                 total_amount, region, payment_method
#             )
#             VALUES (
#                 $1, $2, $3, $4, $5, $6,
#                 $7, $8, $9, $10, $11, $12
#             )
#             ON CONFLICT (transaction_id) DO NOTHING
#         """

#         values = [
#             (
#                 row["transaction_id"],
#                 row["sale_date"],
#                 row["customer_id"],
#                 row["product_id"],
#                 row["product_name"],
#                 row["category"],
#                 row["quantity"],
#                 row["unit_price"],
#                 row["discount"],
#                 row["total_amount"],
#                 row["region"],
#                 row["payment_method"],
#             )
#             for row in records
#         ]

#         await conn.executemany(query, values)
#         print(f"Successfully processed {len(records)} records")

#     finally:
#         await conn.close()


# if __name__ == "__main__":
#     from etl.extract.extract_csv import extract_sales_data
#     from etl.transform.clean_sales import clean_sales_data
#     from etl.transform.validate_data import validate_sales_data

#     raw_data = extract_sales_data("data/raw/sales_data.csv")
#     clean_data = clean_sales_data(raw_data)

#     if validate_sales_data(clean_data):
#         asyncio.run(load_sales_data(clean_data))


import asyncio
import os
import asyncpg

from pathlib import Path
from dotenv import load_dotenv

load_dotenv(
    dotenv_path=Path(__file__).resolve().parents[2] / ".env",
    override=True
)


async def load_sales_data(records: list[dict]):
    """Load sales records into Neon PostgreSQL."""

    database_url = os.getenv("DATABASE_URL")

    if not database_url:
        raise ValueError("DATABASE_URL is missing from environment")

    conn = await asyncpg.connect(
        dsn=database_url,
        ssl="require"
    )

    try:
        query = """
            INSERT INTO public.sales (
                transaction_id, sale_date, customer_id,
                product_id, product_name, category,
                quantity, unit_price, discount,
                total_amount, region, payment_method
            )
            VALUES (
                $1, $2, $3, $4, $5, $6,
                $7, $8, $9, $10, $11, $12
            )
            ON CONFLICT (transaction_id) DO NOTHING
        """

        values = [
            (
                row["transaction_id"],
                row["sale_date"],
                row["customer_id"],
                row["product_id"],
                row["product_name"],
                row["category"],
                row["quantity"],
                row["unit_price"],
                row["discount"],
                row["total_amount"],
                row["region"],
                row["payment_method"],
            )
            for row in records
        ]

        await conn.executemany(query, values)
        print(f"Successfully processed {len(records)} records")

    finally:
        await conn.close()


if __name__ == "__main__":
    from etl.extract.extract_csv import extract_sales_data
    from etl.transform.clean_sales import clean_sales_data
    from etl.transform.validate_data import validate_sales_data

    raw_data = extract_sales_data("data/raw/sales_data.csv")
    clean_data = clean_sales_data(raw_data)

    if validate_sales_data(clean_data):
        asyncio.run(load_sales_data(clean_data))
