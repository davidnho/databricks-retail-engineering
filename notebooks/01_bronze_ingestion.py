# Databricks notebook source
# COMMAND ----------
# Retail Medallion Pipeline - Bronze ingestion
# Run this notebook in a Databricks Free Edition workspace.

from pyspark.sql import functions as F
from pyspark.sql.types import (
    StructType, StructField, IntegerType, StringType, DoubleType
)

# Unity Catalog schema. In Free Edition, the workspace catalog is commonly available.
CATALOG = "workspace"
SCHEMA = "retail_demo"
TARGET = f"{CATALOG}.{SCHEMA}.bronze_transactions"

spark.sql(f"CREATE SCHEMA IF NOT EXISTS {CATALOG}.{SCHEMA}")

schema = StructType([
    StructField("transaction_id", IntegerType(), False),
    StructField("transaction_date", StringType(), True),
    StructField("customer_id", IntegerType(), True),
    StructField("product", StringType(), True),
    StructField("category", StringType(), True),
    StructField("quantity", IntegerType(), True),
    StructField("unit_price", DoubleType(), True),
])

rows = [
    (1, "2026-01-01", 101, "Laptop", "Electronics", 2, 750.00),
    (2, "2026-01-02", 102, "Mouse", "Accessories", 5, 25.00),
    (3, "2026-01-03", 103, "Keyboard", "Accessories", 3, 45.00),
    (4, "2026-01-04", 101, "Monitor", "Electronics", 2, 220.00),
    (5, "2026-01-05", 104, "Desk", "Furniture", 1, 180.00),
    (6, "2026-01-06", 102, "Laptop", "Electronics", 1, 750.00),
    (7, "2026-01-07", 105, "Mouse", "Accessories", 4, 25.00),
    (8, "2026-01-08", 103, "Chair", "Furniture", 2, 120.00),
    (9, "2026-01-09", 106, "Monitor", "Electronics", 1, 220.00),
    (10, "2026-01-10", 101, "Keyboard", "Accessories", 2, 45.00),
]

source_df = spark.createDataFrame(rows, schema)
bronze_df = source_df.withColumn("ingestion_timestamp", F.current_timestamp())

(bronze_df.write
    .format("delta")
    .mode("overwrite")
    .option("overwriteSchema", "true")
    .saveAsTable(TARGET))

loaded = spark.table(TARGET)
assert loaded.count() == 10, "Expected 10 Bronze records"

print(f"Bronze table created: {TARGET}")
print(f"Rows loaded: {loaded.count()}")
display(loaded)
