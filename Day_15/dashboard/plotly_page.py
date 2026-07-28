import streamlit as st
import pandas as pd

from charts import plotly_charts as pc


def show():

    st.title("🌐 Plotly Interactive Visualizations")

    sales = pd.read_csv("Day_15/data/sales_data.csv")
    employee = pd.read_csv("Day_15/data/employee_data.csv")
    student = pd.read_csv("Day_15/data/student_data.csv")

    chart = st.selectbox(
        "Choose Interactive Chart",
        [
            "Interactive Line",
            "Scatter Plot",
            "Bar Chart",
            "Pie Chart",
            "Area Chart",
            "Histogram",
            "Treemap",
            "Sunburst",
            "3D Scatter",
            "Animated Scatter"
        ]
    )

    if chart == "Interactive Line":
        fig = pc.line_chart(sales)

    elif chart == "Scatter Plot":
        fig = pc.scatter_chart(sales)

    elif chart == "Bar Chart":
        fig = pc.bar_chart(sales)

    elif chart == "Pie Chart":
        fig = pc.pie_chart(sales)

    elif chart == "Area Chart":
        fig = pc.area_chart(sales)

    elif chart == "Histogram":
        fig = pc.histogram(employee)

    elif chart == "Treemap":
        fig = pc.treemap(employee)

    elif chart == "Sunburst":
        fig = pc.sunburst(employee)

    elif chart == "3D Scatter":
        fig = pc.scatter3d(student)

    elif chart == "Animated Scatter":
        fig = pc.animated_chart(sales)

    st.plotly_chart(fig, use_container_width=True)

    html = fig.to_html()

    st.download_button(
        "⬇ Download Chart as HTML",
        html,
        file_name="plotly_chart.html",
        mime="text/html"
    )