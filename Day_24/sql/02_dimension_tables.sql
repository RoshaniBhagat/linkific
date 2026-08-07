SET search_path TO warehouse;

-----------------------------------------------------
-- Customer Dimension
-----------------------------------------------------
CREATE TABLE IF NOT EXISTS dim_customer
(
    customer_key SERIAL PRIMARY KEY,

    customer_id INTEGER UNIQUE,

    first_name VARCHAR(50),

    last_name VARCHAR(50),

    gender VARCHAR(10),

    city VARCHAR(50),

    state VARCHAR(50),

    country VARCHAR(50),

    email VARCHAR(100),

    start_date DATE DEFAULT CURRENT_DATE,

    end_date DATE,

    is_current BOOLEAN DEFAULT TRUE
);

-----------------------------------------------------
-- Product Dimension
-----------------------------------------------------
CREATE TABLE IF NOT EXISTS dim_product
(
    product_key SERIAL PRIMARY KEY,

    product_id INTEGER UNIQUE,

    product_name VARCHAR(100),

    category VARCHAR(50),

    sub_category VARCHAR(50),

    brand VARCHAR(50),

    price NUMERIC(10,2),

    start_date DATE DEFAULT CURRENT_DATE,

    end_date DATE,

    is_current BOOLEAN DEFAULT TRUE
);

-----------------------------------------------------
-- Store Dimension
-----------------------------------------------------
CREATE TABLE IF NOT EXISTS dim_store
(
    store_key SERIAL PRIMARY KEY,

    store_id INTEGER UNIQUE,

    store_name VARCHAR(100),

    city VARCHAR(50),

    state VARCHAR(50),

    country VARCHAR(50),

    manager VARCHAR(100)
);

-----------------------------------------------------
-- Date Dimension
-----------------------------------------------------
CREATE TABLE IF NOT EXISTS dim_date
(
    date_key INTEGER PRIMARY KEY,

    full_date DATE,

    day INTEGER,

    month INTEGER,

    month_name VARCHAR(20),

    quarter INTEGER,

    year INTEGER,

    week INTEGER,

    weekday INTEGER,

    weekday_name VARCHAR(20),

    is_weekend BOOLEAN,

    is_month_start BOOLEAN,

    is_month_end BOOLEAN,

    day_of_year INTEGER,

    holiday_flag BOOLEAN DEFAULT FALSE
);