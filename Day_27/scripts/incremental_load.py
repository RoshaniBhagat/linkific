import os
import pandas as pd
import psycopg2


DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": os.getenv("DB_PORT", "5432"),
    "database": os.getenv("DB_NAME", "day27_testing"),
    "user": os.getenv("DB_USER", "postgres"),
    "password": os.getenv("1234", "postgres")
}


def get_existing_ids():

    connection = psycopg2.connect(**DB_CONFIG)

    cursor = connection.cursor()

    cursor.execute(
        "SELECT customer_id FROM customers_test"
    )

    ids = {
        row[0]
        for row in cursor.fetchall()
    }

    cursor.close()
    connection.close()

    return ids


def incremental_load(df):

    existing_ids = get_existing_ids()

    new_data = df[
        ~df["customer_id"].isin(existing_ids)
    ]

    print(
        f"Existing rows: {len(existing_ids)}"
    )

    print(
        f"New rows: {len(new_data)}"
    )

    return new_data


if __name__ == "__main__":

    df = pd.read_csv(
        "data/synthetic_small.csv"
    )

    new_data = incremental_load(df)

    new_data.to_csv(
        "outputs/incremental_data.csv",
        index=False
    )