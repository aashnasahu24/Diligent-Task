Prompt 2 – Load CSVs into SQLite

Now create another Python script src/load_to_sqlite.py that reads the CSV files generated in the data/ folder and loads them into a SQLite database.

Requirements:

- Use the built-in sqlite3 module and csv or pandas (your choice; if you choose pandas, also give me the install command).
- Database file name: ecommerce.db in the project root.

Create tables with the following schemas:

customers
- customer_id INTEGER PRIMARY KEY
- name TEXT
- email TEXT
- signup_date TEXT

products
- product_id INTEGER PRIMARY KEY
- name TEXT
- category TEXT
- price REAL

orders
- order_id INTEGER PRIMARY KEY
- customer_id INTEGER
- order_date TEXT
- status TEXT

order_items
- order_item_id INTEGER PRIMARY KEY
- order_id INTEGER
- product_id INTEGER
- quantity INTEGER
- unit_price REAL

payments
- payment_id INTEGER PRIMARY KEY
- order_id INTEGER
- payment_date TEXT
- amount REAL
- payment_method TEXT

The script should:
- connect to ecommerce.db
- drop tables if they already exist (to make the script re-runnable)
- create the tables with the schemas above
- load data from each CSV into the corresponding table

Add a if __name__ == "__main__": block that:
- calls a function to create tables and load all CSVs into the DB
- prints a short message when finished.

Please generate the full content of src/load_to_sqlite.py and make sure it works directly with the CSV format created by generate_data.py.
