import os
import time
import pandas as pd

from validation import split_valid_invalid
from transform import transform_data
from load import load_data


BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

INPUT_FILE = os.path.join(
    BASE_DIR,
    "data",
    "synthetic_small.csv"
)

OUTPUT_DIR = os.path.join(
    BASE_DIR,
    "outputs"
)


def run_pipeline():

    start_time = time.perf_counter()

    print("STEP 1: Extract")

    df = pd.read_csv(INPUT_FILE)

    print(f"Extracted {len(df)} rows.")

    print("STEP 2: Validate")

    valid_data, invalid_data = split_valid_invalid(df)

    print(f"Valid rows: {len(valid_data)}")
    print(f"Invalid rows: {len(invalid_data)}")

    print("STEP 3: Transform")

    transformed = transform_data(valid_data)

    transformed_file = os.path.join(
        OUTPUT_DIR,
        "transformed.csv"
    )

    rejected_file = os.path.join(
        OUTPUT_DIR,
        "rejected.csv"
    )

    transformed.to_csv(
        transformed_file,
        index=False
    )

    invalid_data.to_csv(
        rejected_file,
        index=False
    )

    print("STEP 4: Load")

    load_data(transformed)

    end_time = time.perf_counter()

    duration = end_time - start_time

    print("\nPipeline completed.")
    print(f"Total time: {duration:.4f} seconds")


if __name__ == "__main__":
    run_pipeline()