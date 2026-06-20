# Sales Intelligence Dashboard

A web-based data visualization dashboard built with **Python, Flask, SQL, and a REST API**. The backend reads from a SQLite database and exposes JSON endpoints; the frontend consumes those endpoints to render live, interactive charts — no page reloads, no hardcoded numbers.

![Stack](https://img.shields.io/badge/Python-3.x-blue) ![Stack](https://img.shields.io/badge/Flask-3.1-black) ![Stack](https://img.shields.io/badge/SQLite-DB-lightgrey) ![Stack](https://img.shields.io/badge/Chart.js-charts-orange)

## Features

- **REST API** built with Flask — 5 endpoints serving aggregated sales data as JSON
- **SQL layer** — SQLite database with indexed queries (`GROUP BY`, `strftime` date bucketing, aggregate functions)
- **Interactive frontend** — Chart.js line, bar, and doughnut charts, all populated via `fetch()` calls to the API at runtime
- **Realistic sample dataset** — 3,000 generated e-commerce orders across 6 categories, 5 regions, and 2 years, with seasonal sales patterns baked in

## Project Structure

```
project1-dashboard/
├── app.py                 # Flask app + REST API routes
├── database.py             # Creates & seeds the SQLite database
├── requirements.txt
├── templates/
│   └── index.html          # Dashboard UI
├── static/
│   ├── css/style.css
│   └── js/dashboard.js     # Fetches API data, renders charts
└── dashboard.db             # Generated on first run (not committed)
```

## How to Run

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Create and seed the database (one-time)
python database.py

# 3. Start the Flask server
python app.py

# 4. Open in your browser
http://127.0.0.1:5000
```

## REST API Reference

| Endpoint | Method | Returns |
|---|---|---|
| `/api/summary` | GET | Total revenue, orders, avg order value, units sold |
| `/api/sales-by-category` | GET | Revenue & units grouped by product category |
| `/api/sales-by-region` | GET | Revenue grouped by region |
| `/api/sales-trend` | GET | Monthly revenue time series |
| `/api/top-products` | GET | Top 5 products by revenue |

Example response from `/api/summary`:
```json
{
  "total_revenue": 15703036.62,
  "total_orders": 3000,
  "avg_order_value": 5234.35,
  "total_units": 11611
}
```

## How It Works

1. `database.py` generates a realistic sales dataset and writes it into a SQLite table (`sales`), with indexes on date, category, and region for fast aggregate queries.
2. `app.py` opens a fresh SQLite connection per request (Flask's `g` object), runs SQL aggregate queries (`GROUP BY`, `strftime`, `SUM`/`AVG`), and returns the results as JSON via `jsonify()`.
3. `dashboard.js` calls each endpoint with `fetch()` on page load and feeds the JSON straight into Chart.js — so the charts always reflect whatever is in the database, not a static snapshot.

## Possible Extensions

- Swap SQLite for MySQL/PostgreSQL (resume mentions both SQL and MySQL — the queries in `app.py` are standard SQL and need almost no changes)
- Add filters (date range, category, region) as query parameters on the API
- Add a `/api/export` endpoint that returns CSV for download
- Deploy on Render/Railway/PythonAnywhere for a live demo link on your resume

## Resume Line

> **Web Based Data Visualization Dashboard** — Built a Flask web app connected to a SQL database, exposing a REST API consumed by interactive charts for real-time data exploration.
