import pandas as pd
import os

file_path = "Day_28/data/fact_sales.csv"

print("=" * 50)
print("CHECKING INPUT FILE")
print("=" * 50)
print(f"File path: {file_path}")

if not os.path.exists(file_path):
    print("\nERROR: File not found.")
    print("Please check the location of fact_sales.csv.")
else:
    print("\nFile found successfully!")

    df = pd.read_csv(file_path)

    print(f"Total records: {len(df)}")
    print(f"Total columns: {len(df.columns)}")

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate records:")
    print(df.duplicated().sum())

    print("\nData Types:")
    print(df.dtypes)

    if "quantity" in df.columns:
        invalid_quantity = (df["quantity"] <= 0).sum()
        print(f"\nInvalid quantity records: {invalid_quantity}")

    if "sales_amount" in df.columns:
        invalid_sales = (df["sales_amount"] < 0).sum()
        print(f"Invalid sales amount records: {invalid_sales}")

    print("\nData quality test completed.")