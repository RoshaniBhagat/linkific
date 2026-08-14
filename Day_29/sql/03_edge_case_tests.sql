-- ============================================
-- EDGE CASE TESTING
-- ============================================

-- 1. Minimum sales amount
SELECT MIN(sales_amount) AS minimum_sales
FROM analytics.fact_sales;


-- 2. Maximum sales amount
SELECT MAX(sales_amount) AS maximum_sales
FROM analytics.fact_sales;


-- 3. Minimum quantity
SELECT MIN(quantity) AS minimum_quantity
FROM analytics.fact_sales;


-- 4. Maximum quantity
SELECT MAX(quantity) AS maximum_quantity
FROM analytics.fact_sales;


-- 5. Customers with no sales
SELECT COUNT(*) AS customers_without_sales
FROM analytics.dim_customer c
LEFT JOIN analytics.fact_sales f
    ON c.customer_key = f.customer_key
WHERE f.customer_key IS NULL;


-- 6. Products with no sales
SELECT COUNT(*) AS products_without_sales
FROM analytics.dim_product p
LEFT JOIN analytics.fact_sales f
    ON p.product_key = f.product_key
WHERE f.product_key IS NULL;


-- 7. Sales by year
SELECT
    d.year,
    SUM(f.sales_amount) AS total_sales
FROM analytics.fact_sales f
JOIN analytics.dim_date d
    ON f.date_key = d.date_key
GROUP BY d.year
ORDER BY d.year;