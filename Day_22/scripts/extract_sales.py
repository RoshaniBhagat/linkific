import requests
import pandas as pd
import os

# API URL
SALES_API = "https://dummyjson.com/carts"

# Output folder
OUTPUT_FOLDER = "data/raw"

# Create folder if it doesn't exist
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

try:
    print("Fetching sales data...")

    response = requests.get(SALES_API)
    response.raise_for_status()

    sales = response.json()["carts"]

    df = pd.DataFrame(sales)

    output_file = os.path.join(OUTPUT_FOLDER, "sales.csv")
    df.to_csv(output_file, index=False)

    print(f"Sales data saved successfully to {output_file}")
    print(df.head())

except requests.exceptions.RequestException as e:
    print(f"Error fetching sales data: {e}")