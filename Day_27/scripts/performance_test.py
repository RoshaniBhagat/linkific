import os
import time
import pandas as pd

from validation import split_valid_invalid
from transform import transform_data


BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)


def run_performance(file_path):

    start = time.perf_counter()

    df = pd.read_csv(file_path)

    extract_time = time.perf_counter()

    valid, invalid = split_valid_invalid(df)

    validation_time = time.perf_counter()

    transformed = transform_data(valid)

    transform_time = time.perf_counter()

    total_time = time.perf_counter() - start

    return {
        "rows": len(df),
        "valid_rows": len(valid),
        "invalid_rows": len(invalid),
        "extract_seconds": extract_time - start,
        "validation_seconds": validation_time - extract_time,
        "transform_seconds": transform_time - validation_time,
        "total_seconds": total_time
    }


if __name__ == "__main__":

    files = [
        "data/synthetic_small.csv",
        "data/synthetic_large.csv"
    ]

    results = []

    for file in files:

        print(f"\nTesting: {file}")

        result = run_performance(file)

        results.append(result)

        print(result)

    pd.DataFrame(results).to_csv(
        "outputs/performance_results.csv",
        index=False
    )

    print("\nPerformance testing completed.")