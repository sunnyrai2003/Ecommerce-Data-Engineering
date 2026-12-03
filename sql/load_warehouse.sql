INSERT INTO dim_customer
(customer_id, customer_name, email, city)
SELECT
    customer_id,
    name,
    email,
    city
FROM customers
ON CONFLICT (customer_id) DO NOTHING;

INSERT INTO dim_product
(product_id, product_name, category, price)
SELECT
    product_id,
    product_name,
    category,
    price
FROM products
ON CONFLICT (product_id) DO NOTHING;

INSERT INTO dim_date
(full_date, year, month, month_name, day)
SELECT DISTINCT
    order_date,
    EXTRACT(YEAR FROM order_date),
    EXTRACT(MONTH FROM order_date),
    TO_CHAR(order_date, 'Month'),
    EXTRACT(DAY FROM order_date)
FROM orders
ON CONFLICT (full_date) DO NOTHING;

INSERT INTO fact_sales
(
    order_id,
    customer_key,
    product_key,
    date_key,
    quantity,
    price,
    sales_amount
)
SELECT
    o.order_id,
    c.customer_key,
    p.product_key,
    d.date_key,
    o.quantity,
    o.price,
    o.sales_amount
FROM orders o
JOIN dim_customer c
    ON o.customer_id = c.customer_id
JOIN dim_product p
    ON o.product_id = p.product_id
JOIN dim_date d
    ON o.order_date = d.full_date
ON CONFLICT (order_id) DO NOTHING;
