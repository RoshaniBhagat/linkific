import pandas as pd


def extract_data():
    data = {
        "Name": ["Alice", "Bob", "Charlie"],
        "Age": [25, 30, 35],
        "Salary": [50000, 60000, 70000],
    }

    df = pd.DataFrame(data)

    df.to_csv("data/input.csv", index=False)

    print("Data extracted successfully.")