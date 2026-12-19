# Retail Lakehouse Engineering — Databricks

An end-to-end retail data engineering portfolio project using **Databricks Free Edition, PySpark, Delta Lake, and Unity Catalog**. The pipeline demonstrates a Medallion Architecture that transforms generated retail source data into analytics-ready Gold tables.

> **Execution status:** Notebook 00 (data generation) and Notebook 01 (Bronze ingestion) have been executed successfully in Databricks. Silver, Gold, and quality notebooks are prepared in this repository and still require workspace execution/verification.

## Architecture

```text
Synthetic retail CSVs
        |
        v
Unity Catalog Volume (landing)
        |
        v
BRONZE — raw Delta tables + ingestion metadata
        |
        v
SILVER — typed, cleaned, deduplicated, enriched tables
        |
        v
GOLD — daily sales | product performance | customer summary
        |
        v
Databricks SQL / BI dashboards
```

## Project scope

- Generate deterministic sample data: 200 customers, 50 products, and 1,000 orders.
- Ingest source CSVs into Bronze Delta tables with ingestion timestamp and source path.
- Clean and standardize order, customer, and product records in Silver.
- Enrich order lines and calculate gross sales and gross profit.
- Build Gold aggregates for daily sales, product performance, and customer summaries.
- Apply data quality gates and publish reusable Python unit tests.
- Run GitHub Actions for pure Python quality-helper tests.

## Repository structure

- `notebooks/` — ordered Databricks Python source notebooks (00–04)
- `src/` — reusable pure Python quality helpers
- `tests/` — pytest unit tests
- `data/sample/` — small sample CSV files for reference
- `docs/` — architecture, execution guide, data dictionary, and analytics queries
- `.github/workflows/` — GitHub Actions test workflow

## Run in Databricks Free Edition

1. Create a Databricks Git folder connected to this repository on branch `master`.
2. Run these notebooks in order:
   - `00_setup_and_generate_data.py`
   - `01_bronze_ingestion.py`
   - `02_silver_transformations.py`
   - `03_gold_analytics.py`
   - `04_data_quality.py`
3. The default catalog is `retail_lakehouse`. If your workspace requires a different catalog, update the `CATALOG` variable consistently in all notebooks.
4. Query the Gold tables using [docs/ANALYTICS_QUERIES.sql](docs/ANALYTICS_QUERIES.sql).

**Important:** Use `02_silver_transformations.py` (plural). The obsolete `02_silver_transformation.py` notebook from an unrelated sample was removed to avoid opening the wrong data model.

## Expected tables

| Layer | Table | Purpose |
|---|---|---|
| Bronze | `orders` | Raw order lines |
| Bronze | `customers` | Raw customer records |
| Bronze | `products` | Raw product records |
| Silver | `orders` | Validated and deduplicated orders |
| Silver | `customers` | Standardized customer dimension |
| Silver | `products` | Standardized product dimension |
| Silver | `order_details` | Enriched order-line dataset |
| Gold | `daily_sales` | Daily revenue, order count, units, profit, AOV |
| Gold | `product_performance` | Product-level revenue, units, profit |
| Gold | `customer_summary` | Customer sales and purchase metrics |

## Local tests

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
$env:PYTHONPATH = "."
python -m pytest -q tests/test_quality.py
```

The CI workflow intentionally tests the pure Python helper module; the Spark transformations execute in Databricks.

This is a learning portfolio using synthetic data, not a production system. See [docs/EXECUTION_GUIDE.md](docs/EXECUTION_GUIDE.md) for run instructions, troubleshooting, and interview talking points.
