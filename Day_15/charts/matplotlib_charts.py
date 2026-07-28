import matplotlib.pyplot as plt
import pandas as pd

# ----------------------------
# Line Chart
# ----------------------------
def line_chart(df):
    fig, ax = plt.subplots(figsize=(8,5))
    ax.plot(df["Month"], df["Sales"], marker="o", linewidth=2)
    ax.set_title("Monthly Sales")
    ax.set_xlabel("Month")
    ax.set_ylabel("Sales")
    ax.grid(True)
    return fig


# ----------------------------
# Bar Chart
# ----------------------------
def bar_chart(df):
    fig, ax = plt.subplots(figsize=(8,5))
    ax.bar(df["Month"], df["Sales"])
    ax.set_title("Monthly Sales")
    return fig


# ----------------------------
# Horizontal Bar Chart
# ----------------------------
def horizontal_bar(df):
    fig, ax = plt.subplots(figsize=(8,5))
    ax.barh(df["Month"], df["Profit"])
    ax.set_title("Monthly Profit")
    return fig


# ----------------------------
# Scatter Plot
# ----------------------------
def scatter_plot(df):
    fig, ax = plt.subplots(figsize=(8,5))
    ax.scatter(df["Sales"], df["Profit"])
    ax.set_xlabel("Sales")
    ax.set_ylabel("Profit")
    ax.set_title("Sales vs Profit")
    return fig


# ----------------------------
# Histogram
# ----------------------------
def histogram(emp):
    fig, ax = plt.subplots(figsize=(8,5))
    ax.hist(emp["Age"], bins=10)
    ax.set_title("Age Distribution")
    return fig


# ----------------------------
# Pie Chart
# ----------------------------
def pie_chart(df):
    fig, ax = plt.subplots(figsize=(6,6))
    ax.pie(
        df["Sales"],
        labels=df["Month"],
        autopct="%1.1f%%",
        startangle=90
    )
    ax.set_title("Sales Share")
    return fig


# ----------------------------
# Box Plot
# ----------------------------
def box_plot(emp):
    fig, ax = plt.subplots(figsize=(6,5))
    ax.boxplot(emp["Salary"])
    ax.set_title("Salary Distribution")
    return fig


# ----------------------------
# Area Chart
# ----------------------------
def area_chart(df):
    fig, ax = plt.subplots(figsize=(8,5))
    ax.fill_between(df["Month"], df["Sales"])
    ax.set_title("Sales Area")
    return fig


# ----------------------------
# Stack Plot
# ----------------------------
def stack_plot(df):
    fig, ax = plt.subplots(figsize=(8,5))

    ax.stackplot(
        df["Month"],
        df["Sales"],
        df["Profit"],
        labels=["Sales","Profit"]
    )

    ax.legend()
    ax.set_title("Stack Plot")

    return fig


# ----------------------------
# Stem Plot
# ----------------------------
def stem_plot(stock):
    fig, ax = plt.subplots(figsize=(8,5))
    ax.stem(stock["Day"], stock["Price"])
    ax.set_title("Stock Price")
    return fig


# ----------------------------
# Error Bar Plot
# ----------------------------
def error_bar(df):
    fig, ax = plt.subplots(figsize=(8,5))

    error = [1000]*len(df)

    ax.errorbar(
        df["Month"],
        df["Sales"],
        yerr=error,
        fmt="-o"
    )

    ax.set_title("Sales with Error Bars")

    return fig


# ----------------------------
# Subplots
# ----------------------------
def subplots(df, emp):

    fig, axs = plt.subplots(2,2,figsize=(12,8))

    axs[0,0].plot(df["Month"],df["Sales"])

    axs[0,0].set_title("Line")

    axs[0,1].bar(df["Month"],df["Sales"])

    axs[0,1].set_title("Bar")

    axs[1,0].scatter(df["Sales"],df["Profit"])

    axs[1,0].set_title("Scatter")

    axs[1,1].hist(emp["Age"])

    axs[1,1].set_title("Histogram")

    plt.tight_layout()

    return fig