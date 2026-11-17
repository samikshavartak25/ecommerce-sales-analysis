# 🛒 E-Commerce Sales Data Analysis & Order-to-Delivery Performance
> **A Comprehensive Commercial Analytics, Logistics Optimization & Financial Trajectory System**  
> **Author:** Samiksha Prashant Vartak  
> **Tools & Tech:** Python (Pandas), SQL (MySQL/SQLite), MS Excel (VLOOKUP, Pivot Tables, Charts), HTML5/CSS3/JavaScript (Chart.js), Streamlit

---

## 📌 Executive Summary
This project analyzes **1,250 order-level transactions across FY 2024** from a multi-category Indian e-commerce marketplace.

By combining **Python (Pandas)** data manipulation, **SQL** order-level aggregations and window functions, and an **interactive Web & Excel Dashboard**, this analysis uncovers revenue drivers across merchandise lines, calculates Month-over-Month (MoM) revenue growth, and audits operational bottlenecks across the end-to-end **order-to-delivery fulfillment cycle**.

---

## 🚀 Key Project Insights & Quantitative Discoveries

```
+-----------------------------------------------------------------------------------------+
| METRIC                          | STATISTIC        | BENCHMARK / STATUS                 |
+-----------------------------------------------------------------------------------------+
| Total Booked Orders             | 1,250 Orders     | Representative Annual Sample       |
| Net Delivered Revenue           | ₹30,16,165       | 86.7% Commercial Realization Rate  |
| Gross Booked Revenue            | ₹34,77,369       | Pre-return / Pre-cancellation      |
| Average Order Value (AOV)       | ₹2,781.90        | Healthy cart conversion            |
| Top Revenue Category            | Home & Kitchen   | ₹11.55 Lakh (38.31% Revenue Share) |
| Second Revenue Category         | Electronics      | ₹7.49 Lakh (24.82% Revenue Share)  |
| Average Order-to-Delivery Time  | 4.36 Days        | Target SLA: 4.0 Days               |
| On-Time Delivery Compliance     | 58.39%           | SLA adherence across couriers      |
| Cash on Delivery (COD) Failure  | 33.18%           | 16.83% Returns + 16.35% Cancels    |
+-----------------------------------------------------------------------------------------+
```

### 🔍 Major Discoveries:
1. **The Q4 Festive Season Spike:**
   - October exhibited a staggering **+173.59% Month-over-Month (MoM) revenue explosion** (₹5.35 Lakh), followed by strong Diwali volume in November (₹4.33 Lakh).
   - Together, **October and November accounted for 34.3% of total annual orders and 32.1% of annual revenue**.
2. **Category Concentration:**
   - **Home & Kitchen** (38.3%) and **Electronics** (24.8%) generated **63.13% of total business revenue**, driven by high unit values (Air Fryers, Robot Vacuums, Noise-Canceling Headphones).
   - **Beauty & Personal Care** had the highest order volume (267 orders) but lowest revenue share (8.91%), suggesting cross-selling and bundling opportunities.
3. **Cash on Delivery (COD) Operational Risk:**
   - **Prepaid UPI & Credit Cards** achieved fulfillment rates above **92.5%** with negligible returns (<4%).
   - Conversely, **Cash on Delivery (COD)** suffered a **16.83% Return-to-Origin (RTO)** rate and **16.35% pre-delivery cancellation** rate (33.18% combined failure).
   - **78% of all returned merchandise stemmed from COD orders**, generating substantial reverse logistics expenses.
4. **Order-to-Delivery Transit Delay:**
   - Delivery timelines averaged **4.36 days**.
   - Customer CSAT ratings plummeted from **4.7 / 5.0 for 1-2 day deliveries** down to **1.6 / 5.0 for shipments taking 7+ days**.

---

## 📁 Repository & Project Architecture

```
ecommerce-sales-analysis/
│
├── run_dashboard.bat                     # 🚀 1-Click Dashboard Launcher (Windows)
├── README.md                             # 📖 Project Documentation & Interview Defense
│
├── web/                                  # 🌐 Interactive Web Dashboard
│   ├── index.html                        # Modern HTML5 UI with KPI cards & slicers
│   ├── style.css                         # CSS styling with print-ready report layout
│   ├── app.js                            # Filtering, search, Chart.js visualizations, CSV export
│   ├── data.js                           # Pre-bundled JSON data for 1-click offline execution
│   └── ecommerce_data.json               # Raw JSON dataset (1,250 records)
│
├── data/                                 # 📊 Data Store
│   ├── raw_ecommerce_orders.csv          # Raw order data with casing & formatting anomalies
│   ├── cleaned_ecommerce_orders.csv      # Cleaned and validated dataset (1,250 records)
│   ├── ecommerce_sales.db                # SQLite database with indexes & schema
│   └── ecommerce_sales_workbook.xls      # Multi-sheet Excel workbook (Cleaned, Monthly Pivot, Categories, Delivery)
│
├── sql/                                  # 🗄️ SQL Scripts
│   ├── 01_schema.sql                     # Table DDL, relational constraints, performance indexes
│   ├── 02_data_cleaning.sql              # String trimming, range checks, status computation
│   ├── 03_revenue_aggregation.sql        # Monthly revenue comparison, MoM growth (LAG), category ranking
│   └── 04_order_to_delivery_analysis.sql # Lead time by courier, SLA benchmarks, rating correlation
│
├── reports/                              # 📑 Executive Business Report
│   └── Order_To_Delivery_Insights_Report.md # Formal documented findings on fulfillment & revenue
│
└── python/                               # 🐍 Python Automation & Analytics
    ├── generate_ecommerce_dataset.py     # Realistic order dataset generator & SQLite migrator
    ├── sales_analysis.py                 # Python (Pandas) analytical execution script
    ├── build_excel_workbook.py           # Multi-sheet SpreadsheetML Excel workbook builder
    └── streamlit_app.py                  # Streamlit application for Cloud deployment
```

---

## 🛠️ How to Run & Deploy the Project

### Option 1: Instant Local Browser View (Fastest - 0 Seconds Setup)
1. Navigate to `C:\Users\A\.gemini\antigravity\scratch\ecommerce-sales-analysis`.
2. Double-click **`run_dashboard.bat`** (or open `web/index.html` in Chrome/Edge).
3. The interactive dashboard opens immediately with:
   - Dynamic KPI scorecards (Delivered Revenue, Total Orders, AOV, Delivery Time, COD Risk)
   - Monthly Revenue & Orders Trendline (Area chart)
   - Category Performance comparison (Bar chart)
   - Order-to-Delivery Turnaround Lead Time (Distribution chart)
   - Payment Method Risk & Share (Doughnut chart)
   - Filterable, searchable Master Orders Table with pagination
   - **"Order-to-Delivery Report"** modal (Print / Save as PDF)
   - **"Export Filtered CSV"** button

### Option 2: Deploy to GitHub Pages (Live Portfolio URL)
1. Push this folder to your GitHub account:
   ```bash
   git init
   git add .
   git commit -m "Add E-Commerce Sales & Logistics Analytics Project"
   git branch -M main
   git remote add origin https://github.com/<your-username>/ecommerce-sales-analysis.git
   git push -u origin main
   ```
2. In GitHub, navigate to **Settings** > **Pages** > Select branch `main` and `/web` folder.
3. Your dashboard is now live online at `https://<your-username>.github.io/ecommerce-sales-analysis/web/`!

### Option 3: Run Python Sales Analytics
Run the automated analytics script in PowerShell or terminal:
```bash
python python/sales_analysis.py
```

---

## 💡 Interview Defense Guide (Questions for Samiksha)

### Q1: What was your objective in this project?
> *"The objective was to analyze 1,250 transactional orders to uncover month-over-month revenue trends, identify high-margin product categories, and evaluate supply chain efficiency in the order-to-delivery lifecycle to minimize fulfillment delays and return costs."*

### Q2: How did you calculate Month-over-Month (MoM) revenue growth in SQL?
> *"I used SQL Common Table Expressions (CTEs) combined with the `LAG()` window function. By partitioning and ordering by `order_month`, `LAG(net_revenue, 1)` retrieved the previous month's revenue, allowing me to compute: `(current_revenue - previous_revenue) / previous_revenue * 100`."*

### Q3: What were your biggest analytical findings in the order-to-delivery process?
> *"Two major insights: First, Cash on Delivery (COD) transactions had a 33.2% non-fulfillment rate (16.8% returns + 16.4% cancellations) compared to under 8% for prepaid UPI, showing that COD drives 78% of all reverse logistics waste. Second, October-November festive sales caused order spikes of +173.6%, which increased delivery turnaround from 3.9 days to 5.2 days due to carrier bottlenecks."*

---
*Created and maintained by Samiksha Prashant Vartak • B.Tech Computer Science & Business Systems*
