import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

INPUT_FILE = "Day_19/data/cleaned_data.csv"

OUTPUT_FOLDER = "Day_19/results/charts"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

df = pd.read_csv(INPUT_FILE)

# Histogram

plt.figure(figsize=(7,5))

plt.hist(df["Marks"], bins=10)

plt.title("Distribution of Marks")

plt.xlabel("Marks")

plt.ylabel("Frequency")

plt.savefig(f"{OUTPUT_FOLDER}/histogram.png")

plt.close()

# Boxplot

plt.figure(figsize=(7,5))

sns.boxplot(y=df["Marks"])

plt.title("Boxplot of Marks")

plt.savefig(f"{OUTPUT_FOLDER}/boxplot.png")

plt.close()

# Scatter Plot

plt.figure(figsize=(7,5))

plt.scatter(
    df["Study_Hours"],
    df["Marks"]
)

plt.title("Study Hours vs Marks")

plt.xlabel("Study Hours")

plt.ylabel("Marks")

plt.savefig(f"{OUTPUT_FOLDER}/scatter.png")

plt.close()

# Correlation Heatmap

plt.figure(figsize=(8,6))

sns.heatmap(
    df.corr(numeric_only=True),
    annot=True,
    cmap="coolwarm"
)

plt.title("Correlation Heatmap")

plt.savefig(f"{OUTPUT_FOLDER}/correlation_heatmap.png")

plt.close()

print("="*50)
print("Charts Generated Successfully")
print("="*50)