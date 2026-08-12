import os
import pandas as pd
import psycopg2

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": os.getenv("DB_PORT", "5432"),
    "database": os.getenv("DB_NAME", "day27_testing"),
    "user": os.getenv("DB_USER", "postgres"),
    "password": "1234"
}


def get_connection():
    return psycopg2.connect(**DB_CONFIG)


def load_data(df):
    connection = get_connection()
    cursor = connection.cursor()

    query = """
        INSERT INTO customers_test
        (customer_id, name, email, age, city, amount)
        VALUES (%s, %s, %s, %s, %s, %s)
        ON CONFLICT (customer_id)
        DO NOTHING;
    """

    for _, row in df.iterrows():
        cursor.execute(
            query,
            (
                int(row["customer_id"]),
                row["name"],
                row["email"],
                int(row["age"]),
                row["city"],
                float(row["amount"])
            )
        )

    connection.commit()

    cursor.close()
    connection.close()

    print(f"{len(df)} rows processed.")


if __name__ == "__main__":
    df = pd.read_csv("outputs/transformed.csv")
    load_data(df)