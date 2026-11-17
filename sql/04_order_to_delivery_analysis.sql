-- ==============================================================================
-- Project: E-Commerce Sales & Logistics Data Analysis
-- Developer: Samiksha Prashant Vartak
-- Component: 04_order_to_delivery_analysis.sql - Order-to-Delivery Performance
-- ==============================================================================

-- -----------------------------------------------------------------------------
-- Query 1: Courier Partner SLA Benchmark & Delivery Punctuality
-- Evaluates on-time vs delayed shipments and average delivery lead time
-- -----------------------------------------------------------------------------
SELECT 
    courier_partner,
    COUNT(order_id) AS total_assigned_orders,
    ROUND(AVG(CASE WHEN order_status = 'Delivered' THEN delivery_time_days END), 2) AS avg_delivery_days,
    SUM(CASE WHEN delivery_status = 'On-Time' THEN 1 ELSE 0 END) AS on_time_orders,
    SUM(CASE WHEN delivery_status = 'Delayed' THEN 1 ELSE 0 END) AS delayed_orders,
    ROUND(100.0 * SUM(CASE WHEN delivery_status = 'On-Time' THEN 1 ELSE 0 END) / 
        NULLIF(SUM(CASE WHEN order_status = 'Delivered' THEN 1 ELSE 0 END), 0), 2) AS on_time_sla_pct
FROM ecommerce_orders
GROUP BY courier_partner
ORDER BY avg_delivery_days ASC;

-- -----------------------------------------------------------------------------
-- Query 2: Regional Order-to-Delivery Turnaround Time by State
-- Identifies geographical fulfillment bottlenecks
-- -----------------------------------------------------------------------------
SELECT 
    customer_state,
    COUNT(order_id) AS total_orders,
    ROUND(AVG(CASE WHEN order_status = 'Delivered' THEN delivery_time_days END), 2) AS avg_delivery_days,
    MIN(CASE WHEN order_status = 'Delivered' THEN delivery_time_days END) AS fastest_delivery_days,
    MAX(CASE WHEN order_status = 'Delivered' THEN delivery_time_days END) AS slowest_delivery_days,
    SUM(CASE WHEN delivery_status = 'Delayed' THEN 1 ELSE 0 END) AS delayed_order_count
FROM ecommerce_orders
WHERE order_status = 'Delivered'
GROUP BY customer_state
ORDER BY avg_delivery_days ASC;

-- -----------------------------------------------------------------------------
-- Query 3: Correlation between Delivery Speed and Customer Satisfaction Rating
-- Demonstrates how delivery delay impacts CSAT ratings
-- -----------------------------------------------------------------------------
SELECT 
    CASE 
        WHEN delivery_time_days <= 2 THEN '1-2 Days (Super Fast)'
        WHEN delivery_time_days <= 4 THEN '3-4 Days (Standard On-Time)'
        WHEN delivery_time_days <= 6 THEN '5-6 Days (Moderate Delay)'
        ELSE '7+ Days (Severe Delay)'
    END AS delivery_turnaround_band,
    COUNT(order_id) AS delivered_orders,
    ROUND(AVG(customer_rating), 2) AS avg_csat_rating,
    ROUND(100.0 * SUM(CASE WHEN customer_rating >= 4 THEN 1 ELSE 0 END) / COUNT(order_id), 2) AS satisfied_customers_pct
FROM ecommerce_orders
WHERE order_status = 'Delivered'
GROUP BY 1
ORDER BY avg_csat_rating DESC;

-- -----------------------------------------------------------------------------
-- Query 4: Festive Season Logistics Bottleneck Analysis (Oct-Nov vs Normal Months)
-- Shows how delivery delays surge during peak festival sales
-- -----------------------------------------------------------------------------
SELECT 
    CASE 
        WHEN order_month IN ('2024-10', '2024-11') THEN 'Festive Season (Oct-Nov)'
        ELSE 'Non-Festive Months (Jan-Sep, Dec)'
    END AS season_period,
    COUNT(order_id) AS order_volume,
    SUM(CASE WHEN order_status = 'Delivered' THEN net_revenue ELSE 0 END) AS net_revenue,
    ROUND(AVG(CASE WHEN order_status = 'Delivered' THEN delivery_time_days END), 2) AS avg_delivery_lead_time,
    ROUND(100.0 * SUM(CASE WHEN delivery_status = 'Delayed' THEN 1 ELSE 0 END) / 
        NULLIF(SUM(CASE WHEN order_status = 'Delivered' THEN 1 ELSE 0 END), 0), 2) AS delayed_delivery_rate_pct
FROM ecommerce_orders
GROUP BY 1;
