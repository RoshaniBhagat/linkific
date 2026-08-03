import pandas as pd
import os

# List of CSV files
files = [
    "Day_20/data/ecommerce/customers.csv",
    "Day_20/data/ecommerce/products.csv",
    "Day_20/data/ecommerce/orders.csv",
    "Day_20/data/hr/departments.csv",
    "Day_20/data/hr/employees.csv",
    "Day_20/data/finance/accounts.csv",
    "Day_20/data/finance/transactions.csv",
    "Day_20/data/finance/loans.csv"
]

print("=" * 50)
print("DATA VALIDATION REPORT")
print("=" * 50)

for file in files:

    if os.path.exists(file):

        df = pd.read_csv(file)

        print(f"\nFile : {file}")
        print(f"Rows : {len(df)}")
        print(f"Columns : {len(df.columns)}")
        print(f"Missing Values : {df.isnull().sum().sum()}")

    else:
        print(f"{file} not found!")

print("\nValidation Completed Successfully!")