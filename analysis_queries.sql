-- ===================================================
-- E-COMMERCE DATA ANALYSIS QUERIES
-- ===================================================
-- These queries are designed for real-world business analysis
-- Each query joins multiple tables to provide meaningful insights
-- ===================================================

-- Query 1: Sales Performance by Product Category
-- Purpose: Analyze which product categories generate the most revenue
-- Business Use: Helps identify top-performing categories for inventory planning and marketing focus
-- Tables Joined: products, order_items, orders
SELECT 
    p.category,
    COUNT(DISTINCT oi.order_id) AS total_orders,
    SUM(oi.quantity) AS total_units_sold,
    SUM(oi.total_price) AS total_revenue,
    AVG(oi.unit_price) AS avg_product_price,
    ROUND(SUM(oi.total_price) * 100.0 / (SELECT SUM(total_price) FROM order_items), 2) AS revenue_percentage
FROM 
    products p
    INNER JOIN order_items oi ON p.product_id = oi.product_id
    INNER JOIN orders o ON oi.order_id = o.order_id
WHERE 
    o.status NOT IN ('Cancelled', 'Returned')
GROUP BY 
    p.category
ORDER BY 
    total_revenue DESC;

-- Query 2: Top Customers by Total Spending (Customer Lifetime Value)
-- Purpose: Identify high-value customers for loyalty programs and personalized marketing
-- Business Use: Customer segmentation, VIP customer identification, retention strategies
-- Tables Joined: customers, orders, order_items
SELECT 
    c.customer_id,
    c.first_name || ' ' || c.last_name AS customer_name,
    c.city,
    c.state,
    COUNT(DISTINCT o.order_id) AS total_orders,
    SUM(oi.total_price) AS total_spent,
    AVG(oi.total_price) AS avg_order_value,
    MIN(o.order_date) AS first_order_date,
    MAX(o.order_date) AS last_order_date
FROM 
    customers c
    INNER JOIN orders o ON c.customer_id = o.customer_id
    INNER JOIN order_items oi ON o.order_id = oi.order_id
WHERE 
    o.status NOT IN ('Cancelled', 'Returned')
GROUP BY 
    c.customer_id, c.first_name, c.last_name, c.city, c.state
ORDER BY 
    total_spent DESC
LIMIT 20;

-- Query 3: Order Status Analysis with Payment Status
-- Purpose: Analyze order fulfillment and payment success rates
-- Business Use: Identify bottlenecks in order processing, payment issues, and operational efficiency
-- Tables Joined: orders, payments
SELECT 
    o.status AS order_status,
    p.status AS payment_status,
    COUNT(DISTINCT o.order_id) AS order_count,
    SUM(p.amount) AS total_amount,
    ROUND(AVG(p.amount), 2) AS avg_order_amount,
    ROUND(COUNT(DISTINCT o.order_id) * 100.0 / (SELECT COUNT(*) FROM orders), 2) AS percentage_of_orders
FROM 
    orders o
    LEFT JOIN payments p ON o.order_id = p.order_id
GROUP BY 
    o.status, p.status
ORDER BY 
    order_status, payment_status;

-- Query 4: Monthly Sales Trends and Growth
-- Purpose: Track sales performance over time to identify trends and seasonal patterns
-- Business Use: Business planning, inventory forecasting, marketing campaign timing
-- Tables Joined: orders, order_items
SELECT 
    strftime('%Y-%m', o.order_date) AS month,
    COUNT(DISTINCT o.order_id) AS total_orders,
    COUNT(DISTINCT o.customer_id) AS unique_customers,
    SUM(oi.quantity) AS total_items_sold,
    SUM(oi.total_price) AS total_revenue,
    ROUND(AVG(oi.total_price), 2) AS avg_order_value,
    COUNT(DISTINCT oi.product_id) AS unique_products_sold
FROM 
    orders o
    INNER JOIN order_items oi ON o.order_id = oi.order_id
WHERE 
    o.status NOT IN ('Cancelled', 'Returned')
GROUP BY 
    strftime('%Y-%m', o.order_date)
ORDER BY 
    month;

-- Query 5: Low Stock Products with High Demand (Inventory Alert)
-- Purpose: Identify products that are running low on stock but have high sales demand
-- Business Use: Inventory management, reorder alerts, preventing stockouts
-- Tables Joined: products, order_items, orders
SELECT 
    p.product_id,
    p.product_name,
    p.category,
    p.stock_quantity AS current_stock,
    SUM(oi.quantity) AS total_units_sold,
    COUNT(DISTINCT oi.order_id) AS times_ordered,
    p.price AS unit_price,
    SUM(oi.total_price) AS total_revenue_generated,
    CASE 
        WHEN p.stock_quantity = 0 THEN 'OUT OF STOCK'
        WHEN p.stock_quantity <= 5 THEN 'CRITICAL'
        WHEN p.stock_quantity <= 10 THEN 'LOW'
        ELSE 'OK'
    END AS stock_status
FROM 
    products p
    INNER JOIN order_items oi ON p.product_id = oi.product_id
    INNER JOIN orders o ON oi.order_id = o.order_id
WHERE 
    o.status NOT IN ('Cancelled', 'Returned')
    AND p.stock_quantity <= 10
GROUP BY 
    p.product_id, p.product_name, p.category, p.stock_quantity, p.price
HAVING 
    SUM(oi.quantity) >= 5  -- Only show products with significant demand
ORDER BY 
    p.stock_quantity ASC, total_units_sold DESC;

