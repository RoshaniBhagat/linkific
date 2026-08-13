\copy analytics.dim_customer FROM 'data/dim_customer.csv' CSV HEADER;
\copy analytics.dim_product FROM 'data/dim_product.csv' CSV HEADER;
\copy analytics.dim_date FROM 'data/dim_date.csv' CSV HEADER;
\copy analytics.fact_sales FROM 'data/fact_sales.csv' CSV HEADER;