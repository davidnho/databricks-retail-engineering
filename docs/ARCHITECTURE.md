# Architecture

## Medallion flow
- Landing: generated CSV files in a Unity Catalog volume.
- Bronze: source-shaped Delta tables with ingestion timestamp and source file.
- Silver: typed, standardized, deduplicated entities and enriched order details.
- Gold: aggregated business datasets for reporting.

## Grain and business logic
- Orders represent transaction-line grain in this teaching dataset.
- Only COMPLETED and SHIPPED orders contribute to sales metrics.
- Quantity must be positive and unit price non-negative.
- Duplicate order IDs are reduced to the latest ingested record.
- Revenue = quantity × unit price. Gross profit = (selling price − unit cost) × quantity.

## Gold consumers
- gold.daily_sales: daily trends and KPI cards.
- gold.product_performance: product/category ranking.
- gold.customer_summary: customer value and recency analysis.

Production extensions include incremental ingestion, schema evolution policy, SCD Type 2, orchestration, alerting, access controls, and CI/CD deployment of Databricks assets.
