# Databricks notebook source
# MAGIC %md
# MAGIC # 00 — Setup and generate synthetic retail data
# MAGIC Creates a Unity Catalog schema/volume and deterministic CSV source files.

# COMMAND ----------
CATALOG = "retail_lakehouse"
BRONZE_SCHEMA = "bronze"
SILVER_SCHEMA = "silver"
GOLD_SCHEMA = "gold"
LANDING = f"/Volumes/{CATALOG}/{BRONZE_SCHEMA}/landing"

# COMMAND ----------
spark.sql(f"CREATE CATALOG IF NOT EXISTS {CATALOG}")
spark.sql(f"CREATE SCHEMA IF NOT EXISTS {CATALOG}.{BRONZE_SCHEMA}")
spark.sql(f"CREATE SCHEMA IF NOT EXISTS {CATALOG}.{SILVER_SCHEMA}")
spark.sql(f"CREATE SCHEMA IF NOT EXISTS {CATALOG}.{GOLD_SCHEMA}")
spark.sql(f"CREATE VOLUME IF NOT EXISTS {CATALOG}.{BRONZE_SCHEMA}.landing")

# COMMAND ----------
from datetime import date, timedelta
from random import Random

rng = Random(42)
customers = [
    (f"C{i:04d}", f"Customer {i}", f"customer{i}@example.com", ["North", "South", "East", "West"][i % 4], date(2023, 1, 1) + timedelta(days=i * 3))
    for i in range(1, 201)
]
products = [
    (f"P{i:03d}", f"Product {i}", ["Electronics", "Home", "Apparel", "Grocery", "Sports"][i % 5], round(8 + i * 2.35, 2), round(4 + i * 1.1, 2))
    for i in range(1, 51)
]
orders = []
for i in range(1, 1001):
    customer = rng.choice(customers)
    product = rng.choice(products)
    quantity = rng.randint(1, 5)
    order_date = date(2024, 1, 1) + timedelta(days=rng.randint(0, 364))
    status = rng.choices(["COMPLETED", "SHIPPED", "CANCELLED", "RETURNED"], weights=[70, 18, 8, 4])[0]
    orders.append((f"O{i:05d}", customer[0], product[0], order_date.isoformat(), quantity, product[3], status))

# COMMAND ----------
def write_csv(rows, columns, filename):
    df = spark.createDataFrame(rows, columns)
    (df.coalesce(1).write.mode("overwrite").option("header", True).csv(f"{LANDING}/{filename}"))

write_csv(customers, ["customer_id", "customer_name", "email", "region", "signup_date"], "customers")
write_csv(products, ["product_id", "product_name", "category", "unit_price", "unit_cost"], "products")
write_csv(orders, ["order_id", "customer_id", "product_id", "order_date", "quantity", "unit_price", "status"], "orders")

print(f"Generated {len(customers)} customers, {len(products)} products, and {len(orders)} orders.")
print(f"Landing path: {LANDING}")
