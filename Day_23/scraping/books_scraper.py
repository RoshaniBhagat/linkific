import os
import requests
import pandas as pd
from bs4 import BeautifulSoup

from utils.logger import logger
from utils.rate_limiter import wait
from config.config import STAGING_DIR

BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"

SAVE_PATH = os.path.join(STAGING_DIR, "scraped")
os.makedirs(SAVE_PATH, exist_ok=True)


def scrape_books():

    books = []

    try:

        logger.info("Starting Book Scraping")

        # Website currently has 50 pages
        for page in range(1, 51):

            print(f"Scraping Page {page}")

            response = requests.get(BASE_URL.format(page), timeout=10)

            response.raise_for_status()

            soup = BeautifulSoup(response.text, "lxml")

            all_books = soup.find_all("article", class_="product_pod")

            for book in all_books:

                title = book.h3.a["title"]

                price = book.find("p", class_="price_color").text

                availability = book.find(
                    "p",
                    class_="instock availability"
                ).text.strip()

                books.append({
                    "title": title,
                    "price": price,
                    "availability": availability
                })

            wait(1)

        df = pd.DataFrame(books)

        output_file = os.path.join(SAVE_PATH, "books.csv")

        df.to_csv(output_file, index=False)

        logger.info(f"{len(df)} books saved")

        print(df.head())

    except Exception as e:

        logger.error(e)

        print(e)


if __name__ == "__main__":

    scrape_books()