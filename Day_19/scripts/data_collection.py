"""
Data Collection Module

This script loads the dataset and displays
basic information.
"""

import pandas as pd

FILE_PATH = "Day_19/data/sample_data.csv"

try:

    data = pd.read_csv(FILE_PATH)

    print("=" * 50)
    print("DATA LOADED SUCCESSFULLY")
    print("=" * 50)

    print()

    print("First Five Rows")

    print(data.head())

    print()

    print("Dataset Information")

    print(data.info())

    print()

    print("Shape")

    print(data.shape)

    print()

    print("Columns")

    print(data.columns)

    print()

    print("Missing Values")

    print(data.isnull().sum())

except FileNotFoundError:

    print("Dataset not found.")