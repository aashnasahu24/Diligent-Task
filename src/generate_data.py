"""
Synthetic e-commerce data generator.

Creates five CSVs in the ../data directory:
- customers.csv
- products.csv
- orders.csv
- order_items.csv
- payments.csv

Uses only the Python standard library plus the optional Faker dependency
for more realistic names and text.
"""

from __future__ import annotations

import csv
import random
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path
from typing import Dict, Iterable, List

try:
    from faker import Faker
except ImportError:  # pragma: no cover - guidance for missing dependency
    Faker = None  # type: ignore


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"


def _get_faker() -> Faker:
    """
    Returns a seeded Faker instance if available; otherwise raises with guidance.
    """
    if Faker is None:
        raise ImportError(
            "Faker is required. Install with `pip install faker` and re-run."
        )
    fake = Faker()
    seed = 42
    Faker.seed(seed)
    fake.seed_instance(seed)
    random.seed(seed)
    return fake


def _write_csv(path: Path, rows: Iterable[Dict[str, object]], headers: List[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        writer.writeheader()
        writer.writerows(rows)


def _random_date(start: date, end: date) -> date:
    """Return a random date between start and end inclusive."""
    delta_days = (end - start).days
    return start + timedelta(days=random.randint(0, delta_days))


def generate_customers(fake: Faker, count: int = 100) -> List[Dict[str, object]]:
    today = date.today()
    start = today - timedelta(days=365 * 3)
    customers: List[Dict[str, object]] = []
    for customer_id in range(1, count + 1):
        signup = _random_date(start, today)
        customers.append(
            {
                "customer_id": customer_id,
                "name": fake.name(),
                "email": fake.unique.email(),
                "signup_date": signup.isoformat(),
            }
        )
    return customers


def generate_products(fake: Faker, count: int = 50) -> List[Dict[str, object]]:
    categories = [
        "Electronics",
        "Home & Kitchen",
        "Fashion",
        "Sports",
        "Books",
        "Beauty",
        "Grocery",
    ]
    products: List[Dict[str, object]] = []
    for product_id in range(1, count + 1):
        products.append(
            {
                "product_id": product_id,
                "name": fake.catch_phrase(),
                "category": random.choice(categories),
                "price": round(random.uniform(5, 200), 2),
            }
        )
    return products


def generate_orders(
    fake: Faker, customers: List[Dict[str, object]], count: int = 200
) -> List[Dict[str, object]]:
    statuses = ["pending", "processing", "shipped", "delivered", "cancelled"]
    today = date.today()
    orders: List[Dict[str, object]] = []
    for order_id in range(1, count + 1):
        customer = random.choice(customers)
        signup = date.fromisoformat(customer["signup_date"])  # type: ignore[arg-type]
        order_date = _random_date(signup, today)
        orders.append(
            {
                "order_id": order_id,
                "customer_id": customer["customer_id"],
                "order_date": order_date.isoformat(),
                "status": random.choice(statuses),
            }
        )
    return orders


def generate_order_items(
    orders: List[Dict[str, object]], products: List[Dict[str, object]]
) -> List[Dict[str, object]]:
    product_lookup = {p["product_id"]: p for p in products}
    order_items: List[Dict[str, object]] = []
    order_item_id = 1
    for order in orders:
        items_in_order = random.randint(1, 5)
        for _ in range(items_in_order):
            product = random.choice(products)
            quantity = random.randint(1, 3)
            unit_price = float(product["price"])
            order_items.append(
                {
                    "order_item_id": order_item_id,
                    "order_id": order["order_id"],
                    "product_id": product["product_id"],
                    "quantity": quantity,
                    "unit_price": unit_price,
                }
            )
            order_item_id += 1
    return order_items


def generate_payments(
    orders: List[Dict[str, object]], order_items: List[Dict[str, object]]
) -> List[Dict[str, object]]:
    payment_methods = ["card", "upi", "cod", "net_banking", "wallet"]
    totals: Dict[int, float] = defaultdict(float)
    for item in order_items:
        totals[item["order_id"]] += item["quantity"] * item["unit_price"]  # type: ignore[operator]

    payments: List[Dict[str, object]] = []
    for payment_id, order in enumerate(orders, start=1):
        order_total = round(totals[order["order_id"]], 2)
        order_date = date.fromisoformat(order["order_date"])  # type: ignore[arg-type]
        payment_date = order_date + timedelta(days=random.randint(0, 5))
        payments.append(
            {
                "payment_id": payment_id,
                "order_id": order["order_id"],
                "payment_date": payment_date.isoformat(),
                "amount": order_total,
                "payment_method": random.choice(payment_methods),
            }
        )
    return payments


def generate_all_data() -> None:
    fake = _get_faker()

    customers = generate_customers(fake)
    products = generate_products(fake)
    orders = generate_orders(fake, customers)
    order_items = generate_order_items(orders, products)
    payments = generate_payments(orders, order_items)

    _write_csv(DATA_DIR / "customers.csv", customers, ["customer_id", "name", "email", "signup_date"])
    _write_csv(DATA_DIR / "products.csv", products, ["product_id", "name", "category", "price"])
    _write_csv(DATA_DIR / "orders.csv", orders, ["order_id", "customer_id", "order_date", "status"])
    _write_csv(
        DATA_DIR / "order_items.csv",
        order_items,
        ["order_item_id", "order_id", "product_id", "quantity", "unit_price"],
    )
    _write_csv(
        DATA_DIR / "payments.csv",
        payments,
        ["payment_id", "order_id", "payment_date", "amount", "payment_method"],
    )


if __name__ == "__main__":
    generate_all_data()

