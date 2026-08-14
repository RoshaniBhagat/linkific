import os
import pandas as pd


# =========================================================
# DAY 29 - PIPELINE VALIDATION
# =========================================================

def check_file(file_path):
    """
    Check whether a file exists and can be loaded.
    """

    print("\n" + "-" * 60)
    print(f"Checking: {file_path}")

    if not os.path.exists(file_path):
        print("STATUS: FAIL")
        print("Reason: File does not exist.")
        return False

    print("File exists: YES")

    try:
        df = pd.read_csv(file_path)

        print("CSV readable: YES")
        print(f"Rows    : {len(df)}")
        print(f"Columns : {len(df.columns)}")

        return True

    except Exception as e:

        print("STATUS: FAIL")
        print(f"Reason: {e}")

        return False


def main():

    print("=" * 60)
    print("DAY 29 - PIPELINE VALIDATION")
    print("=" * 60)

    # -----------------------------------------------------
    # Day 28 data directory
    # -----------------------------------------------------

    data_directory = "Day_28/data"

    print(f"\nData directory: {data_directory}")

    # -----------------------------------------------------
    # Check directory
    # -----------------------------------------------------

    if not os.path.exists(data_directory):

        print("\nERROR: Day_28/data directory was not found.")
        print("Please check your Day 28 folder structure.")
        return

    print("Data directory exists: YES")

    # -----------------------------------------------------
    # Find CSV files automatically
    # -----------------------------------------------------

    csv_files = [
        file
        for file in os.listdir(data_directory)
        if file.lower().endswith(".csv")
    ]

    # -----------------------------------------------------
    # Check whether CSV files exist
    # -----------------------------------------------------

    print("\nCSV files found:")

    if not csv_files:

        print("No CSV files found.")
        return

    for file in csv_files:
        print(f"  - {file}")

    # -----------------------------------------------------
    # Test every CSV file
    # -----------------------------------------------------

    results = []

    for file in csv_files:

        file_path = os.path.join(
            data_directory,
            file
        )

        result = check_file(file_path)

        results.append(result)

    # -----------------------------------------------------
    # Final result
    # -----------------------------------------------------

    print("\n" + "=" * 60)
    print("FINAL PIPELINE VALIDATION RESULT")
    print("=" * 60)

    if all(results):

        print("STATUS: PASS")
        print("All CSV files were found and loaded successfully.")

    else:

        print("STATUS: REVIEW REQUIRED")
        print("One or more CSV files could not be loaded.")

    print("=" * 60)


# =========================================================
# PROGRAM START
# =========================================================

if __name__ == "__main__":
    main()