-- Drop existing tables
DROP TABLE IF EXISTS fact_sales;
DROP TABLE IF EXISTS dim_products;
DROP TABLE IF EXISTS dim_customers;

-- Product Dimension
CREATE TABLE dim_products (
    product_id INT PRIMARY KEY,
    product_name VARCHAR(255),
    category VARCHAR(100),
    price NUMERIC(10,2)
);

-- Customer Dimension
CREATE TABLE dim_customers (
    customer_id INT PRIMARY KEY,
    customer_name VARCHAR(100)
);

-- Sales Fact Table
CREATE TABLE fact_sales (
    sale_id INT PRIMARY KEY,
    customer_id INT,
    total NUMERIC(10,2),
    discounted_total NUMERIC(10,2),
    total_products INT,
    total_quantity INT,

    FOREIGN KEY(customer_id)
    REFERENCES dim_customers(customer_id)
);