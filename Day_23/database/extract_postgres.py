import os
import pandas as pd
from sqlalchemy import create_engine

from config.config import (
    DB_HOST,
    DB_PORT,
    DB_NAME,
    DB_USER,
    DB_PASSWORD,
    STAGING_DIR
)

from utils.logger import logger

OUTPUT_DIR = os.path.join(STAGING_DIR, "database")
os.makedirs(OUTPUT_DIR, exist_ok=True)


def extract_data():

    try:

        logger.info("Connecting to PostgreSQL")

        engine = create_engine(
            f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
        )

        query = """
        SELECT *
        FROM customers;
        """

        df = pd.read_sql(query, engine)

        print(df)

        output = os.path.join(
            OUTPUT_DIR,
            "customers_database.csv"
        )

        df.to_csv(output, index=False)

        logger.info("Database Extraction Completed")

    except Exception as e:

        logger.error(e)

        print(e)


if __name__ == "__main__":

    extract_data()