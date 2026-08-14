import os
import time
import pandas as pd


# =========================================================
# DAY 29 - PYTHON PERFORMANCE TEST
# =========================================================


def test_loading_performance(file_path):

    print("=" * 60)
    print("DAY 29 - PYTHON PERFORMANCE TEST")
    print("=" * 60)

    print(f"\nFile: {file_path}")

    # -----------------------------------------------------
    # Check file
    # -----------------------------------------------------

    if not os.path.exists(file_path):

        print("\nERROR: File not found.")
        print("Please check the file path.")

        return

    print("File found successfully.")

    # -----------------------------------------------------
    # Measure CSV loading time
    # -----------------------------------------------------

    start_time = time.perf_counter()

    df = pd.read_csv(file_path)

    end_time = time.perf_counter()

    loading_time = end_time - start_time

    # -----------------------------------------------------
    # Dataset information
    # -----------------------------------------------------

    print("\n" + "-" * 60)
    print("DATASET INFORMATION")
    print("-" * 60)

    print(f"Rows              : {len(df)}")
    print(f"Columns           : {len(df.columns)}")
    print(
        f"Memory usage      : "
        f"{df.memory_usage(deep=True).sum() / 1024:.2f} KB"
    )

    # -----------------------------------------------------
    # Performance result
    # -----------------------------------------------------

    print("\n" + "-" * 60)
    print("PERFORMANCE RESULT")
    print("-" * 60)

    print(f"CSV loading time  : {loading_time:.6f} seconds")

    # -----------------------------------------------------
    # Basic performance classification
    # -----------------------------------------------------

    if loading_time < 1:

        print("Performance: FAST")

    elif loading_time < 5:

        print("Performance: ACCEPTABLE")

    else:

        print("Performance: REVIEW REQUIRED")

    print("\n" + "=" * 60)
    print("PERFORMANCE TEST COMPLETED")
    print("=" * 60)


# =========================================================
# PROGRAM START
# =========================================================

if __name__ == "__main__":

    file_path = "Day_28/data/fact_sales.csv"

    test_loading_performance(file_path)