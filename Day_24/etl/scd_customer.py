import pandas as pd
from datetime import date
from database.connection import get_connection


def load_customer_scd():

    df = pd.read_csv("data/customers.csv")

    conn = get_connection()
    cursor = conn.cursor()

    for _, row in df.iterrows():

        customer_id = int(row["customer_id"])

        cursor.execute("""
        SELECT customer_key,
               first_name,
               last_name,
               gender,
               city,
               state,
               country,
               email
        FROM warehouse.dim_customer
        WHERE customer_id=%s
        AND is_current=TRUE
        """, (customer_id,))

        existing = cursor.fetchone()

        if existing is None:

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
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
            """,
            (
                customer_id,
                row["first_name"],
                row["last_name"],
                row["gender"],
                row["city"],
                row["state"],
                row["country"],
                row["email"]
            ))

        else:

            old_city = existing[4]
            new_city = row["city"]

            if old_city != new_city:

                cursor.execute("""
                UPDATE warehouse.dim_customer
                SET
                    end_date=%s,
                    is_current=FALSE
                WHERE customer_key=%s
                """,
                (
                    date.today(),
                    existing[0]
                ))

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
                """,
                (
                    customer_id,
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

    print("SCD Type 2 Processing Completed")


if __name__ == "__main__":
    load_customer_scd()