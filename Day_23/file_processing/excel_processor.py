import os
import pandas as pd

from config.config import STAGING_DIR
from utils.logger import logger

# Input Excel file
INPUT_FILE = "sample_files/employees.xlsx"

# Output directory
OUTPUT_DIR = os.path.join(STAGING_DIR, "files")
os.makedirs(OUTPUT_DIR, exist_ok=True)


def process_excel():
    try:
        logger.info("Reading Excel file...")

        # Check if file exists
        if not os.path.exists(INPUT_FILE):
            raise FileNotFoundError(f"File not found: {INPUT_FILE}")

        # Read Excel file
        df = pd.read_excel(INPUT_FILE, engine="openpyxl")

        print("\nExcel Data:")
        print(df.head())

        # Output CSV path
        output_file = os.path.join(OUTPUT_DIR, "employees_processed.csv")

        # Save as CSV
        df.to_csv(output_file, index=False)

        logger.info(f"Excel processed successfully. Output saved to: {output_file}")
        print(f"\n✅ File processed successfully!")
        print(f"Saved to: {output_file}")

    except Exception as e:
        logger.error(f"Error processing Excel file: {e}")
        print(f"\n❌ Error: {e}")


if __name__ == "__main__":
    process_excel()