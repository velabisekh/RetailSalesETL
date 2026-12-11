

from pyspark.sql import SparkSession
from pathlib import Path


def create_spark_session():
    project_root = Path(__file__).resolve().parent.parent
    jdbc_jar = project_root / "spark" / "jars" / "postgresql-42.7.5.jar"

    spark = (
        SparkSession.builder
        .appName("RetailSalesETL")
        .master("local[2]")
        .config("spark.driver.memory", "1g")
        .config("spark.sql.shuffle.partitions", "2")
        .config("spark.jars", str(jdbc_jar))
        .getOrCreate()
    )

    spark.sparkContext.setLogLevel("ERROR")

    print("Spark Session Created Successfully!")
    print("Spark Version:", spark.version)

    return spark


if __name__ == "__main__":
    spark = create_spark_session()

    data = [
        (1, "Laptop", 50000),
        (2, "Mobile Phone", 25000),
        (3, "Headphones", 3000),
    ]

    columns = ["id", "product_name", "price"]

    df = spark.createDataFrame(data, columns)
    df.show()

    spark.stop()


