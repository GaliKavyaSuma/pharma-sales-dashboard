import pandas as pd
import streamlit as st
import plotly.express as px

# Load data
df = pd.read_csv("pharma_sales.csv")

st.set_page_config(page_title="Pharma Dashboard", layout="wide")

# ---------------- HEADER ----------------
st.title("💊 Pharma Sales Analytics Dashboard")
st.markdown("Interactive dashboard for business insights and decision-making")

# ---------------- SIDEBAR ----------------
st.sidebar.header("🔍 Filters")

region = st.sidebar.multiselect(
    "Select Region",
    df["Region"].unique(),
    default=df["Region"].unique()
)

product = st.sidebar.multiselect(
    "Select Product",
    df["Product"].unique(),
    default=df["Product"].unique()
)

filtered_df = df[
    (df["Region"].isin(region)) &
    (df["Product"].isin(product))
]

# ---------------- KPIs ----------------
total_revenue = filtered_df["Revenue"].sum()
total_units = filtered_df["UnitsSold"].sum()
avg_revenue = filtered_df["Revenue"].mean()

col1, col2, col3 = st.columns(3)

col1.metric("💰 Total Revenue", f"${total_revenue:,}")
col2.metric("📦 Units Sold", total_units)
col3.metric("📊 Avg Revenue", f"${round(avg_revenue,2)}")

st.markdown("---")

# ---------------- CHARTS ----------------

# Revenue by Region
col4, col5 = st.columns(2)

with col4:
    st.subheader("Revenue by Region")
    fig1 = px.bar(
        filtered_df.groupby("Region")["Revenue"].sum().reset_index(),
        x="Region",
        y="Revenue",
        text_auto=True
    )
    st.plotly_chart(fig1, use_container_width=True)

# Revenue by Product
with col5:
    st.subheader("Revenue by Product")
    fig2 = px.pie(
        filtered_df,
        names="Product",
        values="Revenue"
    )
    st.plotly_chart(fig2, use_container_width=True)

# ---------------- TOP REPS ----------------
st.subheader("🏆 Top Sales Representatives")

top_reps = (
    filtered_df.groupby("SalesRep")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head()
    .reset_index()
)

fig3 = px.bar(top_reps, x="SalesRep", y="Revenue", text_auto=True)
st.plotly_chart(fig3, use_container_width=True)

# ---------------- TREND (SIMULATED) ----------------
st.subheader("📈 Revenue Trend (Simulated Time Series)")

filtered_df["Day"] = range(1, len(filtered_df)+1)

fig4 = px.line(
    filtered_df,
    x="Day",
    y="Revenue",
    title="Revenue Trend Over Time"
)

st.plotly_chart(fig4, use_container_width=True)

# ---------------- INSIGHTS ----------------
st.subheader("🧠 Business Insights")

best_region = filtered_df.groupby("Region")["Revenue"].sum().idxmax()
worst_region = filtered_df.groupby("Region")["Revenue"].sum().idxmin()
top_product = filtered_df.groupby("Product")["Revenue"].sum().idxmax()

st.success(f"🚀 Best performing region: {best_region}")
st.warning(f"⚠️ Underperforming region: {worst_region}")
st.info(f"💡 Top product: {top_product}")

st.markdown("""
### 📌 Recommendations
- Focus investment on high-performing regions
- Improve marketing in underperforming areas
- Scale top-performing products
""")