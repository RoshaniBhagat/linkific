import pandas as pd
import os
from datetime import datetime

PROCESSED_PATH = "data/processed"
LOG_PATH = "logs"

os.makedirs(LOG_PATH, exist_ok=True)

log_file = os.path.join(LOG_PATH, "quality_check_log.txt")

products = pd.read_csv(f"{PROCESSED_PATH}/products_clean.csv")
sales = pd.read_csv(f"{PROCESSED_PATH}/sales_clean.csv")

results = []

results.append("========== DATA QUALITY REPORT ==========")
results.append(f"Generated On : {datetime.now()}")

# -----------------------------------
# Products Checks
# -----------------------------------

results.append("\nPRODUCTS TABLE")

results.append(f"Total Records : {len(products)}")

results.append(f"Duplicate Records : {products.duplicated().sum()}")

results.append(f"Missing Values :\n{products.isnull().sum()}")

negative_prices = (products["price"] < 0).sum()

results.append(f"Negative Prices : {negative_prices}")

# -----------------------------------
# Sales Checks
# -----------------------------------

results.append("\nSALES TABLE")

results.append(f"Total Records : {len(sales)}")

results.append(f"Duplicate Records : {sales.duplicated().sum()}")

results.append(f"Missing Values :\n{sales.isnull().sum()}")

negative_total = (sales["total"] < 0).sum()

results.append(f"Negative Totals : {negative_total}")

# -----------------------------------
# Overall Status
# -----------------------------------

if (
    products.duplicated().sum() == 0
    and sales.duplicated().sum() == 0
    and negative_prices == 0
    and negative_total == 0
):
    results.append("\nQUALITY CHECK PASSED")
else:
    results.append("\nQUALITY CHECK FAILED")

# -----------------------------------
# Save Log
# -----------------------------------

with open(log_file, "w") as f:
    for line in results:
        f.write(str(line))
        f.write("\n")

print("\n".join(map(str, results)))

print("\nQuality report saved successfully.")