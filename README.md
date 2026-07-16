# StockKeeper

A lightweight inventory management system built with **Flask** and **SQLite**. Track products, monitor stock levels, and get low-stock alerts through a simple web dashboard.

## Features

- Add, edit, and delete inventory items (name, SKU, category, quantity, price)
- Live dashboard summary: total items, units in stock, total stock value, low-stock alerts
- Search items by name or SKU
- Automatic low-stock warning (highlighted when quantity ≤ 5)
- Data persisted locally in SQLite — no external database required

## Tech Stack

- **Backend:** Python 3, Flask
- **Database:** SQLite (via the standard library `sqlite3` module)
- **Frontend:** Jinja2 templates, vanilla CSS
- **Testing:** Pytest, Flask's built-in test client

## Getting Started

```bash
# 1. Clone and enter the project
git clone https://github.com/<your-username>/stockkeeper.git
cd stockkeeper

# 2. Create a virtual environment (recommended)
python -m venv venv
venv\Scripts\activate      # Windows
# source venv/bin/activate # macOS/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
python app.py
```

Visit `http://127.0.0.1:5000` in your browser. The SQLite database (`inventory.db`) is created automatically on first run.

## Running Tests

```bash
pytest
```

Tests use an isolated temporary database, so they never touch your real `inventory.db`.

## Project Structure

```
stockkeeper/
├── app.py              # Flask routes and app entry point
├── database.py         # SQLite connection and query helpers
├── templates/           # Jinja2 HTML templates
│   ├── base.html
│   ├── index.html
│   └── form.html
├── static/
│   └── style.css
├── tests/
│   └── test_app.py
└── requirements.txt
```

## Possible Enhancements

- User authentication for multi-user access
- CSV export/import for bulk stock updates
- REST API endpoints for integration with a POS system
- Configurable low-stock threshold per item

## License

MIT — free to use for learning and portfolio purposes.
