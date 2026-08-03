import pandas as pd
from sqlalchemy import create_engine

# ---------------- Database Connection ----------------
# Change the username, password, and database name as per your setup

engine = create_engine(
    "postgresql://postgres:1234@localhost:5432/day20_synthetic_data"
)

# ---------------- Load CSV Files ----------------

customers = pd.read_csv("Day_20/data/ecommerce/customers.csv")
products = pd.read_csv("Day_20/data/ecommerce/products.csv")
orders = pd.read_csv("Day_20/data/ecommerce/orders.csv")

departments = pd.read_csv("Day_20/data/hr/departments.csv")
employees = pd.read_csv("Day_20/data/hr/employees.csv")

accounts = pd.read_csv("Day_20/data/finance/accounts.csv")
transactions = pd.read_csv("Day_20/data/finance/transactions.csv")
loans = pd.read_csv("Day_20/data/finance/loans.csv")

# ---------------- Insert into Database ----------------

customers.to_sql("customers", engine, if_exists="replace", index=False)
products.to_sql("products", engine, if_exists="replace", index=False)
orders.to_sql("orders", engine, if_exists="replace", index=False)

departments.to_sql("departments", engine, if_exists="replace", index=False)
employees.to_sql("employees", engine, if_exists="replace", index=False)

accounts.to_sql("accounts", engine, if_exists="replace", index=False)
transactions.to_sql("transactions", engine, if_exists="replace", index=False)
loans.to_sql("loans", engine, if_exists="replace", index=False)

print("All datasets loaded successfully into PostgreSQL!")