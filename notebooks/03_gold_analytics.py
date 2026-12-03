# Databricks notebook source
# COMMAND ----------
# Retail Medallion Pipeline - Gold business aggregates

from pyspark.sql import functions as F

CATALOG = "workspace"
SCHEMA = "retail_demo"
SILVER = f"{CATALOG}.{SCHEMA}.silver_transactions"
GOLD_PRODUCT = f"{CATALOG}.{SCHEMA}.gold_product_sales"
GOLD_MONTHLY = f"{CATALOG}.{SCHEMA}.gold_monthly_sales"

silver_df = spark.table(SILVER)

product_sales = (
    silver_df
    .groupBy("product", "category")
    .agg(
        F.sum("quantity").alias("units_sold"),
        F.round(F.sum("total_amount"), 2).alias("total_revenue"),
        F.countDistinct("transaction_id").alias("transaction_count")
    )
    .orderBy(F.desc("total_revenue"))
)

monthly_sales = (
    silver_df
    .withColumn("sales_month", F.date_format("transaction_date", "yyyy-MM"))
    .groupBy("sales_month")
    .agg(
        F.round(F.sum("total_amount"), 2).alias("monthly_revenue"),
        F.countDistinct("transaction_id").alias("total_transactions")
    )
    .orderBy("sales_month")
)

for dataframe, table_name in [
    (product_sales, GOLD_PRODUCT),
    (monthly_sales, GOLD_MONTHLY),
]:
    (dataframe.write
        .format("delta")
        .mode("overwrite")
        .option("overwriteSchema", "true")
        .saveAsTable(table_name))

print("Gold tables created:")
print(GOLD_PRODUCT)
print(GOLD_MONTHLY)
display(spark.table(GOLD_PRODUCT))
display(spark.table(GOLD_MONTHLY))
