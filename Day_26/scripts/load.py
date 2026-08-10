import csv
from pathlib import Path
import shutil


BASE_DIR = Path(__file__).resolve().parent.parent

TRANSFORMED_FILE = BASE_DIR / "data" / "transformed.csv"
OUTPUT_FILE = BASE_DIR / "data" / "output.csv"


def load_data():
    print("Starting data loading...")

    if not TRANSFORMED_FILE.exists():
        raise FileNotFoundError(
            f"Transformed file not found: {TRANSFORMED_FILE}"
        )

    shutil.copyfile(TRANSFORMED_FILE, OUTPUT_FILE)

    with open(OUTPUT_FILE, "r", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    print(f"Loaded {len(rows)} records.")
    print(f"Output file created: {OUTPUT_FILE}")


if __name__ == "__main__":
    load_data()