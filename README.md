# Retail Lakehouse Engineering — Databricks

A portfolio-ready retail data engineering project built with **Databricks Free Edition, PySpark, Delta Lake, and Unity Catalog**. It demonstrates a Medallion Architecture from synthetic raw retail transactions through analytics-ready Gold tables.

## Architecture

```text
Synthetic retail CSV data
        |
        v
  Landing volume
        |
        v
  BRONZE (Delta)  -- raw orders, customers, products
        |
        v
  SILVER (Delta)  -- cleaned, typed, deduplicated, validated orders
        |
        v
   GOLD (Delta)   -- sales KPI, product performance, customer summary
        |
        v
 Databricks SQL / BI tools
```

## What this project demonstrates

- PySpark DataFrame transformations and Spark SQL
- Delta Lake tables and managed Unity Catalog storage
- Bronze / Silver / Gold Medallion Architecture
- Data cleansing, deduplication, null handling, and quality rules
- Business-ready dimensional-style Gold datasets
- Reproducible synthetic data generation
- Git-based project organization and automated Python tests

## Repository structure

- `notebooks/` — ordered Databricks source notebooks
- `src/` — reusable transformation and validation functions
- `data/sample/` — small CSV examples for inspection
- `tests/` — local unit tests for reusable logic
- `docs/` — architecture and execution guide
- `.github/workflows/` — lightweight test automation

## Quick start

1. Open [Databricks Free Edition](https://www.databricks.com/learn/free-edition).
2. Create or open a Git folder connected to this repository and branch `master`.
3. Open and run notebooks in numeric order:
   - `notebooks/00_setup_and_generate_data.py`
   - `notebooks/01_bronze_ingestion.py`
   - `notebooks/02_silver_transformations.py`
   - `notebooks/03_gold_analytics.py`
   - `notebooks/04_data_quality.py`
4. In notebook 00, set `CATALOG` if your workspace does not allow creating the default project catalog. The notebook creates the project schema and landing volume.
5. Query the Gold tables in Databricks SQL.

The notebooks use the Unity Catalog volume path `/Volumes/retail_lakehouse/bronze/landing`. If your workspace uses a different catalog name, update the `CATALOG` variable consistently in all notebooks.

## Gold outputs

| Table | Purpose |
|---|---|
| `gold.daily_sales` | Daily revenue, order count, units, and average order value |
| `gold.product_performance` | Revenue and units by product/category |
| `gold.customer_summary` | Customer-level order and spend metrics |

## Run local tests

Python 3.10+ recommended:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements-dev.txt
pytest -q
```

Local tests cover pure Python validation helpers; Spark execution happens in Databricks.

## Portfolio note

This is a learning and demonstration project using generated data, not a production retail system. See [docs/EXECUTION_GUIDE.md](docs/EXECUTION_GUIDE.md) for detailed setup, execution, troubleshooting, and portfolio talking points.


Project implementation is being expanded with Databricks notebooks, data quality checks, tests, and execution documentation.
