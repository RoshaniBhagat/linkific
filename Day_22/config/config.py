# config/config.py

# PostgreSQL Configuration
DB_CONFIG = {
    "host": "localhost",
    "database": "ecommerce_dw",
    "user": "postgres",
    "password": "1234",
    "port": "5432"
}

# API URLs
PRODUCT_API = "https://fakestoreapi.com/products"
SALES_API = "https://dummyjson.com/carts"

# File Paths
RAW_DATA_PATH = "data/raw/"
PROCESSED_DATA_PATH = "data/processed/"