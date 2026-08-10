import csv
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "data" / "input.csv"
EXTRACTED_FILE = BASE_DIR / "data" / "extracted.csv"


def extract_data():
    print("Starting data extraction...")

    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"Input file not found: {INPUT_FILE}")

    with open(INPUT_FILE, "r", newline="", encoding="utf-8") as source:
        reader = csv.DictReader(source)
        rows = list(reader)

    with open(EXTRACTED_FILE, "w", newline="", encoding="utf-8") as target:
        writer = csv.DictWriter(
            target,
            fieldnames=reader.fieldnames
        )

        writer.writeheader()
        writer.writerows(rows)

    print(f"Extracted {len(rows)} records.")
    print(f"Extracted file created: {EXTRACTED_FILE}")


if __name__ == "__main__":
    extract_data()