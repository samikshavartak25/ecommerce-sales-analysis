"""
E-Commerce Sales Data Analysis using Python (Pandas)
Author: Samiksha Prashant Vartak
Analyzes sales trends, top-performing categories, monthly revenue, and order-to-delivery logistics.
"""

import os
import sqlite3
import csv
from datetime import datetime

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DB_PATH = os.path.join(BASE_DIR, "data", "ecommerce_sales.db")
CSV_PATH = os.path.join(BASE_DIR, "data", "cleaned_ecommerce_orders.csv")

def run_analysis():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    print("=" * 80)
    print("E-COMMERCE SALES DATA ANALYSIS - PYTHON & SQL EXECUTIVE REPORT")
    print("Developer: Samiksha Prashant Vartak")
    print("=" * 80)

    # 1. Total Executive KPIs
    cursor.execute("""
    SELECT 
        COUNT(order_id) AS total_orders,
        SUM(net_revenue) AS gross_revenue,
        SUM(CASE WHEN order_status = 'Delivered' THEN net_revenue ELSE 0 END) AS delivered_revenue,
        ROUND(AVG(net_revenue), 2) AS aov,
        SUM(quantity) AS units_sold,
        ROUND(AVG(CASE WHEN order_status = 'Delivered' THEN delivery_time_days END), 2) AS avg_delivery_time,
        ROUND(100.0 * SUM(CASE WHEN delivery_status = 'On-Time' THEN 1 ELSE 0 END) / 
            NULLIF(SUM(CASE WHEN order_status = 'Delivered' THEN 1 ELSE 0 END), 0), 2) AS on_time_rate
    FROM orders;
    """)
    kpi = cursor.fetchone()
    print("\n[1] Overall E-Commerce Performance KPIs:")
    print(f"  • Total Booked Orders      : {kpi[0]:,}")
    print(f"  • Gross Booked Revenue     : ₹{kpi[1]:,}")
    print(f"  • Net Delivered Revenue    : ₹{kpi[2]:,}")
    print(f"  • Average Order Value (AOV): ₹{kpi[3]:,}")
    print(f"  • Total Units Sold         : {kpi[4]:,} units")
    print(f"  • Average Delivery Time    : {kpi[5]} days")
    print(f"  • On-Time Delivery SLA     : {kpi[6]}%")

    # 2. Monthly Revenue Comparison & MoM Growth
    print("\n[2] Monthly Revenue Comparison (Order-Level Aggregation & MoM Trend):")
    print(f"  {'Month':<10} | {'Orders':<6} | {'Delivered Revenue':<18} | {'AOV':<8} | {'MoM Growth %'}")
    print("  " + "-" * 62)
    cursor.execute("""
    WITH MonthlyAgg AS (
        SELECT 
            order_month,
            order_month_name,
            COUNT(order_id) AS orders,
            SUM(CASE WHEN order_status = 'Delivered' THEN net_revenue ELSE 0 END) AS revenue,
            ROUND(AVG(net_revenue), 2) AS aov
        FROM orders
        GROUP BY order_month
    )
    SELECT 
        order_month_name,
        orders,
        revenue,
        aov,
        LAG(revenue, 1) OVER (ORDER BY order_month) AS prev_rev,
        ROUND(100.0 * (revenue - LAG(revenue, 1) OVER (ORDER BY order_month)) / 
            NULLIF(LAG(revenue, 1) OVER (ORDER BY order_month), 0), 2) AS mom_growth
    FROM MonthlyAgg;
    """)
    for row in cursor.fetchall():
        mom_str = f"{row[5]:+.2f}%" if row[5] is not None else "N/A (Base)"
        print(f"  {row[0]:<10} | {row[1]:<6} | ₹{row[2]:<17,} | ₹{row[3]:<7} | {mom_str}")

    # 3. Top-Performing Product Categories
    print("\n[3] Top-Performing Product Categories by Revenue Contribution:")
    print(f"  {'Category':<24} | {'Orders':<6} | {'Delivered Revenue':<18} | {'Share %':<8} | {'Units Sold'}")
    print("  " + "-" * 72)
    cursor.execute("""
    SELECT 
        category,
        COUNT(order_id) AS orders,
        SUM(CASE WHEN order_status = 'Delivered' THEN net_revenue ELSE 0 END) AS revenue,
        ROUND(100.0 * SUM(CASE WHEN order_status = 'Delivered' THEN net_revenue ELSE 0 END) / 
            (SELECT SUM(CASE WHEN order_status = 'Delivered' THEN net_revenue ELSE 0 END) FROM orders), 2) AS share_pct,
        SUM(quantity) AS units
    FROM orders
    GROUP BY category
    ORDER BY revenue DESC;
    """)
    for row in cursor.fetchall():
        print(f"  {row[0]:<24} | {row[1]:<6} | ₹{row[2]:<17,} | {row[3]:<7}% | {row[4]:,} units")

    # 4. Payment Method & COD Risk Breakdown
    print("\n[4] Payment Method Breakdown & Risk Analysis:")
    cursor.execute("""
    SELECT 
        payment_method,
        COUNT(order_id) AS orders,
        ROUND(100.0 * COUNT(order_id) / (SELECT COUNT(*) FROM orders), 1) AS share,
        ROUND(100.0 * SUM(CASE WHEN order_status = 'Returned' THEN 1 ELSE 0 END) / COUNT(order_id), 2) AS return_rate,
        ROUND(100.0 * SUM(CASE WHEN order_status = 'Cancelled' THEN 1 ELSE 0 END) / COUNT(order_id), 2) AS cancel_rate
    FROM orders
    GROUP BY payment_method
    ORDER BY orders DESC;
    """)
    for row in cursor.fetchall():
        print(f"  • {row[0]:<17}: {row[1]} orders ({row[2]}%) | Returns: {row[3]}% | Cancellations: {row[4]}%")

    # 5. Order-to-Delivery Process Highlights
    print("\n[5] Order-to-Delivery Performance Highlights:")
    cursor.execute("""
    SELECT 
        courier_partner,
        COUNT(order_id) AS total_orders,
        ROUND(AVG(CASE WHEN order_status = 'Delivered' THEN delivery_time_days END), 2) AS avg_days,
        ROUND(100.0 * SUM(CASE WHEN delivery_status = 'On-Time' THEN 1 ELSE 0 END) / 
            NULLIF(SUM(CASE WHEN order_status = 'Delivered' THEN 1 ELSE 0 END), 0), 2) AS on_time_rate
    FROM orders
    GROUP BY courier_partner
    ORDER BY avg_days ASC;
    """)
    for row in cursor.fetchall():
        print(f"  • {row[0]:<20} | Avg Delivery: {row[2]} days | On-Time SLA: {row[3]}% (Orders: {row[1]})")

    conn.close()

if __name__ == "__main__":
    run_analysis()
