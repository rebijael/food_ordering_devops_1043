import sqlite3

import pytest
from werkzeug.security import check_password_hash

from monolithic_app import app as app_module


@pytest.fixture
def web_app(tmp_path):
    app_module.app.config.update(
        TESTING=True,
        DATABASE=str(tmp_path / "food_ordering.db"),
        ADMIN_EMAIL="admin@test.local",
        ADMIN_PASSWORD="admin-password",
    )
    app_module.initialize_db()
    yield app_module.app


@pytest.fixture
def client(web_app):
    return web_app.test_client()


def db_rows(web_app, query, parameters=()):
    connection = sqlite3.connect(web_app.config["DATABASE"])
    connection.row_factory = sqlite3.Row
    try:
        return connection.execute(query, parameters).fetchall()
    finally:
        connection.close()


def customer_login(client, email="customer@example.com"):
    response = client.post(
        "/register",
        data={"name": "Asha Customer", "email": email, "password": "customer-password"},
        follow_redirects=True,
    )
    assert response.status_code == 200
    client.post(
        "/profile",
        data={"name": "Asha Customer", "phone": "9876500000", "address": "12 College Road"},
    )


def admin_login(client):
    return client.post(
        "/login",
        data={"email": "admin@test.local", "password": "admin-password"},
        follow_redirects=True,
    )


def place_order(client, food_id=1, method="UPI"):
    client.post(f"/cart/add/{food_id}")
    response = client.post("/checkout")
    assert response.status_code == 302
    payment_path = response.location
    order_id = int(payment_path.rsplit("/", 1)[1])
    response = client.post(payment_path, data={"method": method})
    assert response.status_code == 302
    return order_id


def test_registration_login_duplicate_email_and_profile(client, web_app):
    response = client.post(
        "/register",
        data={"name": "Asha", "email": "asha@example.com", "password": "password123"},
    )
    assert response.status_code == 302
    stored = db_rows(web_app, "SELECT * FROM users WHERE email = ?", ("asha@example.com",))[0]
    assert check_password_hash(stored["password"], "password123")
    assert stored["password"] != "password123"

    response = client.post(
        "/register",
        data={"name": "Duplicate", "email": "ASHA@example.com", "password": "password123"},
        follow_redirects=True,
    )
    assert b"already exists" in response.data
    client.post("/logout")
    assert client.post(
        "/login", data={"email": "asha@example.com", "password": "password123"}
    ).status_code == 302
    client.post(
        "/profile",
        data={"name": "Asha Updated", "phone": "555-0101", "address": "Updated address"},
    )
    updated = db_rows(web_app, "SELECT name, phone, address FROM users WHERE id = ?", (stored["id"],))[0]
    assert tuple(updated) == ("Asha Updated", "555-0101", "Updated address")


def test_restaurants_menu_descriptions_and_preserved_prices(client, web_app):
    assert client.get("/restaurants").status_code == 200
    assert client.get("/restaurant/1").status_code == 200
    menu_response = client.get("/menu")
    assert menu_response.status_code == 200
    assert b"Grilled Chicken Sandwich" in menu_response.data
    assert client.get("/menu/1").status_code == 200

    restaurants = db_rows(web_app, "SELECT name FROM restaurants ORDER BY id")
    assert len(restaurants) >= 2
    items = db_rows(web_app, "SELECT name, price FROM menu")
    assert len(items) == 10
    prices = {item["name"]: item["price"] for item in items}
    assert prices == {
        "Grilled Chicken Sandwich": 160,
        "Spicy Chicken Burger": 190,
        "Chicken Loaded Fries": 180,
        "BBQ Chicken Pizza": 250,
        "Chicken Nuggets": 140,
        "Chicken Popcorn": 130,
        "Chocolate Muffin (Egg)": 90,
        "Chocolate Cupcake (Egg)": 100,
        "Chicken Cheese Wrap": 170,
        "Crispy Chicken Wings": 220,
    }


def test_cart_quantity_subtotal_and_remove(client, web_app):
    customer_login(client)
    client.post("/cart/add/1")
    client.post("/cart/add/1")
    cart_row = db_rows(web_app, "SELECT id, quantity FROM cart")[0]
    assert cart_row["quantity"] == 2
    assert b"320.00" in client.get("/cart").data

    client.post(f"/cart/update/{cart_row['id']}", data={"quantity": "100"})
    assert db_rows(web_app, "SELECT quantity FROM cart")[0]["quantity"] == 2
    client.post(f"/cart/update/{cart_row['id']}", data={"quantity": "3"})
    assert db_rows(web_app, "SELECT quantity FROM cart")[0]["quantity"] == 3
    client.post(f"/cart/remove/{cart_row['id']}")
    assert db_rows(web_app, "SELECT COUNT(*) AS count FROM cart")[0]["count"] == 0


def test_order_creation_history_and_unique_order_numbers(client, web_app):
    customer_login(client)
    first_order = place_order(client, method="Cash on Delivery")
    second_order = place_order(client, food_id=2, method="Cash on Delivery")
    customer_id = db_rows(web_app, "SELECT id FROM users WHERE email = ?", ("customer@example.com",))[0]["id"]
    orders = db_rows(web_app, "SELECT id, order_number, total FROM orders WHERE user_id = ?", (customer_id,))
    assert len(orders) == 2
    assert orders[0]["order_number"] != orders[1]["order_number"]
    assert {orders[0]["total"], orders[1]["total"]} == {160, 190}
    assert len(db_rows(web_app, "SELECT * FROM order_items WHERE order_id = ?", (first_order,))) == 1
    assert client.get("/orders").status_code == 200
    assert client.get(f"/order/{second_order}").status_code == 200


def test_simulated_upi_and_cash_on_delivery_statuses(client, web_app):
    customer_login(client)
    upi_order = place_order(client, method="UPI")
    cod_order = place_order(client, food_id=2, method="Cash on Delivery")
    statuses = {
        row["order_id"]: (row["method"], row["status"])
        for row in db_rows(web_app, "SELECT order_id, method, status FROM payments")
    }
    assert statuses[upi_order] == ("UPI", "Paid")
    assert statuses[cod_order] == ("Cash on Delivery", "Pending")


def test_admin_order_tracking_and_delivery_status_sync(client, web_app):
    customer_login(client)
    order_id = place_order(client)
    admin = web_app.test_client()
    assert admin.get("/admin").status_code == 302
    admin_login(admin)
    response = admin.post(
        "/admin/orders", data={"order_id": str(order_id), "status": "Preparing"}, follow_redirects=True
    )
    assert response.status_code == 200
    assert client.get(f"/track/{order_id}").status_code == 200
    assert db_rows(web_app, "SELECT status FROM orders WHERE id = ?", (order_id,))[0]["status"] == "Preparing"

    admin.post(
        "/admin/deliveries",
        data={
            "order_id": str(order_id),
            "delivery_person": "Ravi Kumar",
            "contact_details": "555-0188",
            "delivery_status": "Out for Delivery",
        },
    )
    delivery = db_rows(web_app, "SELECT * FROM deliveries WHERE order_id = ?", (order_id,))[0]
    assert delivery["delivery_person"] == "Ravi Kumar"
    assert delivery["contact_details"] == "555-0188"
    assert delivery["delivery_status"] == "Out for Delivery"
    assert db_rows(web_app, "SELECT status FROM orders WHERE id = ?", (order_id,))[0]["status"] == "Out for Delivery"
    assert b"Ravi Kumar" in client.get(f"/track/{order_id}").data


def test_admin_restaurant_menu_crud_and_authorization(client, web_app):
    customer_login(client)
    assert client.get("/admin").status_code == 403
    admin = web_app.test_client()
    admin_login(admin)
    response = admin.post(
        "/admin/restaurants",
        data={"name": "New Kitchen", "location": "Central Kolkata", "description": "A test kitchen"},
    )
    assert response.status_code == 302
    restaurant_id = db_rows(web_app, "SELECT id FROM restaurants WHERE name = ?", ("New Kitchen",))[0]["id"]
    admin.post(
        "/admin/menu",
        data={"restaurant_id": str(restaurant_id), "name": "Test Dish", "description": "Fresh", "price": "75"},
    )
    new_food = db_rows(web_app, "SELECT * FROM menu WHERE name = ?", ("Test Dish",))[0]
    assert new_food["price"] == 75
    admin.post(
        f"/admin/menu/{new_food['id']}/delete",
        follow_redirects=True,
    )
    assert not db_rows(web_app, "SELECT id FROM menu WHERE id = ?", (new_food["id"],))


def test_existing_root_orders_are_imported_without_changing_source(tmp_path, monkeypatch):
    application_dir = tmp_path / "monolithic_app"
    application_dir.mkdir()
    legacy_path = tmp_path / "food_ordering.db"
    source = sqlite3.connect(legacy_path)
    source.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, items TEXT, total REAL, status TEXT)")
    source.execute("INSERT INTO orders VALUES (41, 'legacy basket text', 180, 'Confirmed')")
    source.commit()
    source.close()

    monkeypatch.setattr(app_module, "APP_DIR", application_dir)
    target_path = application_dir / "database" / "food_ordering.db"
    target_path.parent.mkdir()
    target = sqlite3.connect(target_path)
    target.executescript(
        """
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL, password TEXT NOT NULL, phone TEXT, address TEXT
        );
        INSERT INTO users (name, email, password) VALUES ('Existing', 'Case@example.com', 'old-hash');
        CREATE TABLE orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT, items TEXT, total REAL,
            status TEXT DEFAULT 'Confirmed'
        );
        CREATE TABLE payments (
            id INTEGER PRIMARY KEY AUTOINCREMENT, order_id INTEGER,
            amount REAL, method TEXT, status TEXT DEFAULT 'Pending'
        );
        CREATE TABLE order_tracking (
            id INTEGER PRIMARY KEY AUTOINCREMENT, order_id INTEGER, status TEXT
        );
        CREATE TABLE deliveries (
            id INTEGER PRIMARY KEY AUTOINCREMENT, order_id INTEGER,
            delivery_person TEXT, delivery_status TEXT DEFAULT 'Assigned'
        );
        """
    )
    target.commit()
    target.close()
    app_module.app.config["DATABASE"] = str(target_path)
    app_module.initialize_db()

    imported = db_rows(app_module.app, "SELECT id, order_number, items, total FROM orders WHERE id = 41")[0]
    assert tuple(imported) == (41, "LEGACY-41", "legacy basket text", 180)
    delivery_columns = {row[1] for row in db_rows(app_module.app, "PRAGMA table_info(deliveries)")}
    tracking_columns = {row[1] for row in db_rows(app_module.app, "PRAGMA table_info(order_tracking)")}
    assert {"contact_details", "updated_at"}.issubset(delivery_columns)
    assert "updated_at" in tracking_columns
    duplicate_response = app_module.app.test_client().post(
        "/register",
        data={"name": "Duplicate", "email": "case@example.com", "password": "password123"},
        follow_redirects=True,
    )
    assert b"already exists" in duplicate_response.data
    source = sqlite3.connect(f"file:{legacy_path}?mode=ro", uri=True)
    assert source.execute("SELECT COUNT(*) FROM orders").fetchone()[0] == 1
    source.close()