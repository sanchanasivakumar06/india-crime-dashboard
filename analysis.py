import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------

st.set_page_config(
    page_title="Crime Data Dashboard",
    layout="wide"
)

# ---------------------------------------------------
# TITLE
# ---------------------------------------------------

st.title("🚨 Crime Data Analysis Dashboard")

# ---------------------------------------------------
# LOAD DATA
# ---------------------------------------------------

try:
    df = pd.read_csv(
        r"D:\SANCHANA\COLLEGE\rape_case_analysis\Rape statistics.csv"
    )

    st.success("Dataset Loaded Successfully!")

except Exception as e:
    st.error(f"Error Loading Dataset: {e}")
    st.stop()

# ---------------------------------------------------
# REMOVE UNWANTED COLUMN
# ---------------------------------------------------

if 'Unnamed: 0' in df.columns:
    df.drop(columns=['Unnamed: 0'], inplace=True)

# ---------------------------------------------------
# CLEAN COLUMN NAMES
# ---------------------------------------------------

df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

# ---------------------------------------------------
# HANDLE MISSING VALUES
# ---------------------------------------------------

numerical_cols = df.select_dtypes(
    include=np.number
).columns.tolist()

categorical_cols = df.select_dtypes(
    include='object'
).columns.tolist()

# Fill numerical missing values
df[numerical_cols] = df[numerical_cols].fillna(
    df[numerical_cols].mean()
)

# Fill categorical missing values
for col in categorical_cols:
    df[col] = df[col].fillna(
        df[col].mode()[0]
    )

# ---------------------------------------------------
# REMOVE DUPLICATES
# ---------------------------------------------------

df.drop_duplicates(inplace=True)

# ---------------------------------------------------
# BASIC INFO
# ---------------------------------------------------

st.subheader("📄 Dataset Preview")
st.dataframe(df.head())

st.subheader("📐 Dataset Shape")
st.write(df.shape)

st.subheader("📌 Column Names")
st.write(df.columns.tolist())

st.subheader("❌ Missing Values")
st.write(df.isnull().sum())

# ---------------------------------------------------
# KPI METRICS
# ---------------------------------------------------

total_rows = df.shape[0]
total_columns = df.shape[1]
total_numeric = len(numerical_cols)

col1, col2, col3 = st.columns(3)

col1.metric("Total Rows", total_rows)
col2.metric("Total Columns", total_columns)
col3.metric("Numerical Columns", total_numeric)

# ---------------------------------------------------
# HEATMAP
# ---------------------------------------------------

st.subheader("🔥 Correlation Heatmap")

if len(numerical_cols) > 1:

    fig, ax = plt.subplots(figsize=(12, 8))

    sns.heatmap(
        df[numerical_cols].corr(),
        annot=True,
        cmap='Reds',
        ax=ax
    )

    st.pyplot(fig)

# ---------------------------------------------------
# BAR CHART
# ---------------------------------------------------

st.subheader("📊 Top Numerical Columns")

top_values = df[numerical_cols].sum().sort_values(
    ascending=False
).head(10)

fig, ax = plt.subplots(figsize=(12, 6))

top_values.plot(
    kind='bar',
    color='red',
    ax=ax
)

plt.xticks(rotation=45)

st.pyplot(fig)

# ---------------------------------------------------
# LINE CHART
# ---------------------------------------------------

st.subheader("📈 Line Graph")

selected_line_col = st.selectbox(
    "Select Column for Line Graph",
    numerical_cols
)

fig, ax = plt.subplots(figsize=(12, 6))

df[selected_line_col].plot(
    kind='line',
    color='red',
    ax=ax
)

plt.title(selected_line_col)

st.pyplot(fig)

# ---------------------------------------------------
# HISTOGRAM
# ---------------------------------------------------

st.subheader("📉 Histogram")

selected_hist_col = st.selectbox(
    "Select Column for Histogram",
    numerical_cols,
    key="hist"
)

fig, ax = plt.subplots(figsize=(10, 6))

sns.histplot(
    df[selected_hist_col],
    kde=True,
    color='red',
    ax=ax
)

st.pyplot(fig)

# ---------------------------------------------------
# PIE CHART
# ---------------------------------------------------

st.subheader("🥧 Pie Chart")

pie_col = st.selectbox(
    "Select Categorical Column",
    categorical_cols
)

pie_data = df[pie_col].value_counts().head(10)

fig, ax = plt.subplots(figsize=(8, 8))

ax.pie(
    pie_data.values,
    labels=pie_data.index,
    autopct='%1.1f%%'
)

st.pyplot(fig)

# ---------------------------------------------------
# BOXPLOT
# ---------------------------------------------------

st.subheader("📦 Boxplot")

selected_box_col = st.selectbox(
    "Select Column for Boxplot",
    numerical_cols,
    key="box"
)

fig, ax = plt.subplots(figsize=(10, 6))

sns.boxplot(
    y=df[selected_box_col],
    color='red',
    ax=ax
)

st.pyplot(fig)

# ---------------------------------------------------
# SCATTER PLOT
# ---------------------------------------------------

st.subheader("⚫ Scatter Plot")

x_col = st.selectbox(
    "X-Axis",
    numerical_cols,
    key="x"
)

y_col = st.selectbox(
    "Y-Axis",
    numerical_cols,
    key="y"
)

fig, ax = plt.subplots(figsize=(10, 6))

sns.scatterplot(
    x=df[x_col],
    y=df[y_col],
    color='red',
    ax=ax
)

st.pyplot(fig)

# ---------------------------------------------------
# SAVE CLEANED DATASET
# ---------------------------------------------------

df.to_csv(
    "final_cleaned_dataset.csv",
    index=False
)

st.success("✅ Cleaned Dataset Saved Successfully!")