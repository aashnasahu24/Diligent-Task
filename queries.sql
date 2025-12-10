-- 1. Total revenue by customer
SELECT
  c.customer_id,
  c.name,
  SUM(oi.quantity * oi.unit_price) AS total_revenue
FROM customers c
JOIN orders o ON o.customer_id = c.customer_id
JOIN order_items oi ON oi.order_id = o.order_id
GROUP BY c.customer_id, c.name
ORDER BY total_revenue DESC;

-- 2. Top 5 products by sales amount
SELECT
  p.product_id,
  p.name,
  SUM(oi.quantity) AS total_quantity_sold,
  SUM(oi.quantity * oi.unit_price) AS total_sales_amount
FROM products p
JOIN order_items oi ON oi.product_id = p.product_id
GROUP BY p.product_id, p.name
ORDER BY total_sales_amount DESC
LIMIT 5;

-- 3. Orders with customer name and payment amount
SELECT
  o.order_id,
  c.name AS customer_name,
  o.order_date,
  pay.amount AS payment_amount,
  pay.payment_method
FROM orders o
JOIN customers c ON c.customer_id = o.customer_id
JOIN payments pay ON pay.order_id = o.order_id
ORDER BY o.order_id;

-- 4. Revenue by product category
SELECT
  p.category,
  SUM(oi.quantity * oi.unit_price) AS total_revenue
FROM products p
JOIN order_items oi ON oi.product_id = p.product_id
GROUP BY p.category
ORDER BY total_revenue DESC;

