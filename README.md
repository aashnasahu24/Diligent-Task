# Synthetic E-Commerce Data, SQLite Ingestion & SQL Queries

Generate synthetic e-commerce CSV data, load it into SQLite, and run join-heavy example queries. Built with Python 3 + Faker (for realistic data).

---

## 📁 Project Structure

```
Task/
├── data/                  # Generated CSV outputs
│   ├── customers.csv
│   ├── products.csv
│   ├── orders.csv
│   ├── order_items.csv
│   └── payments.csv
├── src/
│   ├── generate_data.py   # Generate synthetic CSVs
│   ├── load_to_sqlite.py  # Load CSVs into SQLite (ecommerce.db)
│   └── run_queries.py     # Run example JOIN queries and print results
├── ecommerce.db           # SQLite database (created after loading)
├── queries.sql            # Example JOIN queries
├── prompt1.md             # Prompt used to generate synthetic data
├── prompt2.md             # Prompt used to ingest CSVs into SQLite
└── prompt3.md             # Prompt used to generate SQL JOIN queries
```

---

## 🚀 Quickstart
From the repository root (`Task/`):

1) Install dependency (Faker for realistic names/products):  
`pip install faker`

2) Generate synthetic CSV data into `data/`:  
`python src/generate_data.py`

3) Load CSVs into SQLite (`ecommerce.db` in project root):  
`python src/load_to_sqlite.py`

4) Run example JOIN queries (reads `queries.sql` and prints results):  
`python src/run_queries.py`

---

## 🧩 What Each Script Does

- `src/generate_data.py`  
  Creates five linked CSVs (customers, products, orders, order_items, payments) with seeded randomness for repeatability.

- `src/load_to_sqlite.py`  
  Drops/recreates tables and bulk-loads the CSVs into `ecommerce.db` using the same schemas defined in the assignment.

- `queries.sql`  
  Contains four example join queries: revenue by customer, top 5 products by sales, orders with customer + payment, revenue by category.

- `src/run_queries.py`  
  Executes the queries in `queries.sql` via `sqlite3`, printing headers and the first 10 rows for each query.

---

## ✔️ Contents

- Python scripts for generation, loading, and querying  
- Generated synthetic data (CSV)  
- SQLite database (after loading)  
- Example SQL queries  
- Prompt files for transparency  
- This documentation  

---
