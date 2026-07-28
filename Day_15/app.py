import streamlit as st

# Import Dashboard Pages
from dashboard import home
from dashboard import matplotlib_page
from dashboard import seaborn_page
from dashboard import plotly_page
from dashboard import analytics_dashboard
from dashboard import best_practices
from dashboard import about


# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Data Visualization Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.title("📊 Data Visualization Dashboard")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Navigation",
    (
        "🏠 Home",
        "📈 Matplotlib",
        "📉 Seaborn",
        "🌐 Plotly",
        "📊 Dashboard",
        "📚 Best Practices",
        "ℹ About",
    ),
)

st.sidebar.markdown("---")
st.sidebar.success("Python Data Visualization Project")
st.sidebar.info(
    """
    **Libraries Used**
    - Matplotlib
    - Seaborn
    - Plotly
    - Pandas
    """
)

# -----------------------------
# Page Routing
# -----------------------------
if page == "🏠 Home":
    home.show()

elif page == "📈 Matplotlib":
    matplotlib_page.show()

elif page == "📉 Seaborn":
    seaborn_page.show()

elif page == "🌐 Plotly":
    plotly_page.show()

elif page == "📊 Dashboard":
    analytics_dashboard.show()

elif page == "📚 Best Practices":
    best_practices.show()

elif page == "ℹ About":
    about.show()