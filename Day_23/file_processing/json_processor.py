import os
import pandas as pd

from config.config import STAGING_DIR
from utils.logger import logger

INPUT_FILE = "sample_files/products.json"

OUTPUT_DIR = os.path.join(STAGING_DIR, "files")
os.makedirs(OUTPUT_DIR, exist_ok=True)


def process_json():

    try:

        logger.info("Reading JSON")

        df = pd.read_json(INPUT_FILE)

        print(df)

        output = os.path.join(OUTPUT_DIR, "products_processed.csv")

        df.to_csv(output, index=False)

        logger.info("JSON Processed")

    except Exception as e:

        logger.error(e)

        print(e)


if __name__ == "__main__":

    process_json()