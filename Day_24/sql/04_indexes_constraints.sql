SET search_path TO warehouse;

CREATE INDEX idx_customer
ON fact_sales(customer_key);

CREATE INDEX idx_product
ON fact_sales(product_key);

CREATE INDEX idx_store
ON fact_sales(store_key);

CREATE INDEX idx_date
ON fact_sales(date_key);

CREATE INDEX idx_customer_city
ON dim_customer(city);

CREATE INDEX idx_product_category
ON dim_product(category);

CREATE INDEX idx_store_city
ON dim_store(city);

CREATE INDEX idx_date_year
ON dim_date(year);

CREATE INDEX idx_date_month
ON dim_date(month);