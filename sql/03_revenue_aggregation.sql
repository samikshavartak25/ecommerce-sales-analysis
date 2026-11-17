-- ==============================================================================
-- Project: E-Commerce Sales & Logistics Data Analysis
-- Developer: Samiksha Prashant Vartak
-- Component: 03_revenue_aggregation.sql - Monthly Revenue Comparison & Performance
-- ==============================================================================

-- -----------------------------------------------------------------------------
-- Query 1: Monthly Revenue Comparison with Month-over-Month (MoM) Growth Rate
-- Extracts order-level data, aggregates net revenue, and computes percentage delta
-- -----------------------------------------------------------------------------
WITH MonthlyAggregates AS (
    SELECT 
        order_month,
        order_month_name,
        COUNT(order_id) AS total_orders,
        SUM(CASE WHEN order_status = 'Delivered' THEN net_revenue ELSE 0 END) AS net_delivered_revenue,
        SUM(net_revenue) AS gross_booked_revenue,
        ROUND(AVG(net_revenue), 2) AS average_order_value,
        SUM(quantity) AS total_units_sold
    FROM ecommerce_orders
    GROUP BY order_month, order_month_name
)
SELECT 
    order_month,
    order_month_name,
    total_orders,
    net_delivered_revenue,
    average_order_value,
    total_units_sold,
    LAG(net_delivered_revenue, 1) OVER (ORDER BY order_month) AS previous_month_revenue,
    ROUND(
        100.0 * (net_delivered_revenue - LAG(net_delivered_revenue, 1) OVER (ORDER BY order_month)) / 
        NULLIF(LAG(net_delivered_revenue, 1) OVER (ORDER BY order_month), 0), 
        2
    ) AS mom_growth_pct
FROM MonthlyAggregates
ORDER BY order_month;

-- -----------------------------------------------------------------------------
-- Query 2: Top-Performing Categories by Net Revenue & Order Volume
-- Identifies top categories and their relative percentage contribution
-- -----------------------------------------------------------------------------
SELECT 
    category,
    COUNT(order_id) AS total_orders,
    SUM(quantity) AS total_units_sold,
    SUM(net_revenue) AS gross_revenue,
    SUM(CASE WHEN order_status = 'Delivered' THEN net_revenue ELSE 0 END) AS delivered_revenue,
    ROUND(100.0 * SUM(CASE WHEN order_status = 'Delivered' THEN net_revenue ELSE 0 END) / 
        (SELECT SUM(CASE WHEN order_status = 'Delivered' THEN net_revenue ELSE 0 END) FROM ecommerce_orders), 2) AS revenue_share_pct,
    ROUND(AVG(net_revenue), 2) AS category_avg_order_value
FROM ecommerce_orders
GROUP BY category
ORDER BY delivered_revenue DESC;

-- -----------------------------------------------------------------------------
-- Query 3: Payment Method Performance & Cash on Delivery (COD) Risk Analysis
-- Compares revenue share and cancellation/return rates across payment modes
-- -----------------------------------------------------------------------------
SELECT 
    payment_method,
    COUNT(order_id) AS total_orders,
    ROUND(100.0 * COUNT(order_id) / (SELECT COUNT(*) FROM ecommerce_orders), 1) AS order_share_pct,
    SUM(CASE WHEN order_status = 'Delivered' THEN net_revenue ELSE 0 END) AS realized_revenue,
    SUM(CASE WHEN order_status = 'Cancelled' THEN 1 ELSE 0 END) AS cancelled_orders,
    SUM(CASE WHEN order_status = 'Returned' THEN 1 ELSE 0 END) AS returned_orders,
    ROUND(100.0 * SUM(CASE WHEN order_status = 'Cancelled' THEN 1 ELSE 0 END) / COUNT(order_id), 2) AS cancellation_rate_pct,
    ROUND(100.0 * SUM(CASE WHEN order_status = 'Returned' THEN 1 ELSE 0 END) / COUNT(order_id), 2) AS return_rate_pct
FROM ecommerce_orders
GROUP BY payment_method
ORDER BY total_orders DESC;

-- -----------------------------------------------------------------------------
-- Query 4: Top 10 Best-Selling Products by Revenue
-- -----------------------------------------------------------------------------
SELECT 
    product_name,
    category,
    SUM(quantity) AS units_sold,
    SUM(CASE WHEN order_status = 'Delivered' THEN net_revenue ELSE 0 END) AS total_sales_revenue,
    ROUND(AVG(customer_rating), 2) AS avg_rating
FROM ecommerce_orders
WHERE order_status = 'Delivered'
GROUP BY product_name, category
ORDER BY total_sales_revenue DESC
LIMIT 10;
