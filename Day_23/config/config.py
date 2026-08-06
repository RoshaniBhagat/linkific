import os

# ==========================
# API URLs
# ==========================

JSONPLACEHOLDER_URL = "https://jsonplaceholder.typicode.com/posts"

FAKESTORE_URL = "https://fakestoreapi.com/products"

OPENLIBRARY_URL = "https://openlibrary.org/search.json?q=python"

BOOKS_URL = "https://books.toscrape.com/"

# ==========================
# PostgreSQL Configuration
# ==========================

DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "day23_db"
DB_USER = "postgres"
DB_PASSWORD = "1234"

# ==========================
# Directories
# ==========================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

STAGING_DIR = os.path.join(BASE_DIR, "staging")

LOG_DIR = os.path.join(BASE_DIR, "logs")