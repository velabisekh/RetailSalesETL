

# import os
# from dotenv import load_dotenv
# from spark.spark_session import create_spark_session

# load_dotenv()


# def read_sales_from_postgres(spark):
#     jdbc_url = (
#         f"jdbc:postgresql://{os.getenv('DB_HOST')}:"
#         f"{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"
#     )

#     connection_properties = {
#         "user": os.getenv("DB_USER"),
#         "password": os.getenv("DB_PASSWORD"),
#         "driver": "org.postgresql.Driver",
#     }

#     sales_df = spark.read.jdbc(
#         url=jdbc_url,
#         table="public.sales",
#         properties=connection_properties,
#     )

#     print("\nPostgreSQL Data Loaded into Spark!")
#     print("Total Records:", sales_df.count())

#     print("\nSales Schema:")
#     sales_df.printSchema()

#     print("\nFirst 5 Records:")
#     sales_df.show(5, truncate=False)

#     return sales_df


# if __name__ == "__main__":
#     spark = create_spark_session()

#     try:
#         read_sales_from_postgres(spark)
#     finally:
#         spark.stop()


import os
from pathlib import Path
from urllib.parse import urlparse

from dotenv import load_dotenv
from spark.spark_session import create_spark_session


load_dotenv(
    dotenv_path=Path(__file__).resolve().parent.parent / ".env",
    override=True
)


def read_sales_from_postgres(spark):

    database_url = os.getenv("DATABASE_URL")

    if not database_url:
        raise ValueError("DATABASE_URL is missing from environment")

    parsed_url = urlparse(database_url)

    host = parsed_url.hostname
    port = parsed_url.port or 5432
    database = parsed_url.path.lstrip("/")
    username = parsed_url.username
    password = parsed_url.password

    endpoint_id = host.split(".")[0]

    jdbc_url = (
        f"jdbc:postgresql://{host}:{port}/{database}"
        f"?sslmode=require&options=endpoint%3D{endpoint_id}"
    )

    connection_properties = {
        "user": username,
        "password": password,
        "driver": "org.postgresql.Driver",
    }

    sales_df = spark.read.jdbc(
        url=jdbc_url,
        table="public.sales",
        properties=connection_properties,
    )

    print("\nNeon PostgreSQL Data Loaded into Spark!")
    print("Total Records:", sales_df.count())

    print("\nSales Schema:")
    sales_df.printSchema()

    print("\nFirst 5 Records:")
    sales_df.show(5, truncate=False)

    return sales_df


if __name__ == "__main__":
    spark = create_spark_session()

    try:
        read_sales_from_postgres(spark)
    finally:
        spark.stop()



