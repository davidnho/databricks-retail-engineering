# Data dictionary

The sample source is synthetic and deterministic (seed 42). It contains no real customer information.

## Source datasets

### orders
| Column | Type | Description |
|---|---|---|
| order_id | string | Unique retail order-line identifier |
| customer_id | string | Customer business key |
| product_id | string | Product business key |
| order_date | date | Order date in 2024 |
| quantity | integer | Units purchased |
| unit_price | decimal | Selling price per unit |
| status | string | COMPLETED, SHIPPED, CANCELLED, or RETURNED |

### customers
| Column | Type | Description |
|---|---|---|
| customer_id | string | Customer business key |
| customer_name | string | Synthetic customer display name |
| email | string | Synthetic example email |
| region | string | North, South, East, or West |
| signup_date | date | Synthetic signup date |

### products
| Column | Type | Description |
|---|---|---|
| product_id | string | Product business key |
| product_name | string | Synthetic product name |
| category | string | Product category |
| unit_price | decimal | Selling price |
| unit_cost | decimal | Product cost |

## Derived measures

- **gross_sales** = quantity × unit_price.
- **gross_profit** = (unit_price − unit_cost) × quantity.
- **revenue** includes COMPLETED and SHIPPED order statuses only.
- **average_order_value** = revenue ÷ distinct order count at the relevant aggregation grain.
- **lifetime_sales** = sum of eligible sales for a customer in this dataset's date range.

## Grain

The generated orders dataset has one row per order ID (order-line grain for this simplified teaching model). Gold daily sales aggregates at date grain; product performance at product grain; customer summary at customer grain.
