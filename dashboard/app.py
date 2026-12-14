
import os

import pandas as pd
import plotly.express as px
import streamlit as st
import asyncpg
import asyncio
from dotenv import load_dotenv
from pathlib import Path

load_dotenv(
    dotenv_path=Path(__file__).resolve().parent.parent / ".env",
    override=True
)

# load_dotenv()

st.set_page_config(
    page_title="Retail Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Retail Sales Dashboard")
st.caption("Sales Performance Analytics | 2026")

@st.cache_data(ttl=300)
# def load_sales_data():
#     async def fetch_data():
#         conn = await asyncpg.connect(
#             host=os.getenv("DB_HOST", "localhost"),
#             port=int(os.getenv("DB_PORT", "5432")),
#             database=os.getenv("DB_NAME"),
#             user=os.getenv("DB_USER"),
#             password=os.getenv("DB_PASSWORD")
#         )

#         try:
#             rows = await conn.fetch(
#                 "SELECT * FROM public.sales ORDER BY sale_date"
#             )
#             return [dict(row) for row in rows]
#         finally:
#             await conn.close()

#     return pd.DataFrame(asyncio.run(fetch_data()))
@st.cache_data(ttl=300)
def load_sales_data():

    async def fetch_data():
        database_url = os.getenv("DATABASE_URL")

        if not database_url:
            raise ValueError("DATABASE_URL is missing from environment")

        conn = await asyncpg.connect(
            dsn=database_url,
            ssl="require"
        )

        try:
            rows = await conn.fetch(
                "SELECT * FROM public.sales ORDER BY sale_date"
            )
            return [dict(row) for row in rows]

        finally:
            await conn.close()

    return pd.DataFrame(asyncio.run(fetch_data()))

try:
    df = load_sales_data()

    if df.empty:
        st.warning("No sales records found.")
        st.stop()

    df["sale_date"] = pd.to_datetime(df["sale_date"])

    # Sidebar filters
    st.sidebar.header("Dashboard Filters")

    regions = sorted(df["region"].dropna().unique())
    categories = sorted(df["category"].dropna().unique())

    selected_region = st.sidebar.multiselect(
        "Select Region",
        regions,
        default=regions
    )

    selected_category = st.sidebar.multiselect(
        "Select Category",
        categories,
        default=categories
    )

    filtered_df = df[
        df["region"].isin(selected_region)
        & df["category"].isin(selected_category)
    ]

    # KPI calculations
    total_sales = filtered_df["total_amount"].sum()
    total_transactions = filtered_df["transaction_id"].nunique()
    total_quantity = filtered_df["quantity"].sum()
    average_order_value = (
        total_sales / total_transactions
        if total_transactions else 0
    )

    # KPI cards
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Revenue", f"₹{total_sales:,.2f}")
    col2.metric("Transactions", f"{total_transactions:,}")
    col3.metric("Total Quantity", f"{total_quantity:,}")
    col4.metric("Average Order Value", f"₹{average_order_value:,.2f}")

    st.divider()

    # Category sales
    category_sales = (
        filtered_df.groupby("category", as_index=False)
        ["total_amount"].sum()
    )

    # Region sales
    region_sales = (
        filtered_df.groupby("region", as_index=False)
        ["total_amount"].sum()
    )

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Category-wise Sales")

        fig = px.bar(
            category_sales,
            x="category",
            y="total_amount",
            color="category",
            title="Revenue by Category"
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.subheader("Region-wise Sales")

        fig = px.bar(
            region_sales,
            x="total_amount",
            y="region",
            orientation="h",
            title="Revenue by Region"
        )
        st.plotly_chart(fig, use_container_width=True)

    # Monthly trend
    st.subheader("Monthly Sales Trend")

    monthly_sales = (
        filtered_df.assign(
            sale_month=filtered_df["sale_date"].dt.to_period("M").astype(str)
        )
        .groupby("sale_month", as_index=False)["total_amount"]
        .sum()
    )

    fig = px.line(
        monthly_sales,
        x="sale_month",
        y="total_amount",
        markers=True,
        title="Monthly Revenue"
    )

    st.plotly_chart(fig, use_container_width=True)

    # Payment analysis
    st.subheader("Payment Method Analysis")

    payment_sales = (
        filtered_df.groupby("payment_method", as_index=False)
        ["total_amount"].sum()
    )

    fig = px.pie(
        payment_sales,
        names="payment_method",
        values="total_amount",
        hole=0.45
    )

    st.plotly_chart(fig, use_container_width=True)

    # Raw data
    with st.expander("View Sales Records"):
        st.dataframe(filtered_df, use_container_width=True)

except Exception as error:
    st.error(f"Unable to load dashboard: {error}")
    st.info("Please check PostgreSQL connection and .env configuration.")

