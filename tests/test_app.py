import os
import sys
import tempfile

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import database  # noqa: E402
import app as app_module  # noqa: E402


@pytest.fixture
def client(monkeypatch, tmp_path):
    db_file = tmp_path / "test_inventory.db"
    monkeypatch.setattr(database, "DB_PATH", db_file)
    database.init_db()
    app_module.app.config.update(TESTING=True)
    with app_module.app.test_client() as client:
        yield client


def test_index_empty(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"No items yet" in response.data


def test_add_item(client):
    response = client.post(
        "/items/new",
        data={"name": "USB Cable", "sku": "USB-001", "category": "Accessories", "quantity": "10", "price": "4.99"},
        follow_redirects=True,
    )
    assert response.status_code == 200
    assert b"USB Cable" in response.data


def test_low_stock_flag(client):
    database.add_item("Widget", "WID-1", "General", 2, 1.50)
    summary = database.get_summary()
    assert summary["low_stock"] == 1
    assert summary["total_items"] == 1


def test_edit_item(client):
    database.add_item("Notebook", "NB-1", "Stationery", 20, 2.00)
    item = database.get_all_items()[0]
    client.post(
        f"/items/{item['id']}/edit",
        data={"name": "Notebook Pro", "sku": "NB-1", "category": "Stationery", "quantity": "15", "price": "2.50"},
    )
    updated = database.get_item(item["id"])
    assert updated["name"] == "Notebook Pro"
    assert updated["quantity"] == 15


def test_delete_item(client):
    database.add_item("Pen", "PEN-1", "Stationery", 50, 0.50)
    item = database.get_all_items()[0]
    client.post(f"/items/{item['id']}/delete")
    assert database.get_item(item["id"]) is None
