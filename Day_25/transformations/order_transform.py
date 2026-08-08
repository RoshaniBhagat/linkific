import pandas as pd


def transform_orders(
    orders_file,
    products_file
):

    orders = pd.read_csv(
        orders_file
    )

    products = pd.read_csv(
        products_file
    )

    # Standardize columns
    orders.columns = (
        orders.columns
        .str.strip()
        .str.lower()
    )

    products.columns = (
        products.columns
        .str.strip()
        .str.lower()
    )

    # Remove duplicates
    orders = orders.drop_duplicates(
        subset=["order_id"]
    )

    # Convert IDs
    orders["order_id"] = pd.to_numeric(
        orders["order_id"],
        errors="coerce"
    )

    orders["customer_id"] = pd.to_numeric(
        orders["customer_id"],
        errors="coerce"
    )

    orders["product_id"] = pd.to_numeric(
        orders["product_id"],
        errors="coerce"
    )

    # Convert quantity
    orders["quantity"] = pd.to_numeric(
        orders["quantity"],
        errors="coerce"
    )

    # Convert date
    orders["order_date"] = pd.to_datetime(
        orders["order_date"],
        errors="coerce"
    )

    # Clean status
    orders["status"] = (
        orders["status"]
        .astype(str)
        .str.strip()
        .str.title()
    )

    # Remove invalid mandatory values
    orders = orders.dropna(
        subset=[
            "order_id",
            "customer_id",
            "product_id",
            "quantity",
            "order_date"
        ]
    )

    # Quantity must be positive
    orders = orders[
        orders["quantity"] > 0
    ]

    # Prepare product lookup
    product_lookup = products[
        [
            "product_id",
            "price"
        ]
    ]

    # JOIN orders with products
    orders = orders.merge(
        product_lookup,
        on="product_id",
        how="left"
    )

    # Calculate revenue
    orders["revenue"] = (
        orders["quantity"] *
        orders["price"]
    )

    # Convert ID types
    orders["order_id"] = (
        orders["order_id"]
        .astype(int)
    )

    orders["customer_id"] = (
        orders["customer_id"]
        .astype(int)
    )

    orders["product_id"] = (
        orders["product_id"]
        .astype(int)
    )

    orders["quantity"] = (
        orders["quantity"]
        .astype(int)
    )

    return orders