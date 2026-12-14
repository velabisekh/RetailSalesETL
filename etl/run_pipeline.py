
import asyncio

from etl.extract.extract_csv import extract_sales_data
from etl.transform.clean_sales import clean_sales_data
from etl.transform.validate_data import validate_sales_data
from etl.load.load_postgres import load_sales_data


def run_pipeline():
    print("Starting Retail Sales ETL Pipeline")

    # 1. Extract
    raw_records = extract_sales_data("data/raw/sales_data.csv")

    # 2. Transform
    cleaned_records = clean_sales_data(raw_records)

    # 3. Validate
    if not validate_sales_data(cleaned_records):
        raise ValueError("Sales data validation failed")

    # 4. Load
    asyncio.run(load_sales_data(cleaned_records))

    print("Retail Sales ETL Pipeline completed successfully!")


if __name__ == "__main__":
    run_pipeline()

