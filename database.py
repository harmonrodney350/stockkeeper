import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "inventory.db"

LOW_STOCK_THRESHOLD = 5


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    conn = get_connection()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            sku TEXT NOT NULL UNIQUE,
            category TEXT NOT NULL DEFAULT 'General',
            quantity INTEGER NOT NULL DEFAULT 0,
            price REAL NOT NULL DEFAULT 0.0
        )
        """
    )
    conn.commit()
    conn.close()


def get_all_items(search=None):
    conn = get_connection()
    if search:
        rows = conn.execute(
            "SELECT * FROM items WHERE name LIKE ? OR sku LIKE ? ORDER BY name",
            (f"%{search}%", f"%{search}%"),
        ).fetchall()
    else:
        rows = conn.execute("SELECT * FROM items ORDER BY name").fetchall()
    conn.close()
    return rows


def get_item(item_id):
    conn = get_connection()
    row = conn.execute("SELECT * FROM items WHERE id = ?", (item_id,)).fetchone()
    conn.close()
    return row


def add_item(name, sku, category, quantity, price):
    conn = get_connection()
    conn.execute(
        "INSERT INTO items (name, sku, category, quantity, price) VALUES (?, ?, ?, ?, ?)",
        (name, sku, category, quantity, price),
    )
    conn.commit()
    conn.close()


def update_item(item_id, name, sku, category, quantity, price):
    conn = get_connection()
    conn.execute(
        "UPDATE items SET name = ?, sku = ?, category = ?, quantity = ?, price = ? WHERE id = ?",
        (name, sku, category, quantity, price, item_id),
    )
    conn.commit()
    conn.close()


def delete_item(item_id):
    conn = get_connection()
    conn.execute("DELETE FROM items WHERE id = ?", (item_id,))
    conn.commit()
    conn.close()


def get_summary():
    conn = get_connection()
    row = conn.execute(
        "SELECT COUNT(*) AS total_items, "
        "COALESCE(SUM(quantity), 0) AS total_units, "
        "COALESCE(SUM(quantity * price), 0) AS total_value "
        "FROM items"
    ).fetchone()
    low_stock = conn.execute(
        "SELECT COUNT(*) AS low_stock FROM items WHERE quantity <= ?",
        (LOW_STOCK_THRESHOLD,),
    ).fetchone()
    conn.close()
    return {
        "total_items": row["total_items"],
        "total_units": row["total_units"],
        "total_value": row["total_value"],
        "low_stock": low_stock["low_stock"],
    }
