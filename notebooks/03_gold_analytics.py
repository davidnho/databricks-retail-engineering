# Databricks notebook source
# MAGIC %md
# MAGIC # 03 — Gold analytics
# COMMAND ----------
CATALOG="retail_lakehouse"
from pyspark.sql import functions as F
d=spark.table(f"{CATALOG}.silver.order_details")
sales=d.filter(F.col("status").isin("COMPLETED","SHIPPED"))
daily=sales.groupBy("order_date").agg(F.sum("gross_sales").alias("revenue"),F.countDistinct("order_id").alias("order_count"),F.sum("quantity").alias("units_sold"),F.sum("gross_profit").alias("gross_profit")).withColumn("average_order_value",F.round(F.col("revenue")/F.col("order_count"),2))
products=sales.groupBy("product_id","product_name","category").agg(F.sum("gross_sales").alias("revenue"),F.sum("quantity").alias("units_sold"),F.sum("gross_profit").alias("gross_profit"),F.countDistinct("order_id").alias("order_count"))
customers=sales.groupBy("customer_id","customer_name","email","region").agg(F.countDistinct("order_id").alias("order_count"),F.sum("gross_sales").alias("lifetime_sales"),F.sum("quantity").alias("units_purchased"),F.max("order_date").alias("last_order_date")).withColumn("average_order_value",F.round(F.col("lifetime_sales")/F.col("order_count"),2))
for name,df in [("daily_sales",daily),("product_performance",products),("customer_summary",customers)]:
 df.write.format("delta").mode("overwrite").option("overwriteSchema","true").saveAsTable(f"{CATALOG}.gold.{name}")
 print(name,df.count())
display(daily.orderBy("order_date"))
display(products.orderBy(F.desc("revenue")).limit(20))
display(customers.orderBy(F.desc("lifetime_sales")).limit(20))
