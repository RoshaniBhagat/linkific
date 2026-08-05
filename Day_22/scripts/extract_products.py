import requests
import pandas as pd
import os

# API URL
PRODUCT_API = "https://fakestoreapi.com/products"

# Output folder
OUTPUT_FOLDER = "data/raw"

# Create folder if it doesn't exist
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

try:
    print("Fetching product data...")

    response = requests.get(PRODUCT_API)
    response.raise_for_status()

    products = response.json()

    df = pd.DataFrame(products)

    output_file = os.path.join(OUTPUT_FOLDER, "products.csv")
    df.to_csv(output_file, index=False)

    print(f"Product data saved successfully to {output_file}")
    print(df.head())

except requests.exceptions.RequestException as e:
    print(f"Error fetching product data: {e}")