import pandas as pd
import os

RAW_PATH = "data/raw"
PROCESSED_PATH = "data/processed"

# Create processed folder if it doesn't exist
os.makedirs(PROCESSED_PATH, exist_ok=True)

print("Starting data transformation...")

# -------------------------
# Load Product Data
# -------------------------
products = pd.read_csv(f"{RAW_PATH}/products.csv")

# Remove duplicates
products.drop_duplicates(inplace=True)

# Remove rows with missing values
products.dropna(inplace=True)

# Convert price column
products["price"] = products["price"].astype(float)

# Save cleaned products
products.to_csv(f"{PROCESSED_PATH}/products_clean.csv", index=False)

print("Products transformed successfully.")

# -------------------------
# Load Sales Data
# -------------------------
sales = pd.read_csv(f"{RAW_PATH}/sales.csv")

# Remove duplicates
sales.drop_duplicates(inplace=True)

# Remove missing values
sales.dropna(inplace=True)

# Convert numeric columns
numeric_columns = [
    "total",
    "discountedTotal",
    "userId",
    "totalProducts",
    "totalQuantity"
]

for column in numeric_columns:
    sales[column] = pd.to_numeric(sales[column])

# Save cleaned sales
sales.to_csv(f"{PROCESSED_PATH}/sales_clean.csv", index=False)

print("Sales transformed successfully.")

print("Transformation completed.")