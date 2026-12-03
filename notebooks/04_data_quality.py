# Databricks notebook source
# MAGIC %md
# MAGIC # 04 — Data quality gates
# COMMAND ----------
CATALOG="retail_lakehouse"
checks={
 "unique Silver order IDs":spark.table(f"{CATALOG}.silver.orders").groupBy("order_id").count().filter("count > 1").count()==0,
 "positive order quantities":spark.table(f"{CATALOG}.silver.orders").filter("quantity <= 0 OR quantity IS NULL").count()==0,
 "populated order dates":spark.table(f"{CATALOG}.silver.orders").filter("order_date IS NULL").count()==0,
 "non-negative Gold revenue":spark.table(f"{CATALOG}.gold.daily_sales").filter("revenue < 0").count()==0,
 "populated Gold customer keys":spark.table(f"{CATALOG}.gold.customer_summary").filter("customer_id IS NULL").count()==0}
for name,ok in checks.items(): print(("PASS" if ok else "FAIL")+" — "+name)
failed=[name for name,ok in checks.items() if not ok]
if failed: raise ValueError("Data quality failures: "+", ".join(failed))
print(f"All {len(checks)} checks passed.")
