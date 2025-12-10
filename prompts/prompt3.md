Prompt 3 – SQL queries with JOINs

Now I need to demonstrate SQL queries that join multiple tables in the ecommerce.db SQLite database.

Create:

- A file queries.sql that contains several example queries.
- A Python script src/run_queries.py that connects to ecommerce.db, runs those queries, and prints results to the console in a readable way.

Queries to include in queries.sql:

1. Total revenue by customer
   - For each customer, show: customer_id, name, and total_revenue (sum of quantity * unit_price from order_items).
   - Use joins: customers → orders → order_items.

2. Top 5 products by sales amount
   - Show product_id, name, total_quantity_sold, and total_sales_amount.
   - Join products and order_items.

3. Orders with customer name and payment amount
   - For each order, show: order_id, customer_name, order_date, payment_amount, payment_method.
   - Join orders, customers, and payments.

4. Revenue by product category
   - Show category and total_revenue using products + order_items.

run_queries.py requirements:

- Use sqlite3 to connect to ecommerce.db.
- For simplicity, you can either:
  - read query strings from queries.sql (split by `;`), or
  - duplicate the SQL inside Python as multi-line strings.
- Execute each query and print:
  - a title for the query
  - column names
  - first ~10 rows of results.
- Make the code straightforward and easy to understand.
