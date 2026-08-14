-- =========================================================
-- DAY 29 - QUERY OPTIMIZATION
-- Database: day28_analytics
-- Schema: analytics
-- =========================================================


-- =========================================================
-- STEP 1: CHECK EXISTING INDEXES
-- =========================================================

SELECT
    schemaname,
    tablename,
    indexname,
    indexdef
FROM pg_indexes
WHERE schemaname = 'analytics'
ORDER BY tablename, indexname;


-- =========================================================
-- STEP 2: CHECK PRIMARY KEYS / CONSTRAINTS
-- =========================================================

SELECT
    tc.table_name,
    tc.constraint_name,
    tc.constraint_type,
    kcu.column_name
FROM information_schema.table_constraints tc
LEFT JOIN information_schema.key_column_usage kcu
    ON tc.constraint_name = kcu.constraint_name
    AND tc.table_schema = kcu.table_schema
WHERE tc.table_schema = 'analytics'
ORDER BY tc.table_name;


-- =========================================================
-- STEP 3: BASELINE QUERY
-- Run before creating indexes
-- =========================================================

EXPLAIN ANALYZE
SELECT
    p.category,
    SUM(f.net_sales) AS total_sales
FROM analytics.fact_sales f
JOIN analytics.dim_product p
    ON f.product_id = p.product_id
GROUP BY p.category
ORDER BY total_sales DESC;


-- =========================================================
-- STEP 4: CREATE INDEX ON FACT SALES CUSTOMER ID
-- =========================================================

CREATE INDEX IF NOT EXISTS idx_fact_sales_customer
ON analytics.fact_sales(customer_id);


-- =========================================================
-- STEP 5: CREATE INDEX ON FACT SALES PRODUCT ID
-- =========================================================

CREATE INDEX IF NOT EXISTS idx_fact_sales_product
ON analytics.fact_sales(product_id);


-- =========================================================
-- STEP 6: CREATE INDEX ON FACT SALES ORDER DATE
-- =========================================================

CREATE INDEX IF NOT EXISTS idx_fact_sales_order_date
ON analytics.fact_sales(order_date);


-- =========================================================
-- STEP 7: CREATE INDEX ON FACT SALES STATUS
-- Useful for filtering by order status
-- =========================================================

CREATE INDEX IF NOT EXISTS idx_fact_sales_status
ON analytics.fact_sales(status);


-- =========================================================
-- STEP 8: CREATE INDEX ON FACT SALES CHANNEL
-- Useful for channel filtering
-- =========================================================

CREATE INDEX IF NOT EXISTS idx_fact_sales_channel
ON analytics.fact_sales(channel);


-- =========================================================
-- STEP 9: CHECK INDEXES AFTER CREATION
-- =========================================================

SELECT
    schemaname,
    tablename,
    indexname,
    indexdef
FROM pg_indexes
WHERE schemaname = 'analytics'
ORDER BY tablename, indexname;


-- =========================================================
-- STEP 10: UPDATE TABLE STATISTICS
-- =========================================================

ANALYZE analytics.fact_sales;
ANALYZE analytics.dim_customer;
ANALYZE analytics.dim_product;
ANALYZE analytics.dim_date;


-- =========================================================
-- STEP 11: RUN OPTIMIZED CATEGORY QUERY
-- =========================================================

EXPLAIN ANALYZE
SELECT
    p.category,
    SUM(f.net_sales) AS total_sales
FROM analytics.fact_sales f
JOIN analytics.dim_product p
    ON f.product_id = p.product_id
GROUP BY p.category
ORDER BY total_sales DESC;


-- =========================================================
-- STEP 12: RUN OPTIMIZED CUSTOMER QUERY
-- =========================================================

EXPLAIN ANALYZE
SELECT
    c.customer_name,
    SUM(f.net_sales) AS total_sales
FROM analytics.fact_sales f
JOIN analytics.dim_customer c
    ON f.customer_id = c.customer_id
GROUP BY c.customer_name
ORDER BY total_sales DESC;


-- =========================================================
-- STEP 13: RUN OPTIMIZED DATE QUERY
-- =========================================================

EXPLAIN ANALYZE
SELECT
    d.year,
    d.month_num,
    d.month,
    SUM(f.net_sales) AS total_sales
FROM analytics.fact_sales f
JOIN analytics.dim_date d
    ON f.order_date = d.date
GROUP BY
    d.year,
    d.month_num,
    d.month
ORDER BY
    d.year,
    d.month_num;


-- =========================================================
-- STEP 14: RUN OPTIMIZED FILTER QUERY
-- =========================================================

EXPLAIN ANALYZE
SELECT
    order_id,
    order_date,
    customer_id,
    product_id,
    net_sales,
    profit
FROM analytics.fact_sales
WHERE order_date >= CURRENT_DATE - INTERVAL '1 year'
ORDER BY order_date DESC;


-- =========================================================
-- STEP 15: FINAL INDEX LIST
-- =========================================================

SELECT
    schemaname,
    tablename,
    indexname,
    indexdef
FROM pg_indexes
WHERE schemaname = 'analytics'
ORDER BY tablename, indexname;