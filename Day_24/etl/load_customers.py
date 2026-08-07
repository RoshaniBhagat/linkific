import pandas as pd

from database.connection import get_connection


def load_customers():

    df = pd.read_csv("data/customers.csv")

    conn = get_connection()
    cursor = conn.cursor()

    for _, row in df.iterrows():

        cursor.execute("""

        INSERT INTO warehouse.dim_customer
        (

            customer_id,

            first_name,

            last_name,

            gender,

            city,

            state,

            country,

            email

        )

        VALUES(%s,%s,%s,%s,%s,%s,%s,%s)

        ON CONFLICT(customer_id)

        DO NOTHING;

        """,

        (

            int(row["customer_id"]),

            row["first_name"],

            row["last_name"],

            row["gender"],

            row["city"],

            row["state"],

            row["country"],

            row["email"]

        ))

    conn.commit()

    cursor.close()

    conn.close()

    print("Customer Dimension Loaded Successfully")


if __name__ == "__main__":
    load_customers()