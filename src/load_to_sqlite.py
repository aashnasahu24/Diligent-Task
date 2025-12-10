"""
Load generated CSVs into a SQLite database (ecommerce.db).

The script:
- Drops existing tables (for repeatable runs).
- Creates tables with the expected schema.
- Loads CSV data from ../data produced by generate_data.py.

Uses only the Python standard library (csv, sqlite3, pathlib).
"""

from __future__ import annotations

import csv
import sqlite3
from pathlib import Path
from typing import Callable, Dict, Iterable, List, Sequence


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
DB_PATH = PROJECT_ROOT / "ecommerce.db"


TABLE_SCHEMAS = {
    "customers": """
        CREATE TABLE customers (
            customer_id INTEGER PRIMARY KEY,
            name TEXT,
            email TEXT,
            signup_date TEXT
        );
    """,
    "products": """
        CREATE TABLE products (
            product_id INTEGER PRIMARY KEY,
            name TEXT,
            category TEXT,
            price REAL
        );
    """,
    "orders": """
        CREATE TABLE orders (
            order_id INTEGER PRIMARY KEY,
            customer_id INTEGER,
            order_date TEXT,
            status TEXT
        );
    """,
    "order_items": """
        CREATE TABLE order_items (
            order_item_id INTEGER PRIMARY KEY,
            order_id INTEGER,
            product_id INTEGER,
            quantity INTEGER,
            unit_price REAL
        );
    """,
    "payments": """
        CREATE TABLE payments (
            payment_id INTEGER PRIMARY KEY,
            order_id INTEGER,
            payment_date TEXT,
            amount REAL,
            payment_method TEXT
        );
    """,
}


TABLE_LOAD_CONFIG = {
    "customers": {
        "csv": DATA_DIR / "customers.csv",
        "columns": ["customer_id", "name", "email", "signup_date"],
        "converters": {"customer_id": int},
    },
    "products": {
        "csv": DATA_DIR / "products.csv",
        "columns": ["product_id", "name", "category", "price"],
        "converters": {"product_id": int, "price": float},
    },
    "orders": {
        "csv": DATA_DIR / "orders.csv",
        "columns": ["order_id", "customer_id", "order_date", "status"],
        "converters": {"order_id": int, "customer_id": int},
    },
    "order_items": {
        "csv": DATA_DIR / "order_items.csv",
        "columns": ["order_item_id", "order_id", "product_id", "quantity", "unit_price"],
        "converters": {
            "order_item_id": int,
            "order_id": int,
            "product_id": int,
            "quantity": int,
            "unit_price": float,
        },
    },
    "payments": {
        "csv": DATA_DIR / "payments.csv",
        "columns": ["payment_id", "order_id", "payment_date", "amount", "payment_method"],
        "converters": {"payment_id": int, "order_id": int, "amount": float},
    },
}


def drop_tables(conn: sqlite3.Connection, tables: Iterable[str]) -> None:
    for table in tables:
        conn.execute(f"DROP TABLE IF EXISTS {table};")


def create_tables(conn: sqlite3.Connection) -> None:
    for ddl in TABLE_SCHEMAS.values():
        conn.execute(ddl)


def _load_csv_rows(
    csv_path: Path,
    columns: Sequence[str],
    converters: Dict[str, Callable[[str], object]],
) -> List[Sequence[object]]:
    rows: List[Sequence[object]] = []
    with csv_path.open("r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for raw in reader:
            row: List[object] = []
            for col in columns:
                raw_val = raw[col]
                converter = converters.get(col, lambda x: x)
                row.append(converter(raw_val))
            rows.append(tuple(row))
    return rows


def load_table(conn: sqlite3.Connection, table: str) -> None:
    config = TABLE_LOAD_CONFIG[table]
    csv_path: Path = config["csv"]
    columns: List[str] = config["columns"]  # type: ignore[assignment]
    converters: Dict[str, Callable[[str], object]] = config["converters"]  # type: ignore[assignment]

    if not csv_path.exists():
        raise FileNotFoundError(f"CSV not found for table '{table}': {csv_path}")

    rows = _load_csv_rows(csv_path, columns, converters)
    placeholders = ",".join(["?"] * len(columns))
    conn.executemany(
        f"INSERT INTO {table} ({', '.join(columns)}) VALUES ({placeholders});", rows
    )


def load_all() -> None:
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("PRAGMA foreign_keys = OFF;")
        drop_tables(conn, tables=["payments", "order_items", "orders", "products", "customers"])
        create_tables(conn)
        # Load in dependency order
        for table in ["customers", "products", "orders", "order_items", "payments"]:
            load_table(conn, table)
        conn.commit()


if __name__ == "__main__":
    load_all()
    print(f"Data loaded into {DB_PATH}")

