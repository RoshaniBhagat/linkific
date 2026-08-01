"""
File: descriptive_analysis.py

Purpose:
--------
Perform descriptive statistics.
"""

import pandas as pd

INPUT_FILE = "Day_19/data/cleaned_data.csv"
OUTPUT_FILE = "Day_19/results/summary_statistics.csv"


def descriptive_statistics(df):

    print("=" * 60)
    print("DESCRIPTIVE STATISTICS")
    print("=" * 60)

    summary = df.describe()

    print(summary)

    summary.to_csv(OUTPUT_FILE)

    print("\nSummary statistics saved.")

    return summary


def additional_statistics(df):

    print("\nMean\n")
    print(df.mean(numeric_only=True))

    print("\nMedian\n")
    print(df.median(numeric_only=True))

    print("\nStandard Deviation\n")
    print(df.std(numeric_only=True))

    print("\nVariance\n")
    print(df.var(numeric_only=True))


def correlation(df):

    print("\nCorrelation Matrix\n")

    corr = df.corr(numeric_only=True)

    print(corr)

    return corr


def main():

    df = pd.read_csv(INPUT_FILE)

    descriptive_statistics(df)

    additional_statistics(df)

    correlation(df)


if __name__ == "__main__":
    main()