# Databricks notebook source
# MAGIC %md
# MAGIC # 00 — Setup and generate synthetic retail data
# COMMAND ----------
CATALOG = "retail_lakehouse"
LANDING = f"/Volumes/{CATALOG}/bronze/landing"
spark.sql(f"CREATE CATALOG IF NOT EXISTS {CATALOG}")
for schema in ["bronze","silver","gold"]:
    spark.sql(f"CREATE SCHEMA IF NOT EXISTS {CATALOG}.{schema}")
spark.sql(f"CREATE VOLUME IF NOT EXISTS {CATALOG}.bronze.landing")
# COMMAND ----------
from datetime import date,timedelta
from random import Random
rng=Random(42)
customers=[(f"C{i:04d}",f"Customer {i}",f"customer{i}@example.com",["North","South","East","West"][i%4],(date(2023,1,1)+timedelta(days=i*3)).isoformat()) for i in range(1,201)]
products=[(f"P{i:03d}",f"Product {i}",["Electronics","Home","Apparel","Grocery","Sports"][i%5],round(8+i*2.35,2),round(4+i*1.1,2)) for i in range(1,51)]
orders=[]
for i in range(1,1001):
 c=rng.choice(customers); p=rng.choice(products); q=rng.randint(1,5)
 d=(date(2024,1,1)+timedelta(days=rng.randint(0,364))).isoformat()
 s=rng.choices(["COMPLETED","SHIPPED","CANCELLED","RETURNED"],[70,18,8,4])[0]
 orders.append((f"O{i:05d}",c[0],p[0],d,q,p[3],s))
# COMMAND ----------
def write_csv(rows,cols,name):
 spark.createDataFrame(rows,cols).coalesce(1).write.mode("overwrite").option("header",True).csv(f"{LANDING}/{name}")
write_csv(customers,["customer_id","customer_name","email","region","signup_date"],"customers")
write_csv(products,["product_id","product_name","category","unit_price","unit_cost"],"products")
write_csv(orders,["order_id","customer_id","product_id","order_date","quantity","unit_price","status"],"orders")
print(f"Generated 200 customers, 50 products, 1000 orders at {LANDING}")
