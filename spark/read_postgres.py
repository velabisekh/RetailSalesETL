

import os
from dotenv import load_dotenv
from spark.spark_session import create_spark_session

load_dotenv()


def read_sales_from_postgres(spark):
    jdbc_url = (
        f"jdbc:postgresql://{os.getenv('DB_HOST')}:"
        f"{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"
    )

    connection_properties = {
        "user": os.getenv("DB_USER"),
        "password": os.getenv("DB_PASSWORD"),
        "driver": "org.postgresql.Driver",
    }

    sales_df = spark.read.jdbc(
        url=jdbc_url,
        table="public.sales",
        properties=connection_properties,
    )

    print("\nPostgreSQL Data Loaded into Spark!")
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


