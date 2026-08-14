-- ============================================
-- DAY 29 - DATA QUALITY TESTS
-- ============================================

-- 1. Record counts

SELECT 'dim_customer' AS table_name,
       COUNT(*) AS record_count
FROM analytics.dim_customer

UNION ALL

SELECT 'dim_product',
       COUNT(*)
FROM analytics.dim_product

UNION ALL

SELECT 'dim_date',
       COUNT(*)
FROM analytics.dim_date

UNION ALL

SELECT 'fact_sales',
       COUNT(*)
FROM analytics.fact_sales;


-- 2. Check NULL customer keys

SELECT COUNT(*) AS null_customer_keys
FROM analytics.fact_sales
WHERE customer_key IS NULL;


-- 3. Check NULL product keys

SELECT COUNT(*) AS null_product_keys
FROM analytics.fact_sales
WHERE product_key IS NULL;


-- 4. Check NULL date keys

SELECT COUNT(*) AS null_date_keys
FROM analytics.fact_sales
WHERE date_key IS NULL;


-- 5. Check invalid quantity

SELECT COUNT(*) AS invalid_quantity
FROM analytics.fact_sales
WHERE quantity <= 0;


-- 6. Check invalid sales amount

SELECT COUNT(*) AS invalid_sales_amount
FROM analytics.fact_sales
WHERE sales_amount < 0;


-- 7. Check duplicate sales keys

SELECT
    sales_key,
    COUNT(*) AS duplicate_count
FROM analytics.fact_sales
GROUP BY sales_key
HAVING COUNT(*) > 1;


-- 8. Check orphan customer records

SELECT COUNT(*) AS orphan_customers
FROM analytics.fact_sales f
LEFT JOIN analytics.dim_customer c
    ON f.customer_key = c.customer_key
WHERE c.customer_key IS NULL;


-- 9. Check orphan product records

SELECT COUNT(*) AS orphan_products
FROM analytics.fact_sales f
LEFT JOIN analytics.dim_product p
    ON f.product_key = p.product_key
WHERE p.product_key IS NULL;


-- 10. Check orphan date records

SELECT COUNT(*) AS orphan_dates
FROM analytics.fact_sales f
LEFT JOIN analytics.dim_date d
    ON f.date_key = d.date_key
WHERE d.date_key IS NULL;