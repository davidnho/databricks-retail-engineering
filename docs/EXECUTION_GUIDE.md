# Execution guide — Databricks Free Edition

## Connect Git
In Databricks Workspace, choose Create → Git folder, select GitHub, authorize if prompted, then select davidnho/databricks-retail-engineering on branch master.

## Run notebooks in order
1. 00_setup_and_generate_data.py creates catalog retail_lakehouse, schemas, landing volume, and deterministic synthetic data (200 customers, 50 products, 1,000 orders).
2. 01_bronze_ingestion.py reads CSV folders, adds lineage columns, and writes Bronze Delta tables.
3. 02_silver_transformations.py casts types, standardizes text, filters invalid rows, deduplicates orders, joins dimensions, and writes Silver tables.
4. 03_gold_analytics.py builds daily sales, product performance, and customer summary tables.
5. 04_data_quality.py runs five integrity checks and fails if any rule is violated.

If catalog creation is restricted, change CATALOG in every notebook to a catalog assigned to your workspace. Ensure schemas and the landing volume exist. Run notebook 00 before downstream notebooks.

## Query Gold
```sql
SELECT * FROM retail_lakehouse.gold.daily_sales ORDER BY order_date;
SELECT * FROM retail_lakehouse.gold.product_performance ORDER BY revenue DESC;
SELECT * FROM retail_lakehouse.gold.customer_summary ORDER BY lifetime_sales DESC;
```

Suggested dashboard: daily revenue line chart; top products and revenue by category bar charts; KPI cards for revenue, orders, units, and gross profit; top customers table.

## Local tests
```bash
python -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements-dev.txt
pytest -q
```

Troubleshooting: permission errors mean use an assigned catalog or request schema/volume privileges; missing paths mean rerun notebook 00; missing tables mean follow notebook order; missing Git changes mean refresh/pull the Git folder. These are Databricks Python source notebooks; open them from the Git folder.

Portfolio walkthrough: explain source-to-Gold flow, typing, deduplication, joins, Delta writes, business KPIs, and quality gates. State clearly that data is synthetic and this is a portfolio demonstration.
