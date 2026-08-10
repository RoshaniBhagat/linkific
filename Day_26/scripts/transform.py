import csv
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent

EXTRACTED_FILE = BASE_DIR / "data" / "extracted.csv"
TRANSFORMED_FILE = BASE_DIR / "data" / "transformed.csv"


def transform_data():
    print("Starting data transformation...")

    if not EXTRACTED_FILE.exists():
        raise FileNotFoundError(
            f"Extracted file not found: {EXTRACTED_FILE}"
        )

    with open(EXTRACTED_FILE, "r", newline="", encoding="utf-8") as source:
        reader = csv.DictReader(source)

        transformed_rows = []

        for row in reader:

            # Handle missing age
            if not row["age"]:
                row["age"] = "0"

            age = int(row["age"])
            purchase_amount = float(row["purchase_amount"])

            # Business rule:
            # Keep customers whose age is >= 18
            if age < 18:
                continue

            # Add customer category
            if purchase_amount >= 2500:
                category = "High Value"
            elif purchase_amount >= 1500:
                category = "Medium Value"
            else:
                category = "Low Value"

            row["purchase_amount"] = str(purchase_amount)
            row["customer_category"] = category

            transformed_rows.append(row)

    fieldnames = [
        "customer_id",
        "name",
        "age",
        "city",
        "purchase_amount",
        "customer_category"
    ]

    with open(
        TRANSFORMED_FILE,
        "w",
        newline="",
        encoding="utf-8"
    ) as target:

        writer = csv.DictWriter(
            target,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(transformed_rows)

    print(f"Transformation completed.")
    print(f"Records after transformation: {len(transformed_rows)}")
    print(f"Transformed file created: {TRANSFORMED_FILE}")


if __name__ == "__main__":
    transform_data()