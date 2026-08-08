import pandas as pd


def transform_customers(file_path):

    df = pd.read_csv(file_path)

    # Standardize column names
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
    )

    # Remove duplicate customer IDs
    df = df.drop_duplicates(
        subset=["customer_id"]
    )

    # Convert customer ID
    df["customer_id"] = pd.to_numeric(
        df["customer_id"],
        errors="coerce"
    )

    # Convert age
    df["age"] = pd.to_numeric(
        df["age"],
        errors="coerce"
    )

    # Clean text
    df["name"] = (
        df["name"]
        .astype(str)
        .str.strip()
    )

    df["email"] = (
        df["email"]
        .astype(str)
        .str.strip()
        .str.lower()
    )

    df["city"] = (
        df["city"]
        .astype(str)
        .str.strip()
        .str.title()
    )

    # Remove records without customer ID
    df = df.dropna(
        subset=["customer_id"]
    )

    df["customer_id"] = (
        df["customer_id"]
        .astype(int)
    )

    return df