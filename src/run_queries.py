"""
Run example SQL joins against ecommerce.db and print sample results.

Reads queries from the companion queries.sql file and executes them in order.
Outputs column headers and the first few rows for a quick sanity check.
"""

from __future__ import annotations

import sqlite3
from pathlib import Path
from typing import Iterable, List, Sequence


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DB_PATH = PROJECT_ROOT / "ecommerce.db"
QUERIES_FILE = PROJECT_ROOT / "queries.sql"

# Titles aligned with the queries in queries.sql (in order).
QUERY_TITLES = [
    "Total revenue by customer",
    "Top 5 products by sales amount",
    "Orders with customer name and payment amount",
    "Revenue by product category",
]


def load_queries(sql_path: Path) -> List[str]:
    """
    Load queries from the .sql file, splitting on ';'.
    Keeps order consistent with QUERY_TITLES.
    """
    content = sql_path.read_text(encoding="utf-8")
    statements = [stmt.strip() for stmt in content.split(";") if stmt.strip()]
    return statements


def print_rows(headers: Sequence[str], rows: Iterable[Sequence[object]], limit: int = 10) -> None:
    rows_list = list(rows)
    print(" | ".join(headers))
    for row in rows_list[:limit]:
        print(" | ".join(str(val) for val in row))
    if len(rows_list) == 0:
        print("(no rows)")
    elif len(rows_list) > limit:
        print(f"... ({len(rows_list) - limit} more rows)")


def run_queries() -> None:
    if not DB_PATH.exists():
        raise FileNotFoundError(f"Database not found at {DB_PATH}. Run generate_data.py and load_to_sqlite.py first.")
    if not QUERIES_FILE.exists():
        raise FileNotFoundError(f"queries.sql not found at {QUERIES_FILE}")

    queries = load_queries(QUERIES_FILE)
    if len(queries) != len(QUERY_TITLES):
        raise ValueError("Mismatch between query titles and statements count.")

    with sqlite3.connect(DB_PATH) as conn:
        for title, sql in zip(QUERY_TITLES, queries):
            print(f"\n== {title} ==")
            cur = conn.execute(sql)
            headers = [desc[0] for desc in cur.description]
            rows = cur.fetchall()
            print_rows(headers, rows, limit=10)


if __name__ == "__main__":
    run_queries()
    print("\nDone running queries.")

