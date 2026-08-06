import os
import pandas as pd
from sqlalchemy import create_engine

from config.config import *

LAST_ID = 3

OUTPUT_DIR = os.path.join(STAGING_DIR, "database")
os.makedirs(OUTPUT_DIR, exist_ok=True)


def incremental_load():

    engine = create_engine(
        f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    )

    query = f"""
    SELECT *
    FROM customers
    WHERE customer_id > {LAST_ID};
    """

    df = pd.read_sql(query, engine)

    print(df)

    df.to_csv(
        os.path.join(
            OUTPUT_DIR,
            "incremental_customers.csv"
        ),
        index=False
    )


if __name__ == "__main__":

    incremental_load()