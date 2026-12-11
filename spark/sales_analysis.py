

from pyspark.sql import functions as F
from spark.spark_session import create_spark_session
from spark.read_postgres import read_sales_from_postgres


def analyze_sales():
    spark = create_spark_session()

    try:
        sales_df = read_sales_from_postgres(spark)

        # Category-wise Sales Analysis
        print("\n===== CATEGORY WISE SALES =====")

        category_sales = (
            sales_df.groupBy("category")
            .agg(
                F.count("*").alias("total_transactions"),
                F.sum("quantity").alias("total_quantity"),
                F.sum("total_amount").alias("total_revenue"),
                F.round(F.avg("total_amount"), 2).alias("average_sales")
            )
            .orderBy(F.desc("total_revenue"))
        )

        category_sales.show(truncate=False)

        # Region-wise Sales Analysis
        print("\n===== REGION WISE SALES =====")

        region_sales = (
            sales_df.groupBy("region")
            .agg(
                F.count("*").alias("total_transactions"),
                F.sum("total_amount").alias("total_revenue")
            )
            .orderBy(F.desc("total_revenue"))
        )

        region_sales.show(truncate=False)
       
        # Monthly Sales Analysis
        print("\n===== MONTHLY SALES ANALYSIS =====")

        monthly_sales = (
            sales_df
            .withColumn("sale_month", F.date_format("sale_date", "yyyy-MM"))
            .groupBy("sale_month")
            .agg(
                F.count("*").alias("total_transactions"),
                F.sum("quantity").alias("total_quantity"),
                F.sum("total_amount").alias("total_revenue"),
                F.round(F.avg("total_amount"), 2).alias("average_sales")
            )
            .orderBy("sale_month")
        )
        monthly_sales.show(12, truncate=False)

        # Product-wise Sales Analysis
        print("\n===== PRODUCT WISE SALES ANALYSIS =====")

        product_sales = (
            sales_df
            .groupBy("product_id", "product_name", "category")
            .agg(
                F.count("*").alias("total_transactions"),
                F.sum("quantity").alias("total_quantity"),
                F.sum("total_amount").alias("total_revenue"),
                F.round(F.avg("total_amount"), 2).alias("average_sales")
            )
            .orderBy(F.desc("total_revenue"))
        )
        product_sales.show(20, truncate=False)


        # Payment Method Analysis
        print("\n===== PAYMENT METHOD ANALYSIS =====")

        payment_sales = (
            sales_df
            .groupBy("payment_method")
            .agg(
                F.count("*").alias("total_transactions"),
                F.sum("quantity").alias("total_quantity"),
                F.sum("total_amount").alias("total_revenue"),
                F.round(F.avg("total_amount"), 2).alias("average_sales")
            )
            .orderBy(F.desc("total_revenue"))
        )

        payment_sales.show(truncate=False)


        # Export Analytics Results
        print("\n===== EXPORTING ANALYTICS RESULTS =====")

        output_path = "data/processed"

        category_sales.coalesce(1).write.mode("overwrite").option(
            "header", True
        ).csv(f"{output_path}/category_sales")

        region_sales.coalesce(1).write.mode("overwrite").option(
            "header", True
        ).csv(f"{output_path}/region_sales")

        monthly_sales.coalesce(1).write.mode("overwrite").option(
            "header", True
        ).csv(f"{output_path}/monthly_sales")

        product_sales.coalesce(1).write.mode("overwrite").option(
            "header", True
        ).csv(f"{output_path}/product_sales")

        payment_sales.coalesce(1).write.mode("overwrite").option(
            "header", True
        ).csv(f"{output_path}/payment_sales")

        print("All analytics CSV files exported successfully!")

    finally:
        spark.stop()


if __name__ == "__main__":
    analyze_sales()


