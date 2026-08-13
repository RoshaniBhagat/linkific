CREATE SCHEMA IF NOT EXISTS analytics;

DROP TABLE IF EXISTS analytics.fact_sales;
DROP TABLE IF EXISTS analytics.dim_product;
DROP TABLE IF EXISTS analytics.dim_customer;
DROP TABLE IF EXISTS analytics.dim_date;


CREATE TABLE analytics.dim_customer (
    customer_id INT PRIMARY KEY,
    customer_name VARCHAR(100),
    segment VARCHAR(50),
    city VARCHAR(50),
    region VARCHAR(30)
);


CREATE TABLE analytics.dim_product (
    product_id INT PRIMARY KEY,
    product_name VARCHAR(150),
    category VARCHAR(50),
    subcategory VARCHAR(50),
    unit_price NUMERIC(12,2),
    unit_cost NUMERIC(12,2)
);


CREATE TABLE analytics.dim_date (
    date DATE PRIMARY KEY,
    year INT,
    quarter VARCHAR(5),
    month_num INT,
    month VARCHAR(10),
    month_year VARCHAR(7),
    week INT,
    day_name VARCHAR(15)
);


CREATE TABLE analytics.fact_sales (
    order_id INT PRIMARY KEY,
    order_date DATE NOT NULL,
    customer_id INT,
    product_id INT,
    quantity INT,
    discount_pct NUMERIC(5,2),
    channel VARCHAR(30),
    status VARCHAR(30),
    gross_sales NUMERIC(14,2),
    discount_amount NUMERIC(14,2),
    net_sales NUMERIC(14,2),
    cost NUMERIC(14,2),
    profit NUMERIC(14,2),

    CONSTRAINT fk_customer
        FOREIGN KEY(customer_id)
        REFERENCES analytics.dim_customer(customer_id),

    CONSTRAINT fk_product
        FOREIGN KEY(product_id)
        REFERENCES analytics.dim_product(product_id),

    CONSTRAINT fk_date
        FOREIGN KEY(order_date)
        REFERENCES analytics.dim_date(date)
);