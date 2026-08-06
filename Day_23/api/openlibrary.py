import os
import json
import requests

from utils.logger import logger
from utils.rate_limiter import wait
from config.config import OPENLIBRARY_URL, STAGING_DIR


SAVE_PATH = os.path.join(STAGING_DIR, "api")
os.makedirs(SAVE_PATH, exist_ok=True)


def fetch_books():

    try:

        logger.info("Fetching OpenLibrary Books")

        response = requests.get(OPENLIBRARY_URL, timeout=15)

        response.raise_for_status()

        data = response.json()

        with open(os.path.join(SAVE_PATH, "books.json"), "w", encoding="utf-8") as f:

            json.dump(data, f, indent=4)

        logger.info("Books Saved")

        wait(2)

        return data

    except Exception as e:

        logger.error(e)

        print(e)

        return {}


if __name__ == "__main__":

    fetch_books()