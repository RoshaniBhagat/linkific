"""
File: preprocess.py

Purpose:
--------
This script performs data preprocessing.

Tasks:
1. Load dataset
2. Check missing values
3. Remove duplicate rows
4. Fill missing values
5. Encode Gender column
6. Save cleaned dataset
"""

import pandas as pd

INPUT_FILE = "Day_19/data/sample_data.csv"
OUTPUT_FILE = "Day_19/data/cleaned_data.csv"


def load_data(path):
    """Load CSV dataset."""
    return pd.read_csv(path)


def clean_data(df):
    """Perform preprocessing."""

    print("=" * 60)
    print("DATA PREPROCESSING")
    print("=" * 60)

    print("\nInitial Shape:", df.shape)

    # Missing values
    print("\nMissing Values:")
    print(df.isnull().sum())

    # Remove duplicates
    duplicate_rows = df.duplicated().sum()
    print("\nDuplicate Rows:", duplicate_rows)

    df = df.drop_duplicates()

    # Fill missing numeric values
    numeric_columns = df.select_dtypes(include="number").columns

    for column in numeric_columns:
        df[column] = df[column].fillna(df[column].mean())

    # Fill missing categorical values
    categorical_columns = df.select_dtypes(include="object").columns

    for column in categorical_columns:
        df[column] = df[column].fillna(df[column].mode()[0])

    # Encode Gender
    gender_encoding = {
        "Male": 1,
        "Female": 0
    }

    df["Gender"] = df["Gender"].map(gender_encoding)

    print("\nFinal Shape:", df.shape)

    return df


def save_data(df, path):
    df.to_csv(path, index=False)
    print("\nCleaned dataset saved to:")
    print(path)


def main():
    df = load_data(INPUT_FILE)
    cleaned_df = clean_data(df)
    save_data(cleaned_df, OUTPUT_FILE)


if __name__ == "__main__":
    main()