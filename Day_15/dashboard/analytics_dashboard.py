import streamlit as st
import pandas as pd
import plotly.express as px


def show():

    st.title("📊 Sales Analytics Dashboard")

    sales = pd.read_csv("Day_15/data/sales_data.csv")

    st.sidebar.header("Dashboard Filters")

    selected_months = st.sidebar.multiselect(
        "Select Month",
        sales["Month"],
        default=sales["Month"]
    )

    filtered = sales[sales["Month"].isin(selected_months)]

    total_sales = filtered["Sales"].sum()
    total_profit = filtered["Profit"].sum()
    total_orders = filtered["Orders"].sum()
    avg_sales = filtered["Sales"].mean()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("💰 Total Sales", f"${total_sales:,.0f}")
    col2.metric("📈 Total Profit", f"${total_profit:,.0f}")
    col3.metric("🛒 Orders", int(total_orders))
    col4.metric("📊 Avg Sales", f"${avg_sales:,.0f}")

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:
        fig = px.line(
            filtered,
            x="Month",
            y="Sales",
            markers=True,
            title="Monthly Sales Trend"
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:
        fig = px.bar(
            filtered,
            x="Month",
            y="Profit",
            color="Profit",
            title="Monthly Profit"
        )

        st.plotly_chart(fig, use_container_width=True)

    col3, col4 = st.columns(2)

    with col3:
        fig = px.pie(
            filtered,
            names="Month",
            values="Sales",
            title="Sales Contribution"
        )

        st.plotly_chart(fig, use_container_width=True)

    with col4:
        fig = px.scatter(
            filtered,
            x="Sales",
            y="Profit",
            size="Orders",
            color="Orders",
            hover_name="Month",
            title="Sales vs Profit"
        )

        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    st.subheader("Dataset")

    st.dataframe(filtered, use_container_width=True)