import os
import sqlite3
import pandas as pd

# ---------------- Project Paths ----------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DB_PATH = os.path.join(BASE_DIR, "data", "warehouse", "company.db")
OUTPUT_DIR = os.path.join(BASE_DIR, "data", "raw", "database")

# Create output directory if it doesn't exist
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ---------------- Connect to SQLite ----------------
conn = sqlite3.connect(DB_PATH)

# ---------------- Read Data ----------------
query = """
SELECT *
FROM employees
"""

df = pd.read_sql(query, conn)

print(df)

# ---------------- Save to CSV ----------------
output_file = os.path.join(OUTPUT_DIR, "sqlite_employees.csv")
df.to_csv(output_file, index=False)

print("\nSQLite data exported successfully!")
print(f"File saved at: {output_file}")

# ---------------- Close Connection ----------------
conn.close()