import pandas as pd


def transform_products(file_path):

    df = pd.read_csv(file_path)

    # Standardize column names
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
    )

    # Remove duplicate product IDs
    df = df.drop_duplicates(
        subset=["product_id"]
    )

    # Convert product ID
    df["product_id"] = pd.to_numeric(
        df["product_id"],
        errors="coerce"
    )

    # Convert price
    df["price"] = pd.to_numeric(
        df["price"],
        errors="coerce"
    )

    # Clean product name
    df["product_name"] = (
        df["product_name"]
        .astype(str)
        .str.strip()
    )

    # Clean category
    df["category"] = (
        df["category"]
        .astype(str)
        .str.strip()
        .str.title()
    )

    # Remove records without product ID
    df = df.dropna(
        subset=["product_id"]
    )

    # Remove records without price
    df = df.dropna(
        subset=["price"]
    )

    # Product ID should be integer
    df["product_id"] = (
        df["product_id"]
        .astype(int)
    )

    # Remove invalid negative prices
    df = df[df["price"] >= 0]

    return df