Prompt 1 – Generate synthetic ecommerce data

I am doing a timed coding exercise. I need you to create a small Python project structure and a script that generates synthetic e-commerce data.

Tech choices:
- Use Python 3, standard library + the faker library if needed.
- Avoid very complex code; keep it clear and well-commented.

Project structure:
- Create a folder src/ and inside it a file generate_data.py.
- Create a folder data/ where the generated CSV files will be saved.

Data model:
Generate 5 CSV files inside data/:

1. customers.csv
   - columns: customer_id (int), name, email, signup_date (YYYY-MM-DD).
   - generate ~100 customers.

2. products.csv
   - columns: product_id (int), name, category, price (float).
   - generate ~50 products.

3. orders.csv
   - columns: order_id (int), customer_id (FK to customers), order_date, status.
   - generate ~200 orders, each linked to a valid customer.

4. order_items.csv
   - columns: order_item_id (int), order_id (FK to orders), product_id (FK to products), quantity (int), unit_price (float).
   - generate 1–5 items per order, using existing product IDs.

5. payments.csv
   - columns: payment_id (int), order_id (FK to orders), payment_date, amount, payment_method (e.g., card, upi, cod).
   - one payment per order, amount = sum of order_items for that order.

Requirements:
The script generate_data.py should:
- create the data/ directory if it doesn’t exist.
- generate deterministic or random but plausible values.
- write the 5 CSV files with headers.

At the bottom of the script, include a if __name__ == "__main__": block that calls a function to generate all the data.

Please write the full content of src/generate_data.py and any instructions I need to run it (like pip install faker).
