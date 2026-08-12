import pandas as pd
import time


def test_large_dataset_processing():

    df = pd.read_csv(
        "data/synthetic_large.csv"
    )

    start = time.perf_counter()

    result = df[
        (df["age"] >= 18)
        & (df["age"] <= 100)
        & (df["amount"] >= 0)
    ]

    duration = time.perf_counter() - start

    assert len(result) > 0

    print(
        f"\nProcessed {len(df)} rows "
        f"in {duration:.4f} seconds"
    )

    assert duration < 10