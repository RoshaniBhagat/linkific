# scripts/load.py

import pandas as pd
from sqlalchemy import create_engine

# -----------------------------
# PostgreSQL Connection
# -----------------------------
DB_USER = "postgres"
DB_PASSWORD = "1234"
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "ecommerce_dw"

engine = create_engine(
    f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

print("Connected to PostgreSQL")

# -----------------------------
# Load Products
# -----------------------------
products = pd.read_csv("data/processed/products_clean.csv")

products = products.rename(columns={
    "id": "product_id",
    "title": "product_name"
})

products = products[
    ["product_id", "product_name", "category", "price"]
]

products.to_sql(
    "dim_products",
    engine,
    if_exists="append",
    index=False
)

print("Products loaded successfully")

# -----------------------------
# Load Customers
# -----------------------------
sales = pd.read_csv("data/processed/sales_clean.csv")

customers = pd.DataFrame({
    "customer_id": sales["userId"].unique(),
    "customer_name": [
        f"Customer {i}" for i in sales["userId"].unique()
    ]
})

customers.to_sql(
    "dim_customers",
    engine,
    if_exists="append",
    index=False
)

print("Customers loaded successfully")

# -----------------------------
# Load Fact Sales
# -----------------------------
fact_sales = sales.rename(columns={
    "id": "sale_id",
    "userId": "customer_id",
    "discountedTotal": "discounted_total",
    "totalProducts": "total_products",
    "totalQuantity": "total_quantity"
})

fact_sales = fact_sales[
    [
        "sale_id",
        "customer_id",
        "total",
        "discounted_total",
        "total_products",
        "total_quantity"
    ]
]

fact_sales.to_sql(
    "fact_sales",
    engine,
    if_exists="append",
    index=False
)

print("Fact Sales loaded successfully")

print("ETL Load Completed")