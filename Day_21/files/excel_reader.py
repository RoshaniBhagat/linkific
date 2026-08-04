import os
import pandas as pd

# ---------------- Project Paths ----------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

INPUT_FILE = os.path.join(BASE_DIR, "files", "sample_files", "sales.csv")
OUTPUT_DIR = os.path.join(BASE_DIR, "data", "raw", "files")

# ---------------- Create Output Directory ----------------
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ---------------- Check Input File ----------------
if not os.path.exists(INPUT_FILE):
    raise FileNotFoundError(f"Input file not found:\n{INPUT_FILE}")

# ---------------- Read CSV File ----------------
df = pd.read_csv(INPUT_FILE)

print("\nSales Data:")
print(df)

# ---------------- Save CSV ----------------
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "sales_output.csv")
df.to_csv(OUTPUT_FILE, index=False)

print("\nCSV file processed successfully!")
print(f"CSV saved at:\n{OUTPUT_FILE}")