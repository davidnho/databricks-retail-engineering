# Databricks notebook run order

Run these notebooks from this Git folder on branch `master`, in numeric order:

1. `00_setup_and_generate_data.py`
2. `01_bronze_ingestion.py`
3. `02_silver_transformations.py`
4. `03_gold_analytics.py`
5. `04_data_quality.py`

## Important: use the project-specific Silver notebook

The correct Silver notebook is `02_silver_transformations.py`. Its catalog is `retail_lakehouse`, and its Bronze inputs are:

- `retail_lakehouse.bronze.orders`
- `retail_lakehouse.bronze.customers`
- `retail_lakehouse.bronze.products`

Do not run an older notebook that references `workspace.retail_demo.bronze_transactions`, `transaction_id`, or `total_amount`. Those names belong to a different sample project and are not created by this repository.

If an old notebook is open in a Databricks tab, close it. Refresh/pull the Git folder on branch `master`, then open this exact file from the Git folder tree.
