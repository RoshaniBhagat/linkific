import streamlit as st
import pandas as pd

from charts import matplotlib_charts as mc


def show():

    st.title("📊 Matplotlib Visualizations")

    sales = pd.read_csv("Day_15/data/sales_data.csv")
    employee = pd.read_csv("Day_15/data/employee_data.csv")
    stock = pd.read_csv("Day_15/data/stock_data.csv")

    chart = st.selectbox(
        "Choose Chart",
        [
            "Line Chart",
            "Bar Chart",
            "Horizontal Bar",
            "Scatter Plot",
            "Histogram",
            "Pie Chart",
            "Box Plot",
            "Area Chart",
            "Stack Plot",
            "Stem Plot",
            "Error Bar",
            "Subplots"
        ]
    )

    if chart == "Line Chart":
        st.pyplot(mc.line_chart(sales))

    elif chart == "Bar Chart":
        st.pyplot(mc.bar_chart(sales))

    elif chart == "Horizontal Bar":
        st.pyplot(mc.horizontal_bar(sales))

    elif chart == "Scatter Plot":
        st.pyplot(mc.scatter_plot(sales))

    elif chart == "Histogram":
        st.pyplot(mc.histogram(employee))

    elif chart == "Pie Chart":
        st.pyplot(mc.pie_chart(sales))

    elif chart == "Box Plot":
        st.pyplot(mc.box_plot(employee))

    elif chart == "Area Chart":
        st.pyplot(mc.area_chart(sales))

    elif chart == "Stack Plot":
        st.pyplot(mc.stack_plot(sales))

    elif chart == "Stem Plot":
        st.pyplot(mc.stem_plot(stock))

    elif chart == "Error Bar":
        st.pyplot(mc.error_bar(sales))

    elif chart == "Subplots":
        st.pyplot(mc.subplots(sales, employee))