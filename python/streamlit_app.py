"""
E-Commerce Sales & Logistics Analytics - Streamlit Dashboard
Author: Samiksha Prashant Vartak
"""

import os
import sqlite3
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="E-Commerce Sales Analytics | Samiksha Vartak",
    page_icon="🛒",
    layout="wide"
)

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DB_PATH = os.path.join(BASE_DIR, "data", "ecommerce_sales.db")
CSV_PATH = os.path.join(BASE_DIR, "data", "cleaned_ecommerce_orders.csv")

@st.cache_data
def load_data():
    if os.path.exists(DB_PATH):
        conn = sqlite3.connect(DB_PATH)
        df = pd.read_sql_query("SELECT * FROM orders", conn)
        conn.close()
    else:
        df = pd.read_csv(CSV_PATH)
    return df

df = load_data()

# Header
st.title("🛒 E-Commerce Sales & Logistics Analytics Dashboard")
st.markdown("**Commercial Trends & Order-to-Delivery Performance** • Developed by **Samiksha Prashant Vartak**")

# Sidebar Filters
st.sidebar.header("🔍 Interactive Slicers")
cat_list = ["All"] + sorted(list(df["category"].unique()))
selected_cat = st.sidebar.selectbox("Product Category", cat_list)

month_list = ["All", "Festive Peak (Oct-Nov)"] + sorted(list(df["order_month"].unique()))
selected_month = st.sidebar.selectbox("Month / Season", month_list)

pay_list = ["All"] + sorted(list(df["payment_method"].unique()))
selected_pay = st.sidebar.selectbox("Payment Method", pay_list)

status_list = ["All"] + sorted(list(df["order_status"].unique()))
selected_status = st.sidebar.selectbox("Order Status", status_list)

# Apply filters
filtered_df = df.copy()
if selected_cat != "All":
    filtered_df = filtered_df[filtered_df["category"] == selected_cat]
if selected_month == "Festive Peak (Oct-Nov)":
    filtered_df = filtered_df[filtered_df["order_month"].isin(["2024-10", "2024-11"])]
elif selected_month != "All":
    filtered_df = filtered_df[filtered_df["order_month"] == selected_month]
if selected_pay != "All":
    filtered_df = filtered_df[filtered_df["payment_method"] == selected_pay]
if selected_status != "All":
    filtered_df = filtered_df[filtered_df["order_status"] == selected_status]

# KPIs
total_orders = len(filtered_df)
delivered_df = filtered_df[filtered_df["order_status"] == "Delivered"]
delivered_rev = delivered_df["net_revenue"].sum()
gross_rev = filtered_df["net_revenue"].sum()
aov = round(gross_rev / total_orders) if total_orders > 0 else 0
avg_delivery = round(delivered_df["delivery_time_days"].mean(), 1) if len(delivered_df) > 0 else 0

cod_df = filtered_df[filtered_df["payment_method"] == "Cash on Delivery"]
cod_failed = len(cod_df[cod_df["order_status"].isin(["Returned", "Cancelled"])])
cod_risk = round((cod_failed / len(cod_df) * 100), 1) if len(cod_df) > 0 else 0

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Delivered Revenue", f"₹{delivered_rev:,.0f}")
c2.metric("Total Orders", f"{total_orders:,}")
c3.metric("Average Order Value", f"₹{aov:,}")
c4.metric("Avg Delivery Turnaround", f"{avg_delivery} Days")
c5.metric("COD Return Risk", f"{cod_risk}%", delta="High Risk Mode", delta_color="inverse")

# Insight
st.info(
    "💡 **Key Insights:** Home & Kitchen and Electronics drive **63.1% of revenue**. "
    "October-November festive sales generated **₹9.67 Lakh (32.1% of annual revenue)**. "
    "Cash on Delivery suffers a **33.2% failure rate**, causing significant reverse logistics costs."
)

# Tabs
tab1, tab2, tab3 = st.tabs(["📊 Sales & Logistics Visualizations", "📋 Master Orders Roster", "📑 Order-to-Delivery Report"])

with tab1:
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Monthly Revenue Trajectory (₹)")
        monthly_rev = delivered_df.groupby("order_month")["net_revenue"].sum()
        st.line_chart(monthly_rev)

    with col2:
        st.subheader("Delivered Revenue by Category (₹)")
        cat_rev = delivered_df.groupby("category")["net_revenue"].sum().sort_values(ascending=False)
        st.bar_chart(cat_rev)

    col3, col4 = st.columns(2)
    with col3:
        st.subheader("Delivery Turnaround Distribution (Days)")
        lead_time_counts = delivered_df["delivery_time_days"].value_counts().sort_index()
        st.bar_chart(lead_time_counts)

    with col4:
        st.subheader("Payment Method Volume Share")
        pay_counts = filtered_df["payment_method"].value_counts()
        st.bar_chart(pay_counts)

with tab2:
    st.subheader("Order Transactions Drill-Down")
    st.dataframe(filtered_df[[
        "order_id", "order_date", "customer_name", "customer_state", "category",
        "product_name", "quantity", "unit_price", "discount_pct", "net_revenue",
        "payment_method", "courier_partner", "delivery_time_days", "order_status", "delivery_status"
    ]], use_container_width=True)

    csv = filtered_df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Download Filtered Orders as CSV",
        data=csv,
        file_name='ecommerce_orders_filtered.csv',
        mime='text/csv'
    )

with tab3:
    st.subheader("Executive Report: Order-to-Delivery Trends")
    st.markdown("""
    ### 1. Monthly Seasonality
    - Peak volume concentrated in Q4 festive period with **+173.6% MoM growth in October**.
    - October and November generated 34.3% of total order volume.

    ### 2. Supply Chain Bottlenecks
    - Standard SLA is 4 business days; average fulfillment is **4.36 days**.
    - Festive congestion caused delivery turnaround to stretch from 3.9 days to 5.2 days.

    ### 3. Recommendations
    1. Offer 5% instant discount on UPI prepaid checkouts to mitigate 33.2% COD failures.
    2. Buffer delivery dates during festival peaks to prevent customer cancellations.
    """)
