import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------

st.set_page_config(
    page_title="India Crime Intelligence Dashboard",
    page_icon="🚨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------------------------------
# CUSTOM STYLING
# ---------------------------------------------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
    background-color: #050505;
    color: white;
}

.main {
    background-color: #050505;
}

section[data-testid="stSidebar"] {
    background-color: #0e0e0e;
    border-right: 1px solid rgba(255,255,255,0.08);
}

h1, h2, h3, h4, h5 {
    color: white;
}

.metric-card {
    background: linear-gradient(145deg, #111111, #1b1b1b);
    padding: 28px;
    border-radius: 24px;
    border: 1px solid rgba(255,255,255,0.08);
    box-shadow: 0px 0px 25px rgba(255,0,0,0.12);
    transition: 0.3s;
}

.metric-card:hover {
    transform: translateY(-5px);
    box-shadow: 0px 0px 35px rgba(255,0,0,0.25);
}

.graph-container {
    background-color: #111111;
    padding: 20px;
    border-radius: 24px;
    border: 1px solid rgba(255,255,255,0.05);
    margin-bottom: 25px;
}

.stDataFrame {
    border-radius: 20px;
}

</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# LOAD DATA
# ---------------------------------------------------

@st.cache_data
def load_data():

    df = pd.read_csv(
        r"D:\SANCHANA\COLLEGE\rape_case_analysis\Rape statistics.csv"
    )

    # Remove unwanted column
    if 'Unnamed: 0' in df.columns:
        df.drop(columns=['Unnamed: 0'], inplace=True)

    # Clean columns
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    return df

df = load_data()

# ---------------------------------------------------
# SIDEBAR
# ---------------------------------------------------

st.sidebar.markdown("""
# 🚨 Crime Intelligence
""")

st.sidebar.markdown("---")

show_data = st.sidebar.checkbox("Show Raw Dataset")

numeric_cols = df.select_dtypes(include=np.number).columns.tolist()

# ---------------------------------------------------
# HEADER
# ---------------------------------------------------

st.markdown("""
<div style='text-align:center; padding-top:10px;'>

<h1 style='
font-size:60px;
font-weight:700;
color:#ff2e2e;
margin-bottom:0px;
'>
INDIA CRIME INTELLIGENCE DASHBOARD
</h1>

<p style='
font-size:20px;
color:#d1d1d1;
margin-top:10px;
'>
Advanced Analytical Visualization of Crime Statistics Across India
</p>

</div>
""", unsafe_allow_html=True)

st.write("")

# ---------------------------------------------------
# KPI SECTION
# ---------------------------------------------------

total_records = df.shape[0]
total_columns = df.shape[1]
total_cases = int(df[numeric_cols].sum().sum())
avg_cases = int(df[numeric_cols].mean().mean())

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.markdown(f"""
    <div class="metric-card">
        <h4 style='color:#ff4b4b;'>TOTAL CASES</h4>
        <h1 style='font-size:40px;'>{total_cases:,}</h1>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown(f"""
    <div class="metric-card">
        <h4 style='color:#ff4b4b;'>TOTAL RECORDS</h4>
        <h1 style='font-size:40px;'>{total_records:,}</h1>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown(f"""
    <div class="metric-card">
        <h4 style='color:#ff4b4b;'>TOTAL COLUMNS</h4>
        <h1 style='font-size:40px;'>{total_columns}</h1>
    </div>
    """, unsafe_allow_html=True)

with c4:
    st.markdown(f"""
    <div class="metric-card">
        <h4 style='color:#ff4b4b;'>AVERAGE CASES</h4>
        <h1 style='font-size:40px;'>{avg_cases:,}</h1>
    </div>
    """, unsafe_allow_html=True)

st.write("")
st.write("")

# ---------------------------------------------------
# HEATMAP
# ---------------------------------------------------

st.markdown("## 🔥 Correlation Heatmap")

corr = df[numeric_cols].corr()

fig_heat = px.imshow(
    corr,
    text_auto=True,
    color_continuous_scale=[
        [0, "#1a1a1a"],
        [0.5, "#8b0000"],
        [1, "#ff2e2e"]
    ],
    aspect="auto"
)

fig_heat.update_layout(
    paper_bgcolor="#111111",
    plot_bgcolor="#111111",
    font_color="white",
    height=750,
    margin=dict(l=20, r=20, t=50, b=20)
)

st.plotly_chart(fig_heat, use_container_width=True)

# ---------------------------------------------------
# TOP CRIME CATEGORIES
# ---------------------------------------------------

st.markdown("## 📊 Top Crime Categories")

crime_totals = df[numeric_cols].sum().sort_values(
    ascending=False
).head(10)

fig_bar = px.bar(
    x=crime_totals.index,
    y=crime_totals.values,
    color=crime_totals.values,
    color_continuous_scale="Reds"
)

fig_bar.update_layout(
    paper_bgcolor="#111111",
    plot_bgcolor="#111111",
    font_color="white",
    xaxis_title="Crime Categories",
    yaxis_title="Total Cases",
    height=650
)

fig_bar.update_xaxes(tickangle=35)

st.plotly_chart(fig_bar, use_container_width=True)

# ---------------------------------------------------
# LINE GRAPH
# ---------------------------------------------------

st.markdown("## 📈 Trend Analysis")

selected_line = st.selectbox(
    "Select Numerical Column",
    numeric_cols
)

fig_line = px.line(
    df,
    y=selected_line
)

fig_line.update_traces(
    line=dict(color="#ff2e2e", width=4)
)

fig_line.update_layout(
    paper_bgcolor="#111111",
    plot_bgcolor="#111111",
    font_color="white",
    height=600
)

st.plotly_chart(fig_line, use_container_width=True)

# ---------------------------------------------------
# HISTOGRAM
# ---------------------------------------------------

st.markdown("## 📉 Distribution Analysis")

selected_hist = st.selectbox(
    "Select Histogram Column",
    numeric_cols,
    key="hist"
)

fig_hist = px.histogram(
    df,
    x=selected_hist,
    nbins=30,
    color_discrete_sequence=["#ff2e2e"]
)

fig_hist.update_layout(
    paper_bgcolor="#111111",
    plot_bgcolor="#111111",
    font_color="white",
    height=550
)

st.plotly_chart(fig_hist, use_container_width=True)

# ---------------------------------------------------
# PIE CHART
# ---------------------------------------------------

st.markdown("## 🥧 Crime Composition")

pie_data = crime_totals.head(5)

fig_pie = px.pie(
    values=pie_data.values,
    names=pie_data.index,
    hole=0.4,
    color_discrete_sequence=[
        "#ff2e2e",
        "#cc0000",
        "#990000",
        "#660000",
        "#330000"
    ]
)

fig_pie.update_layout(
    paper_bgcolor="#111111",
    font_color="white",
    height=600
)

st.plotly_chart(fig_pie, use_container_width=True)

# ---------------------------------------------------
# BOXPLOT
# ---------------------------------------------------

st.markdown("## 📦 Outlier Detection")

selected_box = st.selectbox(
    "Select Boxplot Column",
    numeric_cols,
    key="box"
)

fig_box = go.Figure()

fig_box.add_trace(
    go.Box(
        y=df[selected_box],
        name=selected_box,
        marker_color="#ff2e2e"
    )
)

fig_box.update_layout(
    paper_bgcolor="#111111",
    plot_bgcolor="#111111",
    font_color="white",
    height=600
)

st.plotly_chart(fig_box, use_container_width=True)

# ---------------------------------------------------
# SCATTER PLOT
# ---------------------------------------------------

st.markdown("## ⚫ Comparative Scatter Analysis")

x_axis = st.selectbox(
    "Select X-Axis",
    numeric_cols,
    key="x"
)

y_axis = st.selectbox(
    "Select Y-Axis",
    numeric_cols,
    key="y"
)

fig_scatter = px.scatter(
    df,
    x=x_axis,
    y=y_axis,
    color_discrete_sequence=["#ff2e2e"]
)

fig_scatter.update_layout(
    paper_bgcolor="#111111",
    plot_bgcolor="#111111",
    font_color="white",
    height=650
)

st.plotly_chart(fig_scatter, use_container_width=True)

# ---------------------------------------------------
# RAW DATA
# ---------------------------------------------------

if show_data:

    st.markdown("## 📁 Complete Dataset")

    st.dataframe(
        df,
        use_container_width=True
    )