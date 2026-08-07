SET search_path TO warehouse;

CREATE TABLE IF NOT EXISTS fact_sales
(
    sales_key SERIAL PRIMARY KEY,

    customer_key INTEGER NOT NULL,

    product_key INTEGER NOT NULL,

    store_key INTEGER NOT NULL,

    date_key INTEGER NOT NULL,

    order_id INTEGER,

    quantity INTEGER,

    unit_price NUMERIC(10,2),

    discount NUMERIC(10,2),

    sales_amount NUMERIC(12,2),

    cost NUMERIC(12,2),

    profit NUMERIC(12,2),

    CONSTRAINT fk_customer
        FOREIGN KEY(customer_key)
        REFERENCES dim_customer(customer_key),

    CONSTRAINT fk_product
        FOREIGN KEY(product_key)
        REFERENCES dim_product(product_key),

    CONSTRAINT fk_store
        FOREIGN KEY(store_key)
        REFERENCES dim_store(store_key),

    CONSTRAINT fk_date
        FOREIGN KEY(date_key)
        REFERENCES dim_date(date_key)
);