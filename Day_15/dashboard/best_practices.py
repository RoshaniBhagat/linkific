import streamlit as st


def show():

    st.title("📚 Data Visualization Best Practices")

    st.header("📊 Choose the Right Chart")

    st.table({
        "Chart Type": [
            "Line Chart",
            "Bar Chart",
            "Scatter Plot",
            "Pie Chart",
            "Histogram",
            "Box Plot",
            "Heatmap"
        ],
        "Best Used For": [
            "Trend over time",
            "Compare categories",
            "Relationship between variables",
            "Part-to-whole comparison",
            "Distribution",
            "Detect outliers",
            "Correlation"
        ]
    })

    st.divider()

    st.header("🎨 Color Selection")

    st.success("✔ Use consistent colors")

    st.success("✔ Use colorblind-friendly palettes")

    st.success("✔ Highlight important data")

    st.error("❌ Avoid too many bright colors")

    st.error("❌ Don't rely only on color")

    st.divider()

    st.header("🏷 Labeling")

    st.write("✔ Add meaningful chart titles")

    st.write("✔ Label X and Y axes")

    st.write("✔ Include legends when needed")

    st.write("✔ Show units")

    st.divider()

    st.header("⚠ Common Mistakes")

    mistakes = [
        "Too many chart colors",
        "3D charts without purpose",
        "Missing axis labels",
        "Tiny fonts",
        "Wrong chart selection",
        "Misleading scales",
        "Overloaded dashboard"
    ]

    for item in mistakes:
        st.warning(item)

    st.divider()

    st.header("🚀 Visualization Checklist")

    checklist = [
        "Choose appropriate chart",
        "Readable labels",
        "Good color palette",
        "Show legends",
        "Keep design simple",
        "Highlight important insights",
        "Use interactive charts if possible"
    ]

    for item in checklist:
        st.checkbox(item, value=True)