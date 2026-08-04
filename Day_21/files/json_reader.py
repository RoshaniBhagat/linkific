import os
import pandas as pd

# ---------------- Project Paths ----------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

INPUT_FILE = os.path.join(BASE_DIR, "files", "sample_files", "products.json")
OUTPUT_DIR = os.path.join(BASE_DIR, "data", "raw", "files")

# Create output directory if it doesn't exist
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ---------------- Read JSON ----------------
df = pd.read_json(INPUT_FILE)

print(df)

# ---------------- Save CSV ----------------
output_file = os.path.join(OUTPUT_DIR, "products_output.csv")
df.to_csv(output_file, index=False)

print("\nJSON file processed successfully!")
print(f"File saved at: {output_file}")