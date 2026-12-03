# Databricks notebook source
# MAGIC %md
# MAGIC # 01 — Bronze ingestion
# COMMAND ----------
CATALOG="retail_lakehouse"
LANDING=f"/Volumes/{CATALOG}/bronze/landing"
from pyspark.sql import functions as F
def load_bronze(name):
 return (spark.read.option("header",True).option("inferSchema",True).csv(f"{LANDING}/{name}")
  .withColumn("_ingested_at",F.current_timestamp()).withColumn("_source_file",F.col("_metadata.file_path")))
for name in ["orders","customers","products"]:
 df=load_bronze(name)
 df.write.format("delta").mode("overwrite").option("overwriteSchema","true").saveAsTable(f"{CATALOG}.bronze.{name}")
 print(name,df.count())
display(spark.table(f"{CATALOG}.bronze.orders").limit(10))
