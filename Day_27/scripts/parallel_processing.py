import pandas as pd
import time

from concurrent.futures import ThreadPoolExecutor


def process_chunk(chunk):

    chunk = chunk.copy()

    chunk["email"] = (
        chunk["email"]
        .astype(str)
        .str.lower()
        .str.strip()
    )

    chunk["city"] = (
        chunk["city"]
        .astype(str)
        .str.title()
        .str.strip()
    )

    return chunk


def parallel_transform(df, workers=4):

    chunk_size = (len(df) + workers - 1) // workers

    chunks = [
        df.iloc[i:i + chunk_size].copy()
        for i in range(0, len(df), chunk_size)
    ]

    with ThreadPoolExecutor(max_workers=workers) as executor:

        results = list(
            executor.map(
                process_chunk,
                chunks
            )
        )

    return pd.concat(
        results,
        ignore_index=True
    )


if __name__ == "__main__":

    df = pd.read_csv(
        "data/synthetic_large.csv"
    )

    start = time.perf_counter()

    result = parallel_transform(df)

    duration = time.perf_counter() - start

    print(
        f"Parallel processing time: "
        f"{duration:.4f} seconds"
    )

    result.to_csv(
        "outputs/parallel_transformed.csv",
        index=False
    )