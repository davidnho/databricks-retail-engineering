# Databricks notebook source
# COMMAND ----------
# Retail Medallion Pipeline - Silver transformation

from pyspark.sql import functions as F

CATALOG = "workspace"
SCHEMA = "retail_demo"
BRONZE = f"{CATALOG}.{SCHEMA}.bronze_transactions"
SILVER = f"{CATALOG}.{SCHEMA}.silver_transactions"

bronze_df = spark.table(BRONZE)

silver_df = (
    bronze_df
    .dropDuplicates(["transaction_id"])
    .filter(F.col("transaction_id").isNotNull())
    .filter(F.col("quantity") > 0)
    .filter(F.col("unit_price") >= 0)
    .filter(F.col("customer_id").isNotNull())
    .withColumn("transaction_date", F.to_date("transaction_date"))
    .withColumn("product", F.initcap(F.trim("product")))
    .withColumn("category", F.initcap(F.trim("category")))
    .withColumn(
        "total_amount",
        F.round(F.col("quantity") * F.col("unit_price"), 2)
    )
)

(silver_df.write
    .format("delta")
    .mode("overwrite")
    .option("overwriteSchema", "true")
    .saveAsTable(SILVER))

result = spark.table(SILVER)
assert result.filter(F.col("transaction_date").isNull()).count() == 0
assert result.filter(F.col("total_amount").isNull()).count() == 0

print(f"Silver table created: {SILVER}")
print(f"Valid rows: {result.count()}")
display(result.orderBy("transaction_id"))
