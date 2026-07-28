import seaborn as sns
import matplotlib.pyplot as plt


# 1. Histogram
def hist_plot(emp):
    fig, ax = plt.subplots(figsize=(8,5))
    sns.histplot(emp["Salary"], kde=True, ax=ax)
    ax.set_title("Salary Distribution")
    return fig


# 2. KDE Plot
def kde_plot(emp):
    fig, ax = plt.subplots(figsize=(8,5))
    sns.kdeplot(emp["Salary"], fill=True, ax=ax)
    ax.set_title("Salary Density")
    return fig


# 3. Count Plot
def count_plot(emp):
    fig, ax = plt.subplots(figsize=(8,5))
    sns.countplot(data=emp, x="Department", ax=ax)
    ax.set_title("Employees by Department")
    plt.xticks(rotation=20)
    return fig


# 4. Bar Plot
def bar_plot(emp):
    fig, ax = plt.subplots(figsize=(8,5))
    sns.barplot(data=emp, x="Department", y="Salary", ax=ax)
    ax.set_title("Average Salary")
    plt.xticks(rotation=20)
    return fig


# 5. Box Plot
def box_plot(emp):
    fig, ax = plt.subplots(figsize=(8,5))
    sns.boxplot(data=emp, x="Department", y="Salary", ax=ax)
    ax.set_title("Salary Distribution")
    plt.xticks(rotation=20)
    return fig


# 6. Violin Plot
def violin_plot(emp):
    fig, ax = plt.subplots(figsize=(8,5))
    sns.violinplot(data=emp, x="Department", y="Salary", ax=ax)
    ax.set_title("Violin Plot")
    plt.xticks(rotation=20)
    return fig


# 7. Strip Plot
def strip_plot(emp):
    fig, ax = plt.subplots(figsize=(8,5))
    sns.stripplot(data=emp, x="Department", y="Salary", ax=ax)
    ax.set_title("Strip Plot")
    plt.xticks(rotation=20)
    return fig


# 8. Swarm Plot
def swarm_plot(emp):
    fig, ax = plt.subplots(figsize=(8,5))
    sample = emp.sample(80)
    sns.swarmplot(data=sample, x="Department", y="Salary", ax=ax)
    ax.set_title("Swarm Plot")
    plt.xticks(rotation=20)
    return fig


# 9. Heatmap
def heatmap(student):
    fig, ax = plt.subplots(figsize=(6,5))
    corr = student[["Math", "Science", "English"]].corr()
    sns.heatmap(corr, annot=True, cmap="coolwarm", ax=ax)
    ax.set_title("Correlation Heatmap")
    return fig


# 10. Pair Plot
def pair_plot(student):
    fig = sns.pairplot(
        student[["Math", "Science", "English"]]
    )
    return fig.figure


# 11. Regression Plot
def regression_plot(sales):
    fig, ax = plt.subplots(figsize=(8,5))
    sns.regplot(data=sales, x="Sales", y="Profit", ax=ax)
    ax.set_title("Sales vs Profit")
    return fig