-- ============================================
-- PERFORMANCE TESTING
-- ============================================

EXPLAIN ANALYZE
SELECT
    SUM(sales_amount) AS total_sales
FROM analytics.fact_sales;


EXPLAIN ANALYZE
SELECT
    p.category,
    SUM(f.sales_amount) AS total_sales
FROM analytics.fact_sales f
JOIN analytics.dim_product p
    ON f.product_key = p.product_key
GROUP BY p.category
ORDER BY total_sales DESC;


EXPLAIN ANALYZE
SELECT
    d.year,
    d.month,
    SUM(f.sales_amount) AS total_sales
FROM analytics.fact_sales f
JOIN analytics.dim_date d
    ON f.date_key = d.date_key
GROUP BY d.year, d.month
ORDER BY d.year, d.month;