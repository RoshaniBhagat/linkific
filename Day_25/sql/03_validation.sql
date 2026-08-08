SET search_path TO day25;

------------------------------------------------
-- 1. CUSTOMER COUNT
------------------------------------------------

SELECT COUNT(*) AS customer_count
FROM customers;


------------------------------------------------
-- 2. PRODUCT COUNT
------------------------------------------------

SELECT COUNT(*) AS product_count
FROM products;


------------------------------------------------
-- 3. ORDER COUNT
------------------------------------------------

SELECT COUNT(*) AS order_count
FROM orders;


------------------------------------------------
-- 4. CUSTOMER DATA
------------------------------------------------

SELECT *
FROM customers
ORDER BY customer_id;


------------------------------------------------
-- 5. PRODUCT DATA
------------------------------------------------

SELECT *
FROM products
ORDER BY product_id;


------------------------------------------------
-- 6. ORDER DATA
------------------------------------------------

SELECT *
FROM orders
ORDER BY order_id;


------------------------------------------------
-- 7. REVENUE
------------------------------------------------

SELECT
    SUM(revenue) AS total_revenue
FROM orders;


------------------------------------------------
-- 8. REVENUE BY PRODUCT
------------------------------------------------

SELECT
    product_id,
    SUM(quantity) AS total_quantity,
    SUM(revenue) AS total_revenue
FROM orders
GROUP BY product_id
ORDER BY total_revenue DESC;


------------------------------------------------
-- 9. REFERENTIAL INTEGRITY
------------------------------------------------

SELECT COUNT(*) AS invalid_customer_reference
FROM orders o
LEFT JOIN customers c
    ON o.customer_id = c.customer_id
WHERE c.customer_id IS NULL;


------------------------------------------------
-- 10. PRODUCT REFERENCE
------------------------------------------------

SELECT COUNT(*) AS invalid_product_reference
FROM orders o
LEFT JOIN products p
    ON o.product_id = p.product_id
WHERE p.product_id IS NULL;


------------------------------------------------
-- 11. DUPLICATE ORDERS
------------------------------------------------

SELECT
    order_id,
    COUNT(*)
FROM orders
GROUP BY order_id
HAVING COUNT(*) > 1;


------------------------------------------------
-- 12. INVALID QUANTITY
------------------------------------------------

SELECT COUNT(*) AS invalid_quantity
FROM orders
WHERE quantity <= 0;


------------------------------------------------
-- 13. INVALID PRICE
------------------------------------------------

SELECT COUNT(*) AS invalid_price
FROM products
WHERE price < 0;