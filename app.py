"""
app.py
Flask web application that connects to a SQLite database and exposes
REST API endpoints consumed by an interactive dashboard frontend.

Run with:
    python database.py   # one-time setup, creates dashboard.db
    python app.py         # starts the server on http://127.0.0.1:5000
"""
import sqlite3
from flask import Flask, jsonify, render_template, g

DB_PATH = "dashboard.db"

app = Flask(__name__)


def get_db():
    """Open a new database connection per request, reused via Flask's g object."""
    if "db" not in g:
        g.db = sqlite3.connect(DB_PATH)
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(exception=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


# ---------- Frontend route ----------
@app.route("/")
def index():
    return render_template("index.html")


# ---------- REST API routes ----------

@app.route("/api/summary")
def api_summary():
    """High-level KPIs: total revenue, total orders, avg order value, units sold."""
    db = get_db()
    row = db.execute(
        """
        SELECT
            ROUND(SUM(revenue), 2)            AS total_revenue,
            COUNT(*)                          AS total_orders,
            ROUND(AVG(revenue), 2)            AS avg_order_value,
            SUM(quantity)                     AS total_units
        FROM sales
        """
    ).fetchone()
    return jsonify(dict(row))


@app.route("/api/sales-by-category")
def api_sales_by_category():
    db = get_db()
    rows = db.execute(
        """
        SELECT category, ROUND(SUM(revenue), 2) AS revenue, SUM(quantity) AS units
        FROM sales
        GROUP BY category
        ORDER BY revenue DESC
        """
    ).fetchall()
    return jsonify([dict(r) for r in rows])


@app.route("/api/sales-by-region")
def api_sales_by_region():
    db = get_db()
    rows = db.execute(
        """
        SELECT region, ROUND(SUM(revenue), 2) AS revenue
        FROM sales
        GROUP BY region
        ORDER BY revenue DESC
        """
    ).fetchall()
    return jsonify([dict(r) for r in rows])


@app.route("/api/sales-trend")
def api_sales_trend():
    """Monthly revenue trend for the line chart."""
    db = get_db()
    rows = db.execute(
        """
        SELECT strftime('%Y-%m', order_date) AS month, ROUND(SUM(revenue), 2) AS revenue
        FROM sales
        GROUP BY month
        ORDER BY month ASC
        """
    ).fetchall()
    return jsonify([dict(r) for r in rows])


@app.route("/api/top-products")
def api_top_products():
    db = get_db()
    rows = db.execute(
        """
        SELECT product, category, ROUND(SUM(revenue), 2) AS revenue, SUM(quantity) AS units
        FROM sales
        GROUP BY product
        ORDER BY revenue DESC
        LIMIT 5
        """
    ).fetchall()
    return jsonify([dict(r) for r in rows])


if __name__ == "__main__":
    app.run(debug=True)
