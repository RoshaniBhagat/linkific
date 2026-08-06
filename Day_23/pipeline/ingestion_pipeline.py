from api.jsonplaceholder import fetch_posts
from api.fakestore import fetch_products
from api.openlibrary import fetch_books

from scraping.books_scraper import scrape_books

from file_processing.csv_processor import process_csv
from file_processing.excel_processor import process_excel
from file_processing.json_processor import process_json

from database.extract_postgres import extract_data
from database.incremental_extract import incremental_load

from utils.logger import logger


def main():

    logger.info("=" * 60)
    logger.info("DAY 23 INGESTION PIPELINE STARTED")
    logger.info("=" * 60)

    tasks = [
        ("JSONPlaceholder API", fetch_posts),
        ("FakeStore API", fetch_products),
        ("OpenLibrary API", fetch_books),
        ("Books Scraping", scrape_books),
        ("CSV Processing", process_csv),
        ("Excel Processing", process_excel),
        ("JSON Processing", process_json),
        ("Database Extraction", extract_data),
        ("Incremental Extraction", incremental_load)
    ]

    for task_name, task_function in tasks:

        try:

            print(f"\nRunning : {task_name}")

            logger.info(f"Running {task_name}")

            task_function()

            print(f"{task_name} Completed")

            logger.info(f"{task_name} Completed Successfully")

        except Exception as e:

            print(f"{task_name} Failed")

            logger.error(f"{task_name} Failed : {e}")

    logger.info("=" * 60)
    logger.info("PIPELINE FINISHED")
    logger.info("=" * 60)

    print("\nAll Tasks Completed")


if __name__ == "__main__":
    main()