-- Feature & inventory SQL queries

-- Query 1: Get sales data with product information
SELECT 
    s.sale_id,
    s.sale_date,
    p.product_name,
    p.category,
    s.quantity_sold,
    s.total_revenue
FROM sales s
JOIN products p ON s.product_id = p.product_id
ORDER BY s.sale_date DESC;

-- Query 2: Calculate daily sales by category
SELECT 
    s.sale_date,
    p.category,
    SUM(s.quantity_sold) as total_quantity,
    SUM(s.total_revenue) as total_revenue
FROM sales s
JOIN products p ON s.product_id = p.product_id
GROUP BY s.sale_date, p.category
ORDER BY s.sale_date DESC;

-- Query 3: Get current inventory levels
SELECT 
    i.product_id,
    p.product_name,
    i.stock_level,
    i.reorder_point,
    CASE 
        WHEN i.stock_level <= i.reorder_point THEN 'REORDER NEEDED'
        ELSE 'OK'
    END as status
FROM inventory i
JOIN products p ON i.product_id = p.product_id
WHERE i.date = (SELECT MAX(date) FROM inventory WHERE product_id = i.product_id)
ORDER BY i.stock_level ASC;

-- Query 4: Calculate moving averages for demand forecasting
SELECT 
    product_id,
    sale_date,
    quantity_sold,
    AVG(quantity_sold) OVER (
        PARTITION BY product_id 
        ORDER BY sale_date 
        ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
    ) as moving_avg_7d,
    AVG(quantity_sold) OVER (
        PARTITION BY product_id 
        ORDER BY sale_date 
        ROWS BETWEEN 29 PRECEDING AND CURRENT ROW
    ) as moving_avg_30d
FROM sales
ORDER BY product_id, sale_date;

-- Query 5: Get products that need reordering
SELECT 
    p.product_id,
    p.product_name,
    p.category,
    i.stock_level,
    i.reorder_point,
    (i.reorder_point - i.stock_level) as units_to_order
FROM inventory i
JOIN products p ON i.product_id = p.product_id
WHERE i.date = (SELECT MAX(date) FROM inventory WHERE product_id = i.product_id)
    AND i.stock_level <= i.reorder_point;


