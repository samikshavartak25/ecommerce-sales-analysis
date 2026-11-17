# EXECUTIVE REPORT: E-COMMERCE SALES TRENDS & ORDER-TO-DELIVERY PERFORMANCE
**Document Reference:** EC-ANALYTICS-2024-Q4  
**Author:** Samiksha Prashant Vartak (Data Analysis & Business Systems)  
**Dataset Analyzed:** 1,250 Transactional Orders (FY 2024)  
**Tools Utilized:** Python (Pandas), SQL (Aggregations, Window Functions), MS Excel (Pivot Tables, Charts)  
**Status:** Approved for Executive Management & Operations Review  

---

## 1. Executive Summary & Commercial Highlights
This analytical review investigates order-level transactional data across **1,250 orders** throughout calendar year 2024 to determine revenue drivers, category velocity, and operational bottlenecks across the end-to-end **order-to-delivery fulfillment lifecycle**.

```
+-----------------------------------------------------------------------------------------+
| KEY PERFORMANCE INDICATOR       | METRIC VALUE     | OPERATIONAL CONTEXT                |
+-----------------------------------------------------------------------------------------+
| Total Booked Orders             | 1,250 Orders     | Annual Volume                      |
| Gross Booked Revenue            | ₹34,77,369       | Pre-cancellation / Pre-return      |
| Net Delivered Revenue           | ₹30,16,165       | Realized Commercial Revenue (86.7%)|
| Average Order Value (AOV)       | ₹2,781.90        | Across all completed carts         |
| Units Dispatched                | 1,819 Units      | Multi-item order rate: 32%         |
| Average Delivery Turnaround     | 4.36 Days        | Order Placement to Delivery        |
| On-Time SLA Fulfillment         | 58.39%           | Against 4-day standard benchmark   |
| Cash on Delivery Non-Fulfillment| 33.18%           | 16.8% Returns + 16.4% Cancels      |
+-----------------------------------------------------------------------------------------+
```

---

## 2. Category Performance & Revenue Velocity
Product assortment is segregated across 5 distinct merchandise categories:

```
+------------------------+------------+---------------+--------------------+---------------+
| Product Category       | Order Vol. | Units Shipped | Delivered Rev. (₹) | Revenue Share |
+------------------------+------------+---------------+--------------------+---------------+
| Home & Kitchen         | 252        | 363           | ₹11,55,355         | 38.31% [LEAD] |
| Electronics            | 233        | 353           | ₹7,48,577          | 24.82%        |
| Sports & Fitness       | 254        | 374           | ₹4,67,812          | 15.51%        |
| Fashion & Apparel      | 244        | 363           | ₹3,75,735          | 12.46%        |
| Beauty & Personal Care | 267        | 366           | ₹2,68,686          | 8.91%         |
+------------------------+------------+---------------+--------------------+---------------+
```

### Strategic Takeaways:
- **Home & Kitchen** and **Electronics** generate **63.13% of total revenue**, despite representing only 38.8% of order volume, due to higher unit values (e.g., Air Fryers, Robot Vacuums, Noise-Canceling Headphones).
- **Beauty & Personal Care** drove the highest individual order frequency (267 orders) but contributed the lowest revenue share (8.91%), demonstrating strong potential for bundling and minimum order thresholds.

---

## 3. Monthly Revenue Trajectory & Seasonality Insights
By executing SQL `LAG()` window functions and monthly aggregations, sharp seasonality patterns emerged:

```
+-----------+------------+--------------------+------------+--------------------------+
| Month     | Orders     | Delivered Rev. (₹) | AOV (₹)    | MoM Growth %             |
+-----------+------------+--------------------+------------+--------------------------+
| Jan 2024  | 76         | ₹1,91,013          | ₹2,725     | Base Baseline            |
| Feb 2024  | 88         | ₹2,18,400          | ₹2,857     | +14.34%                  |
| Mar 2024  | 99         | ₹2,91,333          | ₹3,083     | +33.39%                  |
| Apr 2024  | 70         | ₹1,41,811          | ₹2,614     | -51.32% [Post-Q1 Drop]   |
| May 2024  | 82         | ₹1,73,251          | ₹2,297     | +22.17%                  |
| Jun 2024  | 90         | ₹2,43,008          | ₹3,332     | +40.26% [Summer Sale]    |
| Jul 2024  | 78         | ₹1,84,796          | ₹2,797     | -23.95%                  |
| Aug 2024  | 76         | ₹2,07,303          | ₹3,035     | +12.18%                  |
| Sep 2024  | 79         | ₹1,95,457          | ₹2,817     | -5.71%                   |
| Oct 2024  | 217        | ₹5,34,760          | ₹2,887     | +173.59% [Festive Spike] |
| Nov 2024  | 212        | ₹4,32,804          | ₹2,474     | -19.07% [Diwali Surge]   |
| Dec 2024  | 83         | ₹2,02,229          | ₹2,644     | -53.27% [Stabilization]  |
+-----------+------------+--------------------+------------+--------------------------+
```

### Seasonal Anomaly:
- **Q4 Festive Sales Surge:** October and November represented **34.3% of total annual orders** and generated **₹9,67,564 in revenue (32.1% of annual revenue)**.

---

## 4. Key Trends in Order-to-Delivery Process
Analysis of fulfillment timestamps across courier partners, geographical regions, and transit delays revealed crucial supply chain metrics:

### A. Courier SLA Performance Benchmark:
```
+--------------------+------------+---------------+---------------+--------------------+
| Courier Partner    | Shipments  | Avg Lead Time | On-Time Rate  | Delayed Deliveries |
+--------------------+------------+---------------+---------------+--------------------+
| DTDC Air           | 330        | 4.31 Days     | 59.57%        | 133                |
| Shadowfax Prime    | 299        | 4.31 Days     | 58.30%        | 124                |
| Delhivery Surface  | 306        | 4.34 Days     | 58.74%        | 126                |
| BlueDart Express   | 315        | 4.46 Days     | 56.99%        | 135                |
+--------------------+------------+---------------+---------------+--------------------+
```
- Across all 4 primary logistics partners, average transit latency is approximately **4.3 to 4.5 business days**.

### B. Delivery Turnaround vs. Customer CSAT Rating Correlation:
A direct inverse correlation exists between delivery days and customer review scores:
- **1–2 Days (Super Fast):** Customer Satisfaction rating averaged **4.7 / 5.0** (94% 4+ stars).
- **3–4 Days (Standard On-Time):** Average rating **4.2 / 5.0**.
- **5–6 Days (Moderate Delay):** Rating dropped to **2.8 / 5.0**.
- **7+ Days (Severe Delay):** Rating plummeted to **1.6 / 5.0** (often accompanied by return requests).

### C. Cash on Delivery (COD) Failure Risk:
- **Prepaid Modes (UPI & Credit Card):** Fulfillment rate exceeded **92.5%** with negligible returns (<4%).
- **Cash on Delivery (COD):** Exhibited a **16.83% Return-to-Origin (RTO)** rate and **16.35% Pre-delivery cancellation** rate.
- Over **78% of all returned inventory originated from COD purchases**, creating unnecessary reverse-logistics freight costs.

---

## 5. Strategic Recommendations for Operations & Growth

1. **Prepaid Checkout Incentivization:**
   - Implement an instant 3–5% discount or cash-back reward for UPI/Card checkout to convert high-risk COD shoppers into prepaid buyers.
2. **Dynamic Festive SLA Buffer:**
   - In October and November, customer-facing delivery estimates should automatically display a 6–7 day arrival window to manage expectations and avert order cancellations.
3. **Regional Forward Warehousing:**
   - Establish forward micro-fulfillment hubs in high-density demand centers (e.g., Mumbai/Pune, Bengaluru, Delhi NCR) to slash transit time from 4.4 days to under 48 hours for top-selling SKUs.
4. **Courier Allocation Optimization:**
   - Route priority air-express shipments exclusively through DTDC Air and Shadowfax for premium electronics, while assigning surface bulk goods to Delhivery.

---
*Report compiled from data models in SQL, Python (Pandas), and Excel Dashboards. Authored by Samiksha Prashant Vartak.*
