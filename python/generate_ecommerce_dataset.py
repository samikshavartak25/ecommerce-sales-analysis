"""
Realistic E-Commerce Sales & Logistics Dataset Generator
Author: Samiksha Prashant Vartak
Generates order-level dataset with revenue, categories, and order-to-delivery metrics.
"""

import csv
import json
import random
import sqlite3
import os
from datetime import datetime, timedelta

random.seed(42)

PROJECT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATA_DIR = os.path.join(PROJECT_DIR, "data")
WEB_DIR = os.path.join(PROJECT_DIR, "web")
os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(WEB_DIR, exist_ok=True)

CUSTOMERS = [
    ("Rahul Sharma", "Maharashtra", "Mumbai"),
    ("Pooja Patel", "Gujarat", "Ahmedabad"),
    ("Aditya Verma", "Delhi", "New Delhi"),
    ("Sneha Nair", "Karnataka", "Bengaluru"),
    ("Kunal Deshmukh", "Maharashtra", "Pune"),
    ("Ananya Iyer", "Tamil Nadu", "Chennai"),
    ("Rohan Kulkarni", "Maharashtra", "Nagpur"),
    ("Priyanka Reddy", "Telangana", "Hyderabad"),
    ("Vikram Singh", "Rajasthan", "Jaipur"),
    ("Divya Joshi", "Maharashtra", "Thane"),
    ("Tanmay Sawant", "Maharashtra", "Palghar"),
    ("Ishita Sen", "West Bengal", "Kolkata"),
    ("Siddhesh Pawar", "Maharashtra", "Nashik"),
    ("Meera Nambiar", "Kerala", "Kochi"),
    ("Gaurav Bhatia", "Haryana", "Gurugram"),
    ("Shruti Mehta", "Gujarat", "Surat"),
    ("Atharva Patil", "Maharashtra", "Kolhapur"),
    ("Sakshi Bansal", "Uttar Pradesh", "Noida"),
    ("Nikhil Dave", "Gujarat", "Vadodara"),
    ("Mansi Vartak", "Maharashtra", "Palghar"),
    ("Prathamesh Jadhav", "Maharashtra", "Navi Mumbai"),
    ("Kavya Pillai", "Karnataka", "Mysuru"),
    ("Akash Mishra", "Madhya Pradesh", "Indore"),
    ("Riddhi Chauhan", "Maharashtra", "Palghar"),
    ("Mayur Gandhi", "Maharashtra", "Solapur")
]

PRODUCTS_CATALOG = {
    "Electronics": [
        ("Wireless Noise-Canceling Headphones", 3499),
        ("Smart Fitness Watch AMOLED", 2999),
        ("Fast-Charging 20000mAh Power Bank", 1499),
        ("4K Ultra HD Action Camera", 6999),
        ("Ergonomic Wireless Gaming Mouse", 1299),
        ("Bluetooth Portable Speaker 20W", 2199),
        ("Mechanical RGB Keyboard", 2799),
        ("USB-C Multiport Hub Adapter", 1199)
    ],
    "Fashion & Apparel": [
        ("Men Slim-Fit Cotton Casual Shirt", 1299),
        ("Women Handloom Ethnic Kurti", 1499),
        ("Classic Stretch Denim Jeans", 1899),
        ("Lightweight Breathable Running Shoes", 2499),
        ("Oversized Graphic Cotton T-Shirt", 799),
        ("Formal Leather Belt & Wallet Combo", 999),
        ("Water-Resistant Daily Backpack", 1399),
        ("Athletic Quick-Dry Track Pants", 1099)
    ],
    "Home & Kitchen": [
        ("Non-Stick 3-Piece Cookware Set", 2599),
        ("Digital Air Fryer 4.5 Liter", 4999),
        ("Stainless Steel Electric Kettle 1.8L", 999),
        ("Cold Press Slow Juicer", 5499),
        ("Microfiber Queen Size Bedsheet Set", 899),
        ("Smart Automatic Robot Vacuum Cleaner", 12999),
        ("500W Mixer Grinder with 3 Jars", 2299),
        ("Aroma Oil Diffuser & Humidifier", 1199)
    ],
    "Beauty & Personal Care": [
        ("Vitamin C Radiance Face Serum", 699),
        ("Hydrating Daily Sunscreen SPF 50", 499),
        ("Cordless Beard Trimmer with Titanium Blades", 1399),
        ("Ionic Hair Dryer with Diffuser", 1799),
        ("Organic Tea Tree Anti-Acne Face Wash", 399),
        ("Luxury Long-Lasting Eau De Parfum", 1599),
        ("Argan Oil Hair Treatment Mask", 599)
    ],
    "Sports & Fitness": [
        ("Anti-Skid Eco-Friendly Yoga Mat", 899),
        ("Adjustable Cast Iron Dumbbell Set 10kg", 2499),
        ("Heavy-Duty Pull-Up Resistance Bands", 699),
        ("Professional Carbon Badminton Racket", 1699),
        ("Isolate 100% Whey Protein Powder 1kg", 2899),
        ("Insulated Stainless Steel Shaker Bottle", 599)
    ]
}

PAYMENT_METHODS = ["UPI", "Credit Card", "Debit Card", "Cash on Delivery", "Net Banking"]
PAYMENT_WEIGHTS = [0.44, 0.24, 0.10, 0.17, 0.05]

COURIER_PARTNERS = ["BlueDart Express", "Delhivery Surface", "Shadowfax Prime", "DTDC Air"]

def generate_orders(num_orders=1250):
    start_date = datetime(2024, 1, 1)
    orders = []
    raw_orders = []

    for i in range(1, num_orders + 1):
        order_id = f"ORD-2024-{1000 + i}"
        
        # Date distribution with festive surge in Oct (festive season) & Nov (Diwali)
        month_roll = random.random()
        if month_roll < 0.22:
            # 22% festive spike in Oct-Nov
            rand_day = random.randint(275, 335)
        else:
            rand_day = random.randint(0, 364)
            
        order_dt = start_date + timedelta(days=rand_day, hours=random.randint(8, 22), minutes=random.randint(0, 59))
        order_date_str = order_dt.strftime("%Y-%m-%d")
        order_time_str = order_dt.strftime("%H:%M:%S")

        cust_name, cust_state, cust_city = random.choice(CUSTOMERS)
        cust_id = f"CUST-{abs(hash(cust_name)) % 900 + 100}"

        category = random.choice(list(PRODUCTS_CATALOG.keys()))
        prod_name, unit_price = random.choice(PRODUCTS_CATALOG[category])

        quantity = random.choices([1, 2, 3, 4], weights=[0.68, 0.22, 0.07, 0.03])[0]
        discount_pct = random.choice([0, 5, 10, 15, 20, 25])
        gross_amount = unit_price * quantity
        discount_amount = int(round(gross_amount * (discount_pct / 100.0)))
        net_revenue = gross_amount - discount_amount

        pay_method = random.choices(PAYMENT_METHODS, weights=PAYMENT_WEIGHTS)[0]

        # COD returns & cancellations are significantly higher (industry standard)
        if pay_method == "Cash on Delivery":
            status_roll = random.random()
            if status_roll < 0.16:
                status = "Cancelled"
            elif status_roll < 0.30:
                status = "Returned"
            else:
                status = "Delivered"
        else:
            status_roll = random.random()
            if status_roll < 0.04:
                status = "Cancelled"
            elif status_roll < 0.09:
                status = "Returned"
            else:
                status = "Delivered"

        courier = random.choice(COURIER_PARTNERS)

        # Shipping and Delivery duration
        # Festive season has higher shipping delays
        is_festive = order_dt.month in [10, 11]
        dispatch_delay = random.choices([1, 2, 3], weights=[0.65, 0.25, 0.10] if not is_festive else [0.40, 0.40, 0.20])[0]
        transit_delay = random.choices([1, 2, 3, 4, 5, 6], weights=[0.20, 0.35, 0.25, 0.12, 0.05, 0.03] if not is_festive else [0.08, 0.20, 0.30, 0.22, 0.12, 0.08])[0]

        dispatch_dt = order_dt + timedelta(days=dispatch_delay)
        delivery_dt = dispatch_dt + timedelta(days=transit_delay)
        delivery_time_days = dispatch_delay + transit_delay
        expected_days = 4  # Standard SLA benchmark

        if status == "Cancelled":
            delivery_date_str = "N/A"
            delivery_time_days = 0
            delivery_status = "Cancelled"
            rating = None
        elif status == "Returned":
            delivery_date_str = delivery_dt.strftime("%Y-%m-%d")
            delivery_status = "Returned"
            rating = random.choice([1, 2, 3])
        else:
            delivery_date_str = delivery_dt.strftime("%Y-%m-%d")
            delivery_status = "On-Time" if delivery_time_days <= expected_days else "Delayed"
            # Rating correlated with delivery punctuality
            if delivery_status == "On-Time":
                rating = random.choices([5, 4, 3], weights=[0.65, 0.25, 0.10])[0]
            else:
                rating = random.choices([3, 2, 1], weights=[0.40, 0.35, 0.25])[0]

        clean_record = {
            "order_id": order_id,
            "order_date": order_date_str,
            "order_month": order_dt.strftime("%Y-%m"),
            "order_month_name": order_dt.strftime("%b %Y"),
            "customer_id": cust_id,
            "customer_name": cust_name,
            "customer_state": cust_state,
            "customer_city": cust_city,
            "category": category,
            "product_name": prod_name,
            "unit_price": unit_price,
            "quantity": quantity,
            "gross_amount": gross_amount,
            "discount_pct": discount_pct,
            "net_revenue": net_revenue,
            "payment_method": pay_method,
            "order_status": status,
            "courier_partner": courier,
            "delivery_date": delivery_date_str,
            "delivery_time_days": delivery_time_days,
            "delivery_status": delivery_status,
            "customer_rating": rating if rating is not None else 0
        }
        orders.append(clean_record)

        # Raw record with typical data inconsistencies (inconsistent casing, missing values, spaces)
        raw_cust = cust_name
        raw_cat = category
        raw_pay = pay_method
        if i % 18 == 0:
            raw_cat = category.lower()
        if i % 22 == 0:
            raw_cust = f"  {cust_name.upper()} "
        if i % 30 == 0:
            raw_pay = pay_method.replace(" ", "_").lower()

        raw_orders.append({
            "OrderID": order_id,
            "OrderDate": order_date_str,
            "CustomerName": raw_cust,
            "State": cust_state,
            "City": cust_city,
            "Category": raw_cat,
            "Product": prod_name,
            "UnitPrice": unit_price,
            "Qty": quantity,
            "DiscountPct": discount_pct,
            "NetRevenue": net_revenue,
            "PaymentMode": raw_pay,
            "OrderStatus": status,
            "Courier": courier,
            "DeliveryDate": delivery_date_str,
            "DeliveryDays": delivery_time_days if delivery_date_str != "N/A" else "",
            "Rating": rating if rating is not None else ""
        })

    return raw_orders, orders

def main():
    raw_data, clean_data = generate_orders(1250)

    # 1. Save Cleaned Data CSV
    clean_csv_path = os.path.join(DATA_DIR, "cleaned_ecommerce_orders.csv")
    with open(clean_csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(clean_data[0].keys()))
        writer.writeheader()
        writer.writerows(clean_data)
    print(f"Generated clean CSV: {clean_csv_path} ({len(clean_data)} rows)")

    # 2. Save Raw Data CSV
    raw_csv_path = os.path.join(DATA_DIR, "raw_ecommerce_orders.csv")
    with open(raw_csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(raw_data[0].keys()))
        writer.writeheader()
        writer.writerows(raw_data)
    print(f"Generated raw CSV: {raw_csv_path} ({len(raw_data)} rows)")

    # 3. Save JSON for Web Dashboard
    json_path = os.path.join(WEB_DIR, "ecommerce_data.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(clean_data, f, indent=2)
    print(f"Generated web JSON: {json_path}")

    # 4. Generate data.js for zero-server instant browser launch
    js_data_path = os.path.join(WEB_DIR, "data.js")
    with open(js_data_path, "w", encoding="utf-8") as f:
        f.write("window.ECOMMERCE_DATA = " + json.dumps(clean_data) + ";\n")
    print(f"Generated web data.js: {js_data_path}")

    # 5. Populate SQLite Database
    db_path = os.path.join(DATA_DIR, "ecommerce_sales.db")
    if os.path.exists(db_path):
        os.remove(db_path)

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE orders (
        order_id TEXT PRIMARY KEY,
        order_date TEXT NOT NULL,
        order_month TEXT NOT NULL,
        order_month_name TEXT NOT NULL,
        customer_id TEXT NOT NULL,
        customer_name TEXT NOT NULL,
        customer_state TEXT NOT NULL,
        customer_city TEXT NOT NULL,
        category TEXT NOT NULL,
        product_name TEXT NOT NULL,
        unit_price INTEGER NOT NULL,
        quantity INTEGER NOT NULL,
        gross_amount INTEGER NOT NULL,
        discount_pct INTEGER NOT NULL,
        net_revenue INTEGER NOT NULL,
        payment_method TEXT NOT NULL,
        order_status TEXT NOT NULL,
        courier_partner TEXT NOT NULL,
        delivery_date TEXT NOT NULL,
        delivery_time_days INTEGER NOT NULL,
        delivery_status TEXT NOT NULL,
        customer_rating INTEGER NOT NULL
    );
    """)

    insert_sql = """
    INSERT INTO orders (
        order_id, order_date, order_month, order_month_name, customer_id, customer_name,
        customer_state, customer_city, category, product_name, unit_price, quantity,
        gross_amount, discount_pct, net_revenue, payment_method, order_status,
        courier_partner, delivery_date, delivery_time_days, delivery_status, customer_rating
    ) VALUES (
        :order_id, :order_date, :order_month, :order_month_name, :customer_id, :customer_name,
        :customer_state, :customer_city, :category, :product_name, :unit_price, :quantity,
        :gross_amount, :discount_pct, :net_revenue, :payment_method, :order_status,
        :courier_partner, :delivery_date, :delivery_time_days, :delivery_status, :customer_rating
    );
    """
    cursor.executemany(insert_sql, clean_data)
    conn.commit()
    conn.close()
    print(f"Populated SQLite database: {db_path} with {len(clean_data)} records.")

if __name__ == "__main__":
    main()
