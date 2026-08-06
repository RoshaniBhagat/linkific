CREATE TABLE customers (

    customer_id SERIAL PRIMARY KEY,

    customer_name VARCHAR(100),

    city VARCHAR(50),

    age INT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

);