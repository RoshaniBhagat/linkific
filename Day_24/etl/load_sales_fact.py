import pandas as pd
from database.connection import get_connection


def load_sales():

    df = pd.read_csv("data/sales.csv")

    conn = get_connection()
    cursor = conn.cursor()

    for _, row in df.iterrows():

        # Customer Key
        cursor.execute("""
            SELECT customer_key
            FROM warehouse.dim_customer
            WHERE customer_id=%s
            AND is_current=TRUE
        """, (int(row["customer_id"]),))

        customer_key = cursor.fetchone()[0]

        # Product Key
        cursor.execute("""
            SELECT product_key, price
            FROM warehouse.dim_product
            WHERE product_id=%s
            AND is_current=TRUE
        """, (int(row["product_id"]),))

        product = cursor.fetchone()

        product_key = product[0]
        price = float(product[1])

        # Store Key
        cursor.execute("""
            SELECT store_key
            FROM warehouse.dim_store
            WHERE store_id=%s
        """, (int(row["store_id"]),))

        store_key = cursor.fetchone()[0]

        # Date Key
        date_key = int(str(row["order_date"]).replace("-", ""))

        quantity = int(row["quantity"])

        unit_price = price

        discount = unit_price * quantity * 0.10

        sales_amount = (unit_price * quantity) - discount

        cost = unit_price * quantity * 0.70

        profit = sales_amount - cost

        cursor.execute("""
        INSERT INTO warehouse.fact_sales
        (
            customer_key,
            product_key,
            store_key,
            date_key,
            order_id,
            quantity,
            unit_price,
            discount,
            sales_amount,
            cost,
            profit
        )
        VALUES
        (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """,
        (
            customer_key,
            product_key,
            store_key,
            date_key,
            int(row["order_id"]),
            quantity,
            unit_price,
            discount,
            sales_amount,
            cost,
            profit
        ))

    conn.commit()

    cursor.close()
    conn.close()

    print("Fact Table Loaded Successfully")


if __name__ == "__main__":
    load_sales()