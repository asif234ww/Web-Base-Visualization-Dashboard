"""
database.py
Sets up the SQLite database and seeds it with realistic sample e-commerce
sales data. Run this once before starting the Flask app:

    python database.py
"""
import sqlite3
import random
from datetime import date, timedelta

DB_PATH = "dashboard.db"

CATEGORIES = ["Electronics", "Apparel", "Home & Kitchen", "Sports", "Books", "Beauty"]
REGIONS = ["North", "South", "East", "West", "Central"]
PRODUCTS = {
    "Electronics": ["Wireless Earbuds", "Smartwatch", "Bluetooth Speaker", "Power Bank", "Laptop Stand"],
    "Apparel": ["Cotton T-Shirt", "Denim Jacket", "Running Shoes", "Hoodie", "Formal Shirt"],
    "Home & Kitchen": ["Air Fryer", "Non-stick Pan Set", "Coffee Maker", "LED Lamp", "Storage Boxes"],
    "Sports": ["Yoga Mat", "Dumbbell Set", "Cricket Bat", "Football", "Resistance Bands"],
    "Books": ["Fiction Novel", "Self-Help Guide", "Cookbook", "Biography", "Tech Manual"],
    "Beauty": ["Face Serum", "Sunscreen", "Lip Balm Set", "Hair Oil", "Face Wash"],
}


def create_schema(conn):
    conn.executescript(
        """
        DROP TABLE IF EXISTS sales;
        CREATE TABLE sales (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_date TEXT NOT NULL,
            category TEXT NOT NULL,
            product TEXT NOT NULL,
            region TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            unit_price REAL NOT NULL,
            revenue REAL NOT NULL
        );

        CREATE INDEX idx_sales_date ON sales(order_date);
        CREATE INDEX idx_sales_category ON sales(category);
        CREATE INDEX idx_sales_region ON sales(region);
        """
    )


def seed_data(conn, num_rows=3000):
    random.seed(42)
    start_date = date(2024, 1, 1)
    end_date = date(2025, 12, 31)
    span_days = (end_date - start_date).days

    rows = []
    for _ in range(num_rows):
        order_date = start_date + timedelta(days=random.randint(0, span_days))
        category = random.choice(CATEGORIES)
        product = random.choice(PRODUCTS[category])
        region = random.choices(REGIONS, weights=[25, 20, 18, 22, 15])[0]
        quantity = random.randint(1, 6)

        base_price = {
            "Electronics": (800, 4000), "Apparel": (300, 2500),
            "Home & Kitchen": (400, 3500), "Sports": (200, 2000),
            "Books": (150, 900), "Beauty": (120, 1200),
        }[category]
        unit_price = round(random.uniform(*base_price), 2)

        # Seasonal boost: Oct-Dec sales bump (festive season)
        month_boost = 1.4 if order_date.month in (10, 11, 12) else 1.0
        quantity = max(1, round(quantity * month_boost))
        revenue = round(unit_price * quantity, 2)

        rows.append((order_date.isoformat(), category, product, region, quantity, unit_price, revenue))

    conn.executemany(
        "INSERT INTO sales (order_date, category, product, region, quantity, unit_price, revenue) "
        "VALUES (?, ?, ?, ?, ?, ?, ?)",
        rows,
    )
    conn.commit()


def main():
    conn = sqlite3.connect(DB_PATH)
    create_schema(conn)
    seed_data(conn)
    count = conn.execute("SELECT COUNT(*) FROM sales").fetchone()[0]
    print(f"Database created at {DB_PATH} with {count} sample sales records.")
    conn.close()


if __name__ == "__main__":
    main()
