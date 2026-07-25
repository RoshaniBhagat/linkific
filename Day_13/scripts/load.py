import pandas as pd


def load_data():
    df = pd.read_csv("data/output.csv")

    print("Loading Data...")

    print(df)

    print("Data loaded successfully.")