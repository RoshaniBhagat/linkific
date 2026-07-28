import streamlit as st

def show():

    st.title("📊 Data Visualization Dashboard")

    st.markdown("---")

    st.header("Welcome")

    st.write("""
This project demonstrates

- Matplotlib
- Seaborn
- Plotly
- Interactive Dashboard
- Statistical Visualizations
""")

    st.markdown("---")

    st.subheader("Libraries Used")

    col1,col2,col3=st.columns(3)

    with col1:
        st.success("Matplotlib")

    with col2:
        st.info("Seaborn")

    with col3:
        st.warning("Plotly")

    st.markdown("---")

    st.subheader("Project Modules")

    st.write("✔ Matplotlib Charts")

    st.write("✔ Seaborn Statistical Charts")

    st.write("✔ Plotly Interactive Charts")

    st.write("✔ Dashboard Analytics")

    st.write("✔ Visualization Best Practices")