import csv
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_FILE = BASE_DIR / "data" / "output.csv"


def quality_check():
    print("Starting data quality checks...")

    if not OUTPUT_FILE.exists():
        raise FileNotFoundError(
            f"Output file not found: {OUTPUT_FILE}"
        )

    with open(OUTPUT_FILE, "r", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    if not rows:
        raise ValueError("Data quality check failed: output is empty.")

    required_columns = [
        "customer_id",
        "name",
        "age",
        "city",
        "purchase_amount",
        "customer_category"
    ]

    actual_columns = rows[0].keys()

    for column in required_columns:
        if column not in actual_columns:
            raise ValueError(
                f"Missing required column: {column}"
            )

    # Null check
    for row_number, row in enumerate(rows, start=1):
        for column in required_columns:
            if not row[column].strip():
                raise ValueError(
                    f"Null value found in {column}, row {row_number}"
                )

    # Age validation
    for row_number, row in enumerate(rows, start=1):
        age = int(row["age"])

        if age < 18:
            raise ValueError(
                f"Invalid age found at row {row_number}: {age}"
            )

    # Purchase amount validation
    for row_number, row in enumerate(rows, start=1):
        amount = float(row["purchase_amount"])

        if amount < 0:
            raise ValueError(
                f"Negative purchase amount at row {row_number}"
            )

    # Duplicate customer ID check
    customer_ids = [row["customer_id"] for row in rows]

    if len(customer_ids) != len(set(customer_ids)):
        raise ValueError(
            "Duplicate customer IDs found."
        )

    print("Data quality checks passed successfully.")
    print(f"Validated records: {len(rows)}")


if __name__ == "__main__":
    quality_check()