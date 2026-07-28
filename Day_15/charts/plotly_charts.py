import plotly.express as px
import plotly.graph_objects as go


# 1. Interactive Line Chart
def line_chart(df):
    fig = px.line(
        df,
        x="Month",
        y="Sales",
        title="Monthly Sales",
        markers=True
    )
    return fig


# 2. Interactive Scatter Plot
def scatter_chart(df):
    fig = px.scatter(
        df,
        x="Sales",
        y="Profit",
        size="Orders",
        color="Orders",
        hover_name="Month",
        title="Sales vs Profit"
    )
    return fig


# 3. Bar Chart
def bar_chart(df):
    fig = px.bar(
        df,
        x="Month",
        y="Sales",
        color="Sales",
        title="Monthly Sales"
    )
    return fig


# 4. Pie Chart
def pie_chart(df):
    fig = px.pie(
        df,
        names="Month",
        values="Sales",
        title="Sales Share"
    )
    return fig


# 5. Area Chart
def area_chart(df):
    fig = px.area(
        df,
        x="Month",
        y="Sales",
        title="Sales Area Chart"
    )
    return fig


# 6. Histogram
def histogram(emp):
    fig = px.histogram(
        emp,
        x="Age",
        nbins=10,
        color="Gender",
        title="Age Distribution"
    )
    return fig


# 7. Treemap
def treemap(emp):
    fig = px.treemap(
        emp,
        path=["Department", "Gender"],
        values="Salary",
        title="Department Treemap"
    )
    return fig


# 8. Sunburst Chart
def sunburst(emp):
    fig = px.sunburst(
        emp,
        path=["Department", "Gender"],
        values="Salary",
        title="Department Sunburst"
    )
    return fig


# 9. 3D Scatter Plot
def scatter3d(student):
    fig = px.scatter_3d(
        student,
        x="Math",
        y="Science",
        z="English",
        color="Math",
        title="3D Student Scores"
    )
    return fig


# 10. Animated Scatter Plot
def animated_chart(df):

    animation = df.copy()

    animation["Frame"] = range(1, len(animation) + 1)

    fig = px.scatter(
        animation,
        x="Sales",
        y="Profit",
        animation_frame="Frame",
        size="Orders",
        color="Orders",
        title="Animated Sales"
    )

    return fig