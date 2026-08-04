import os
import pandas as pd
from sqlalchemy import create_engine

# ---------------- Project Paths ----------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "data", "raw", "database")

# Create output directory if it doesn't exist
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ---------------- PostgreSQL Connection ----------------
engine = create_engine(
    "postgresql://postgres:1234@localhost:5432/day20_synthetic_data"
)

# ---------------- Read Data ----------------
query = """
SELECT *
FROM customers
LIMIT 100
"""

df = pd.read_sql(query, engine)

print(df.head())

# ---------------- Save CSV ----------------
output_file = os.path.join(OUTPUT_DIR, "postgres_customers.csv")
df.to_csv(output_file, index=False)

print("\nPostgreSQL data exported successfully!")
print(f"File saved at: {output_file}")

# ---------------- Close Connection ----------------
engine.dispose()