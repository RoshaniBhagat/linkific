import os
import random
import pandas as pd
import numpy as np
from faker import Faker

fake = Faker()

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")

os.makedirs(DATA_DIR, exist_ok=True)


def generate_normal_data(rows=1000):
    data = []

    for i in range(1, rows + 1):
        data.append({
            "customer_id": i,
            "name": fake.name(),
            "email": fake.email(),
            "age": random.randint(18, 70),
            "city": random.choice([
                "Mangalore",
                "Bangalore",
                "Mysore",
                "Hubli",
                "Sirsi",
                "Udupi"
            ]),
            "amount": round(random.uniform(100, 50000), 2)
        })

    return pd.DataFrame(data)


def add_edge_cases(df):
    edge = df.copy()

    # Missing name
    edge.loc[0, "name"] = None

    # Missing email
    edge.loc[1, "email"] = None

    # Invalid age
    edge.loc[2, "age"] = -5

    # Very high age
    edge.loc[3, "age"] = 150

    # Negative amount
    edge.loc[4, "amount"] = -100

    # Invalid email
    edge.loc[5, "email"] = "invalid-email"

    # Duplicate customer ID
    duplicate = edge.iloc[[6]].copy()
    edge = pd.concat([edge, duplicate], ignore_index=True)

    return edge


def generate_large_data(rows=100000):
    return generate_normal_data(rows)


def main():

    print("Generating small dataset...")

    small = generate_normal_data(1000)
    small.to_csv(
        os.path.join(DATA_DIR, "synthetic_small.csv"),
        index=False
    )

    print("Generating edge-case dataset...")

    edge = add_edge_cases(small)
    edge.to_csv(
        os.path.join(DATA_DIR, "edge_cases.csv"),
        index=False
    )

    print("Generating invalid dataset...")

    invalid = edge.copy()

    invalid.loc[10, "email"] = "wrong-email"
    invalid.loc[11, "age"] = -20
    invalid.loc[12, "amount"] = -500

    invalid.to_csv(
        os.path.join(DATA_DIR, "invalid_data.csv"),
        index=False
    )

    print("Generating large dataset...")

    large = generate_large_data(100000)
    large.to_csv(
        os.path.join(DATA_DIR, "synthetic_large.csv"),
        index=False
    )

    print("\nData generation completed.")

    print(f"Small dataset: {len(small)} rows")
    print(f"Edge dataset: {len(edge)} rows")
    print(f"Invalid dataset: {len(invalid)} rows")
    print(f"Large dataset: {len(large)} rows")


if __name__ == "__main__":
    main()