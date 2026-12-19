-- Run after notebooks 00–04 complete successfully.
-- Daily revenue and gross profit trend
SELECT order_date, revenue, gross_profit, order_count, units_sold, average_order_value
FROM retail_lakehouse.gold.daily_sales
ORDER BY order_date;

-- Top 10 products by revenue
SELECT product_id, product_name, category, revenue, gross_profit, units_sold
FROM retail_lakehouse.gold.product_performance
ORDER BY revenue DESC
LIMIT 10;

-- Top 10 customers by lifetime sales
SELECT customer_id, customer_name, region, lifetime_sales, order_count, average_order_value, last_order_date
FROM retail_lakehouse.gold.customer_summary
ORDER BY lifetime_sales DESC
LIMIT 10;

-- Revenue by product category
SELECT category, SUM(revenue) AS revenue, SUM(gross_profit) AS gross_profit
FROM retail_lakehouse.gold.product_performance
GROUP BY category
ORDER BY revenue DESC;
