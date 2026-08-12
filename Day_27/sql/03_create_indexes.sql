CREATE INDEX IF NOT EXISTS idx_customers_test_email
ON customers_test(email);

CREATE INDEX IF NOT EXISTS idx_customers_test_city
ON customers_test(city);

CREATE INDEX IF NOT EXISTS idx_customers_test_amount
ON customers_test(amount);