-- E-commerce
CREATE INDEX idx_customer
ON orders(customer_id);

CREATE INDEX idx_product
ON orders(product_id);

-- HR
CREATE INDEX idx_department
ON employees(department_id);

-- Finance
CREATE INDEX idx_account
ON transactions(account_id);

CREATE INDEX idx_loan_account
ON loans(account_id);