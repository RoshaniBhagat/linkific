import pandas as pd

from database.connection import get_connection


def load_stores():

    df = pd.read_csv("data/stores.csv")

    conn = get_connection()
    cursor = conn.cursor()

    for _, row in df.iterrows():

        cursor.execute("""

        INSERT INTO warehouse.dim_store
        (

            store_id,

            store_name,

            city,

            state,

            country,

            manager

        )

        VALUES(%s,%s,%s,%s,%s,%s)

        ON CONFLICT(store_id)

        DO NOTHING;

        """,

        (

            int(row["store_id"]),

            row["store_name"],

            row["city"],

            row["state"],

            row["country"],

            row["manager"]

        ))

    conn.commit()

    cursor.close()

    conn.close()

    print("Store Dimension Loaded Successfully")


if __name__ == "__main__":
    load_stores()