import os
import sqlite3
import pandas as pd

# ---------------- Database Path ----------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_DIR = os.path.join(BASE_DIR, "data", "warehouse")

os.makedirs(DB_DIR, exist_ok=True)

DB_PATH = os.path.join(DB_DIR, "company.db")

# ---------------- Connect Database ----------------
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# ---------------- Create Table ----------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS employees(
    employee_id INTEGER PRIMARY KEY,
    name TEXT,
    department TEXT,
    salary INTEGER
)
""")

# ---------------- Insert Data ----------------
employees = [
    (1, "John", "IT", 70000),
    (2, "Alice", "HR", 50000),
    (3, "David", "Finance", 65000),
    (4, "Maria", "Sales", 60000),
    (5, "James", "IT", 80000)
]

cursor.executemany(
    "INSERT OR REPLACE INTO employees VALUES (?, ?, ?, ?)",
    employees
)

conn.commit()

print("SQLite Database Created Successfully!")
print(f"Database Location: {DB_PATH}")

conn.close()