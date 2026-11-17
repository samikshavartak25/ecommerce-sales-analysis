-- ==============================================================================
-- Project: E-Commerce Sales & Logistics Data Analysis
-- Developer: Samiksha Prashant Vartak
-- Component: 02_data_cleaning.sql - Data Validation & Transformation Queries
-- ==============================================================================

-- -----------------------------------------------------------------------------
-- Step 1: Standardize String Fields (Trimming whitespaces and consistent casing)
-- -----------------------------------------------------------------------------
UPDATE ecommerce_orders
SET 
    customer_name = TRIM(customer_name),
    category = CASE 
        WHEN LOWER(TRIM(category)) LIKE '%electronic%' THEN 'Electronics'
        WHEN LOWER(TRIM(category)) LIKE '%fashion%' OR LOWER(TRIM(category)) LIKE '%apparel%' THEN 'Fashion & Apparel'
        WHEN LOWER(TRIM(category)) LIKE '%kitchen%' OR LOWER(TRIM(category)) LIKE '%home%' THEN 'Home & Kitchen'
        WHEN LOWER(TRIM(category)) LIKE '%beauty%' OR LOWER(TRIM(category)) LIKE '%personal%' THEN 'Beauty & Personal Care'
        WHEN LOWER(TRIM(category)) LIKE '%sport%' OR LOWER(TRIM(category)) LIKE '%fitness%' THEN 'Sports & Fitness'
        ELSE TRIM(category)
    END,
    payment_method = CASE 
        WHEN LOWER(payment_method) LIKE '%cod%' OR LOWER(payment_method) LIKE '%cash%' THEN 'Cash on Delivery'
        WHEN LOWER(payment_method) LIKE '%upi%' THEN 'UPI'
        WHEN LOWER(payment_method) LIKE '%credit%' THEN 'Credit Card'
        WHEN LOWER(payment_method) LIKE '%debit%' THEN 'Debit Card'
        WHEN LOWER(payment_method) LIKE '%net%' THEN 'Net Banking'
        ELSE TRIM(payment_method)
    END;

-- -----------------------------------------------------------------------------
-- Step 2: Validate Revenue Consistency (Gross - Discount = Net Revenue)
-- -----------------------------------------------------------------------------
UPDATE ecommerce_orders
SET 
    gross_amount = unit_price * quantity,
    net_revenue = ROUND((unit_price * quantity) * (1.0 - (discount_pct / 100.0)), 2);

-- -----------------------------------------------------------------------------
-- Step 3: Compute and Validate Delivery Lead Time
-- -----------------------------------------------------------------------------
UPDATE ecommerce_orders
SET delivery_status = CASE 
    WHEN order_status = 'Cancelled' THEN 'Cancelled'
    WHEN order_status = 'Returned' THEN 'Returned'
    WHEN delivery_time_days <= 4 THEN 'On-Time'
    ELSE 'Delayed'
END;
