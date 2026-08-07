import pandas as pd

from database.connection import get_connection


def load_products():

    df = pd.read_csv("data/products.csv")

    conn = get_connection()
    cursor = conn.cursor()

    for _, row in df.iterrows():

        cursor.execute("""

        INSERT INTO warehouse.dim_product
        (

            product_id,

            product_name,

            category,

            sub_category,

            brand,

            price

        )

        VALUES(%s,%s,%s,%s,%s,%s)

        ON CONFLICT(product_id)

        DO NOTHING;

        """,

        (

            int(row["product_id"]),

            row["product_name"],

            row["category"],

            row["sub_category"],

            row["brand"],

            float(row["price"])

        ))

    conn.commit()

    cursor.close()

    conn.close()

    print("Product Dimension Loaded Successfully")


if __name__ == "__main__":
    load_products()