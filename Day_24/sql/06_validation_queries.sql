SET search_path TO warehouse;

-------------------------------------------------
-- Record Counts
-------------------------------------------------

SELECT COUNT(*) AS customer_count
FROM dim_customer;

SELECT COUNT(*) AS product_count
FROM dim_product;

SELECT COUNT(*) AS store_count
FROM dim_store;

SELECT COUNT(*) AS date_count
FROM dim_date;

SELECT COUNT(*) AS fact_count
FROM fact_sales;

-------------------------------------------------
-- Referential Integrity
-------------------------------------------------

SELECT COUNT(*)
FROM fact_sales f
LEFT JOIN dim_customer c
ON f.customer_key = c.customer_key
WHERE c.customer_key IS NULL;

SELECT COUNT(*)
FROM fact_sales f
LEFT JOIN dim_product p
ON f.product_key = p.product_key
WHERE p.product_key IS NULL;

SELECT COUNT(*)
FROM fact_sales f
LEFT JOIN dim_store s
ON f.store_key = s.store_key
WHERE s.store_key IS NULL;

SELECT COUNT(*)
FROM fact_sales f
LEFT JOIN dim_date d
ON f.date_key = d.date_key
WHERE d.date_key IS NULL;

-------------------------------------------------
-- Data Quality
-------------------------------------------------

SELECT COUNT(*)
FROM fact_sales
WHERE sales_amount < 0;

SELECT COUNT(*)
FROM fact_sales
WHERE quantity <= 0;

SELECT COUNT(*)
FROM dim_customer
WHERE email IS NULL;

SELECT COUNT(*)
FROM dim_product
WHERE price <= 0;