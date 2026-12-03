-- 1. Total Sales
SELECT
    SUM(sales_amount) AS total_sales
FROM orders;


-- 2. Total Orders
SELECT
    COUNT(*) AS total_orders
FROM orders;


-- 3. Total Quantity Sold
SELECT
    SUM(quantity) AS total_quantity
FROM orders;


-- 4. Top Selling Products
SELECT
    p.product_name,
    SUM(o.quantity) AS total_quantity,
    SUM(o.sales_amount) AS total_sales
FROM orders o
JOIN products p
    ON o.product_id = p.product_id
GROUP BY p.product_name
ORDER BY total_sales DESC;


-- 5. Sales by City
SELECT
    c.city,
    SUM(o.sales_amount) AS total_sales
FROM orders o
JOIN customers c
    ON o.customer_id = c.customer_id
GROUP BY c.city
ORDER BY total_sales DESC;


-- 6. Sales by Category
SELECT
    p.category,
    SUM(o.sales_amount) AS total_sales
FROM orders o
JOIN products p
    ON o.product_id = p.product_id
GROUP BY p.category
ORDER BY total_sales DESC;


-- 7. Daily Sales
SELECT
    order_date,
    SUM(sales_amount) AS daily_sales
FROM orders
GROUP BY order_date
ORDER BY order_date;
