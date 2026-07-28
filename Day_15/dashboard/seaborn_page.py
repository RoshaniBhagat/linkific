import streamlit as st
import pandas as pd

from charts import seaborn_charts as sc


def show():

    st.title("📉 Seaborn Statistical Visualizations")

    employee = pd.read_csv("Day_15/data/employee_data.csv")
    student = pd.read_csv("Day_15/data/student_data.csv")
    sales = pd.read_csv("Day_15/data/sales_data.csv")

    chart = st.selectbox(
        "Choose Chart",
        [
            "Histogram",
            "KDE Plot",
            "Count Plot",
            "Bar Plot",
            "Box Plot",
            "Violin Plot",
            "Strip Plot",
            "Swarm Plot",
            "Heatmap",
            "Pair Plot",
            "Regression Plot"
        ]
    )

    if chart == "Histogram":
        st.pyplot(sc.hist_plot(employee))

    elif chart == "KDE Plot":
        st.pyplot(sc.kde_plot(employee))

    elif chart == "Count Plot":
        st.pyplot(sc.count_plot(employee))

    elif chart == "Bar Plot":
        st.pyplot(sc.bar_plot(employee))

    elif chart == "Box Plot":
        st.pyplot(sc.box_plot(employee))

    elif chart == "Violin Plot":
        st.pyplot(sc.violin_plot(employee))

    elif chart == "Strip Plot":
        st.pyplot(sc.strip_plot(employee))

    elif chart == "Swarm Plot":
        st.pyplot(sc.swarm_plot(employee))

    elif chart == "Heatmap":
        st.pyplot(sc.heatmap(student))

    elif chart == "Pair Plot":
        st.pyplot(sc.pair_plot(student))

    elif chart == "Regression Plot":
        st.pyplot(sc.regression_plot(sales))