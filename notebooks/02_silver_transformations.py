# Databricks notebook source
# MAGIC %md
# MAGIC # 02 — Silver transformations
# COMMAND ----------
CATALOG="retail_lakehouse"
from pyspark.sql import functions as F
from pyspark.sql.window import Window
o=spark.table(f"{CATALOG}.bronze.orders"); c=spark.table(f"{CATALOG}.bronze.customers"); p=spark.table(f"{CATALOG}.bronze.products")
orders=(o.withColumn("order_date",F.to_date("order_date")).withColumn("quantity",F.col("quantity").cast("int")).withColumn("unit_price",F.col("unit_price").cast("decimal(12,2)")).withColumn("status",F.upper(F.trim("status"))).filter("order_id IS NOT NULL AND customer_id IS NOT NULL AND product_id IS NOT NULL").filter("order_date IS NOT NULL AND quantity > 0 AND unit_price >= 0"))
w=Window.partitionBy("order_id").orderBy(F.col("_ingested_at").desc())
orders=orders.withColumn("_rn",F.row_number().over(w)).filter("_rn=1").drop("_rn")
customers=c.withColumn("email",F.lower(F.trim("email"))).withColumn("region",F.initcap(F.trim("region"))).dropDuplicates(["customer_id"]).filter("customer_id IS NOT NULL")
products=p.withColumn("category",F.initcap(F.trim("category"))).withColumn("unit_price",F.col("unit_price").cast("decimal(12,2)")).withColumn("unit_cost",F.col("unit_cost").cast("decimal(12,2)")).dropDuplicates(["product_id"]).filter("product_id IS NOT NULL")
details=(orders.alias("o").join(customers.alias("c"),"customer_id","inner").join(products.alias("p"),"product_id","inner").withColumn("gross_sales",(F.col("o.quantity")*F.col("o.unit_price")).cast("decimal(14,2)")).withColumn("gross_profit",((F.col("o.unit_price")-F.col("p.unit_cost"))*F.col("o.quantity")).cast("decimal(14,2)")).select("order_id","order_date","customer_id","customer_name","email","region","product_id","product_name","category","quantity","o.unit_price","unit_cost","status","gross_sales","gross_profit","_ingested_at"))
for name,df in [("orders",orders),("customers",customers),("products",products),("order_details",details)]:
 df.write.format("delta").mode("overwrite").option("overwriteSchema","true").saveAsTable(f"{CATALOG}.silver.{name}"); print(name,df.count())
display(details.limit(10))
