import os
import pandas as pd

from config.config import STAGING_DIR
from utils.logger import logger

INPUT_FILE = "sample_files/customers.csv"

OUTPUT_DIR = os.path.join(STAGING_DIR, "files")
os.makedirs(OUTPUT_DIR, exist_ok=True)


def process_csv():

    try:

        logger.info("Reading CSV")

        df = pd.read_csv(INPUT_FILE)

        print(df)

        output = os.path.join(OUTPUT_DIR, "customers_processed.csv")

        df.to_csv(output, index=False)

        logger.info("CSV Saved")

    except Exception as e:

        logger.error(e)

        print(e)


if __name__ == "__main__":

    process_csv()