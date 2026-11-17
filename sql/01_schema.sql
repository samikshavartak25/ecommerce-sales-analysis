-- ==============================================================================
-- Project: E-Commerce Sales & Logistics Data Analysis
-- Developer: Samiksha Prashant Vartak
-- Component: 01_schema.sql - Database Schema Definition
-- Compatible with: MySQL 8.0+, SQLite 3, PostgreSQL 14+
-- ==============================================================================

DROP TABLE IF EXISTS ecommerce_orders;

CREATE TABLE ecommerce_orders (
    order_id VARCHAR(30) PRIMARY KEY,
    order_date DATE NOT NULL,
    order_month VARCHAR(10) NOT NULL,
    order_month_name VARCHAR(20) NOT NULL,
    customer_id VARCHAR(20) NOT NULL,
    customer_name VARCHAR(100) NOT NULL,
    customer_state VARCHAR(50) NOT NULL,
    customer_city VARCHAR(50) NOT NULL,
    category VARCHAR(50) NOT NULL,
    product_name VARCHAR(150) NOT NULL,
    unit_price DECIMAL(10, 2) NOT NULL CHECK (unit_price > 0),
    quantity INT NOT NULL CHECK (quantity > 0),
    gross_amount DECIMAL(10, 2) NOT NULL,
    discount_pct INT NOT NULL CHECK (discount_pct >= 0 AND discount_pct <= 100),
    net_revenue DECIMAL(10, 2) NOT NULL CHECK (net_revenue >= 0),
    payment_method VARCHAR(30) NOT NULL,
    order_status VARCHAR(20) NOT NULL,
    courier_partner VARCHAR(50) NOT NULL,
    delivery_date VARCHAR(20) NOT NULL,
    delivery_time_days INT NOT NULL,
    delivery_status VARCHAR(20) NOT NULL,
    customer_rating INT CHECK (customer_rating BETWEEN 0 AND 5)
);

-- Performance Indexes for fast aggregations and dashboard queries
CREATE INDEX idx_orders_date ON ecommerce_orders (order_date);
CREATE INDEX idx_orders_month ON ecommerce_orders (order_month);
CREATE INDEX idx_orders_category ON ecommerce_orders (category);
CREATE INDEX idx_orders_state ON ecommerce_orders (customer_state);
CREATE INDEX idx_orders_status ON ecommerce_orders (order_status);
CREATE INDEX idx_orders_delivery_status ON ecommerce_orders (delivery_status);
