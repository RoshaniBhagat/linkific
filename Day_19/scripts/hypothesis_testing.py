import pandas as pd
from scipy.stats import ttest_ind
import numpy as np

INPUT_FILE = "Day_19/data/cleaned_data.csv"
OUTPUT_FILE = "Day_19/results/hypothesis_results.txt"


def cohens_d(group1, group2):
    """
    Calculate Cohen's d (Effect Size)
    """

    n1 = len(group1)
    n2 = len(group2)

    var1 = np.var(group1, ddof=1)
    var2 = np.var(group2, ddof=1)

    pooled_std = np.sqrt(
        ((n1 - 1) * var1 + (n2 - 1) * var2) /
        (n1 + n2 - 2)
    )

    return (np.mean(group1) - np.mean(group2)) / pooled_std


def perform_t_test(df):

    group_high = df[df["Study_Hours"] > 5]["Marks"]

    group_low = df[df["Study_Hours"] <= 5]["Marks"]

    t_stat, p_value = ttest_ind(
        group_high,
        group_low,
        equal_var=False
    )

    effect_size = cohens_d(group_high, group_low)

    result = []

    result.append("=" * 60)
    result.append("HYPOTHESIS TEST RESULTS")
    result.append("=" * 60)

    result.append("\nNull Hypothesis (H0):")
    result.append("Study hours do NOT affect marks.\n")

    result.append("Alternative Hypothesis (H1):")
    result.append("Study hours significantly affect marks.\n")

    result.append(f"T Statistic : {t_stat:.4f}")
    result.append(f"P Value     : {p_value:.6f}")
    result.append(f"Effect Size : {effect_size:.4f}")

    alpha = 0.05

    if p_value < alpha:
        conclusion = (
            "\nDecision: Reject the Null Hypothesis\n"
            "Conclusion: Study hours significantly affect marks."
        )
    else:
        conclusion = (
            "\nDecision: Fail to Reject the Null Hypothesis\n"
            "Conclusion: No significant difference found."
        )

    result.append(conclusion)

    with open(OUTPUT_FILE, "w") as file:
        file.write("\n".join(result))

    print("\n".join(result))


def main():

    df = pd.read_csv(INPUT_FILE)

    perform_t_test(df)


if __name__ == "__main__":
    main()