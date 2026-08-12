import pandas as pd


def transform_data(df):

    df = df.copy()

    df["name"] = df["name"].astype(str).str.strip()

    df["email"] = (
        df["email"]
        .astype(str)
        .str.strip()
        .str.lower()
    )

    df["city"] = (
        df["city"]
        .astype(str)
        .str.strip()
        .str.title()
    )

    df["amount"] = df["amount"].round(2)

    return df


if __name__ == "__main__":

    input_file = "data/synthetic_small.csv"
    output_file = "outputs/transformed.csv"

    df = pd.read_csv(input_file)

    transformed = transform_data(df)

    transformed.to_csv(
        output_file,
        index=False
    )

    print("Transformation completed.")