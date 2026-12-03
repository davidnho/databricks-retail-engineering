# Retail Lakehouse Engineering — Databricks

A portfolio-ready retail data engineering project using Databricks Free Edition, PySpark, Delta Lake, and Unity Catalog. It demonstrates a Medallion Architecture from synthetic retail transactions to analytics-ready Gold tables.

## Architecture
```text
Synthetic CSV data -> Unity Catalog landing volume -> BRONZE Delta
 -> SILVER (typed, cleaned, deduplicated, enriched) -> GOLD analytics tables
 -> Databricks SQL / BI
```

## Repository
- `notebooks/`: ordered Databricks Python source notebooks
- `src/`: reusable Python quality helpers
- `tests/`: local pytest tests
- `data/sample/`: small CSV examples
- `docs/`: architecture and execution guide
- `.github/workflows/`: automated unit tests

## Run in Databricks Free Edition
1. Connect this GitHub repository to a Databricks Git folder on branch `master`.
2. Run notebooks in order: 00 setup/data generation, 01 Bronze, 02 Silver, 03 Gold, 04 quality checks.
3. The default catalog is `retail_lakehouse`; change the CATALOG variable in each notebook if your workspace requires an existing catalog.
4. Query `retail_lakehouse.gold.daily_sales`, `product_performance`, and `customer_summary`.

Notebook 00 creates the catalog, schemas, landing volume, and deterministic sample source data. Bronze stores raw Delta tables and ingestion lineage. Silver applies typing, standardization, validation, deduplication, and joins. Gold creates daily sales, product performance, and customer lifetime summary metrics.

## Local tests
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
pytest -q
```

This is a learning portfolio using generated data, not a production system. See [docs/EXECUTION_GUIDE.md](docs/EXECUTION_GUIDE.md) for detailed steps, troubleshooting, and portfolio talking points.
