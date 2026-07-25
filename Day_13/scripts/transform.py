import pandas as pd


def transform_data():
    df = pd.read_csv("data/input.csv")

    df["Salary"] = df["Salary"] * 1.10

    df.to_csv("data/output.csv", index=False)

    print("Data transformed successfully.")