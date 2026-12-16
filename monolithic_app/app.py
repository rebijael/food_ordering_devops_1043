
import json
import os
import sqlite3
import uuid
from functools import wraps
from pathlib import Path

from flask import Flask, abort, flash, g, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash


APP_DIR = Path(__file__).resolve().parent
DATABASE_PATH = APP_DIR / "database" / "food_ordering.db"
ORDER_STATUSES = ("Confirmed", "Preparing", "Out for Delivery", "Delivered", "Cancelled")
DELIVERY_STATUSES = ("Assigned", "Picked Up", "Out for Delivery", "Delivered")
PAYMENT_METHODS = ("UPI", "Cash on Delivery")
SAMPLE_RESTAURANTS = (
    ("The Chicken Yard", "12 Park Street, Kolkata", "Comforting chicken favourites, grilled and fried fresh to order."),
    ("Crust & Co.", "48 Lake Road, Kolkata", "Hand-stretched pizzas, wraps, and baked treats for every craving."),
)
SAMPLE_FOODS = (
    ("Grilled Chicken Sandwich", "Juicy grilled chicken with crisp greens in toasted bread.", 160, 1),
    ("Spicy Chicken Burger", "A crunchy chicken patty with a lively house chilli sauce.", 190, 1),
    ("Chicken Loaded Fries", "Golden fries topped with chicken, cheese, and herbs.", 180, 1),
    ("BBQ Chicken Pizza", "Smoky barbecue chicken, mozzarella, and a crisp crust.", 250, 2),
    ("Chicken Nuggets", "Tender bite-sized chicken with a crisp golden coating.", 140, 1),
    ("Chicken Popcorn", "Small, crunchy chicken bites seasoned with house spices.", 130, 1),
    ("Chocolate Muffin (Egg)", "A soft chocolate muffin baked with egg.", 90, 2),
    ("Chocolate Cupcake (Egg)", "Chocolate sponge topped with a smooth cocoa swirl.", 100, 2),
    ("Chicken Cheese Wrap", "Seasoned chicken and melted cheese in a warm wrap.", 170, 2),
    ("Crispy Chicken Wings", "Crispy wings tossed in a savoury signature glaze.", 220, 1),
)

app = Flask(__name__)
app.config.update(
    SECRET_KEY=os.environ.get("FLASK_SECRET_KEY", "local-development-key-change-me"),
    DATABASE=str(DATABASE_PATH),
    ADMIN_EMAIL=os.environ.get("ADMIN_EMAIL", "admin@example.com").strip().lower(),
    ADMIN_PASSWORD=os.environ.get("ADMIN_PASSWORD", "admin123"),
)


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


@app.teardown_appcontext
def close_db(_error=None):
    connection = g.pop("db", None)
    if connection is not None:
        connection.close()


def _ensure_column(connection, table, column, definition):
    columns = {row[1] for row in connection.execute(f"PRAGMA table_info({table})")}
    if column not in columns:
        connection.execute(f"ALTER TABLE {table} ADD COLUMN {column} {definition}")


def _import_legacy_orders(connection):
    legacy_path = APP_DIR.parent / "food_ordering.db"
    if not legacy_path.exists() or legacy_path.resolve() == Path(app.config["DATABASE"]).resolve():
        return

    source = sqlite3.connect(f"file:{legacy_path.resolve()}?mode=ro", uri=True)
    try:
        exists = source.execute(
            "SELECT 1 FROM sqlite_master WHERE type = 'table' AND name = 'orders'"
        ).fetchone()
        if not exists:
            return
        columns = {row[1] for row in source.execute("PRAGMA table_info(orders)")}
        if not {"id", "items", "total"}.issubset(columns):
            return
        status_sql = "status" if "status" in columns else "'Confirmed'"
        created_rows = source.execute(
            f"SELECT id, items, total, {status_sql} FROM orders ORDER BY id"
        ).fetchall()
        for order_id, items, total, status in created_rows:
            connection.execute(
                """INSERT OR IGNORE INTO orders
                   (id, order_number, user_id, items, total, status, created_at)
                   VALUES (?, ?, NULL, ?, ?, ?, CURRENT_TIMESTAMP)""",
                (order_id, f"LEGACY-{order_id}", items, total or 0, status or "Confirmed"),
            )
    finally:
        source.close()


def initialize_db():
    """Create the application schema and seed sample records without duplicates."""
    database = Path(app.config["DATABASE"])
    database.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(database)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    try:
        connection.executescript(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL COLLATE NOCASE,
                password TEXT NOT NULL,
                phone TEXT,
                address TEXT,
                role TEXT NOT NULL DEFAULT 'customer'
            );
            CREATE TABLE IF NOT EXISTS restaurants (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE,
                location TEXT NOT NULL DEFAULT '',
                description TEXT NOT NULL DEFAULT ''
            );
            CREATE TABLE IF NOT EXISTS menu (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                restaurant_id INTEGER NOT NULL REFERENCES restaurants(id) ON DELETE RESTRICT,
                name TEXT NOT NULL,
                description TEXT NOT NULL DEFAULT '',
                price REAL NOT NULL CHECK (price >= 0),
                UNIQUE (restaurant_id, name)
            );
            CREATE TABLE IF NOT EXISTS cart (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                food_id INTEGER NOT NULL REFERENCES menu(id) ON DELETE CASCADE,
                quantity INTEGER NOT NULL DEFAULT 1 CHECK (quantity BETWEEN 1 AND 99),
                UNIQUE (user_id, food_id)
            );
            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                order_number TEXT UNIQUE,
                user_id INTEGER REFERENCES users(id) ON DELETE SET NULL,
                items TEXT,
                total REAL NOT NULL DEFAULT 0,
                status TEXT NOT NULL DEFAULT 'Confirmed',
                created_at TEXT
            );
            CREATE TABLE IF NOT EXISTS order_items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                order_id INTEGER NOT NULL REFERENCES orders(id) ON DELETE CASCADE,
                food_id INTEGER REFERENCES menu(id) ON DELETE SET NULL,
                food_name TEXT NOT NULL,
                unit_price REAL NOT NULL CHECK (unit_price >= 0),
                quantity INTEGER NOT NULL CHECK (quantity BETWEEN 1 AND 99)
            );
            CREATE TABLE IF NOT EXISTS payments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                order_id INTEGER NOT NULL UNIQUE REFERENCES orders(id) ON DELETE CASCADE,
                amount REAL NOT NULL,
                method TEXT,
                status TEXT NOT NULL DEFAULT 'Pending',
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );
            CREATE TABLE IF NOT EXISTS order_tracking (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                order_id INTEGER NOT NULL REFERENCES orders(id) ON DELETE CASCADE,
                status TEXT NOT NULL,
                updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );
            CREATE TABLE IF NOT EXISTS deliveries (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                order_id INTEGER NOT NULL UNIQUE REFERENCES orders(id) ON DELETE CASCADE,
                delivery_person TEXT NOT NULL DEFAULT '',
                contact_details TEXT NOT NULL DEFAULT '',
                delivery_status TEXT NOT NULL DEFAULT 'Assigned',
                updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );
            """
        )

        # Older versions used a smaller orders table; extend it in place.
        _ensure_column(connection, "users", "role", "TEXT NOT NULL DEFAULT 'customer'")
        _ensure_column(connection, "orders", "order_number", "TEXT")
        _ensure_column(connection, "orders", "user_id", "INTEGER REFERENCES users(id) ON DELETE SET NULL")
        _ensure_column(connection, "orders", "items", "TEXT")
        _ensure_column(connection, "orders", "total", "REAL NOT NULL DEFAULT 0")
        _ensure_column(connection, "orders", "status", "TEXT NOT NULL DEFAULT 'Confirmed'")
        _ensure_column(connection, "orders", "created_at", "TEXT")
        _ensure_column(connection, "payments", "created_at", "TEXT")
        _ensure_column(connection, "order_tracking", "updated_at", "TEXT")
        _ensure_column(connection, "deliveries", "contact_details", "TEXT NOT NULL DEFAULT ''")
        _ensure_column(connection, "deliveries", "updated_at", "TEXT")
        connection.execute(
            "UPDATE orders SET order_number = 'LEGACY-' || id WHERE order_number IS NULL"
        )
        connection.execute(
            "UPDATE orders SET created_at = CURRENT_TIMESTAMP WHERE created_at IS NULL"
        )
        connection.execute(
            "UPDATE payments SET created_at = CURRENT_TIMESTAMP WHERE created_at IS NULL"
        )
        connection.execute(
            "UPDATE order_tracking SET updated_at = CURRENT_TIMESTAMP WHERE updated_at IS NULL"
        )
        connection.execute(
            "UPDATE deliveries SET updated_at = CURRENT_TIMESTAMP WHERE updated_at IS NULL"
        )
        connection.execute("CREATE UNIQUE INDEX IF NOT EXISTS idx_orders_number ON orders(order_number)")

        for restaurant in SAMPLE_RESTAURANTS:
            connection.execute(
                "INSERT OR IGNORE INTO restaurants (name, location, description) VALUES (?, ?, ?)",
                restaurant,
            )
        restaurant_ids = {
            row["name"]: row["id"]
            for row in connection.execute("SELECT id, name FROM restaurants")
        }
        for name, description, price, restaurant_number in SAMPLE_FOODS:
            restaurant_name = SAMPLE_RESTAURANTS[restaurant_number - 1][0]
            connection.execute(
                """INSERT OR IGNORE INTO menu (restaurant_id, name, description, price)
                   VALUES (?, ?, ?, ?)""",
                (restaurant_ids[restaurant_name], name, description, price),
            )

        _import_legacy_orders(connection)
        if app.config["ADMIN_PASSWORD"]:
            connection.execute(
                """INSERT OR IGNORE INTO users (name, email, password, role)
                   VALUES (?, ?, ?, 'admin')""",
                (
                    "Administrator",
                    app.config["ADMIN_EMAIL"],
                    generate_password_hash(app.config["ADMIN_PASSWORD"]),
                ),
            )
        connection.commit()
    except sqlite3.DatabaseError:
        connection.rollback()
        raise
    finally:
        connection.close()


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not session.get("user_id"):
            flash("Please log in to continue.", "info")
            return redirect(url_for("login", next=request.path))
        return view(*args, **kwargs)

    return wrapped


def admin_required(view):
    @wraps(view)
    @login_required
    def wrapped(*args, **kwargs):
        if g.user["role"] != "admin":
            abort(403)
        return view(*args, **kwargs)

    return wrapped


@app.before_request
def load_user():
    user_id = session.get("user_id")
    g.user = get_db().execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone() if user_id else None
    if user_id and g.user is None:
        session.clear()


@app.errorhandler(sqlite3.DatabaseError)
def database_error(_error):
    get_db().rollback()
    app.logger.exception("Database operation failed")
    return render_template("error.html", message="A database error occurred. Please try again."), 500


@app.route("/")
def index():
    foods = get_db().execute(
        "SELECT menu.*, restaurants.name AS restaurant_name FROM menu JOIN restaurants ON restaurants.id = menu.restaurant_id ORDER BY menu.id LIMIT 6"
    ).fetchall()
    restaurants = get_db().execute("SELECT * FROM restaurants ORDER BY name").fetchall()
    return render_template("index.html", foods=foods, restaurants=restaurants)


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        if not name or not email or len(password) < 8:
            flash("Enter your name and email, and use a password with at least 8 characters.", "error")
        elif get_db().execute(
            "SELECT 1 FROM users WHERE email = ? COLLATE NOCASE", (email,)
        ).fetchone():
            flash("An account with that email already exists.", "error")
        else:
            try:
                cursor = get_db().execute(
                    "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
                    (name, email, generate_password_hash(password)),
                )
                get_db().commit()
                session.clear()
                session["user_id"] = cursor.lastrowid
                flash("Your account is ready.", "success")
                return redirect(url_for("menu"))
            except sqlite3.IntegrityError:
                get_db().rollback()
                flash("An account with that email already exists.", "error")
    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        user = get_db().execute("SELECT * FROM users WHERE email = ? COLLATE NOCASE", (email,)).fetchone()
        if user and check_password_hash(user["password"], request.form.get("password", "")):
            session.clear()
            session["user_id"] = user["id"]
            target = request.args.get("next", "")
            if target.startswith("/") and not target.startswith("//"):
                return redirect(target)
            return redirect(url_for("admin" if user["role"] == "admin" else "menu"))
        flash("Email or password was not recognised.", "error")
    return render_template("login.html")


@app.post("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "success")
    return redirect(url_for("index"))


@app.route("/profile", methods=["GET", "POST"])
@login_required
def profile():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        if not name:
            flash("Name is required.", "error")
        else:
            get_db().execute(
                "UPDATE users SET name = ?, phone = ?, address = ? WHERE id = ?",
                (name, request.form.get("phone", "").strip(), request.form.get("address", "").strip(), g.user["id"]),
            )
            get_db().commit()
            flash("Profile updated.", "success")
            return redirect(url_for("profile"))
    user = get_db().execute("SELECT * FROM users WHERE id = ?", (g.user["id"],)).fetchone()
    return render_template("profile.html", profile=user)


@app.route("/restaurants")
def restaurants():
    rows = get_db().execute("SELECT * FROM restaurants ORDER BY name").fetchall()
    return render_template("restaurants.html", restaurants=rows)


@app.route("/restaurant/<int:restaurant_id>")
def restaurant_detail(restaurant_id):
    restaurant = get_db().execute("SELECT * FROM restaurants WHERE id = ?", (restaurant_id,)).fetchone()
    if restaurant is None:
        abort(404)
    foods = get_db().execute("SELECT * FROM menu WHERE restaurant_id = ? ORDER BY name", (restaurant_id,)).fetchall()
    return render_template("restaurant_detail.html", restaurant=restaurant, foods=foods)


@app.route("/menu")
def menu():
    restaurant_id = request.args.get("restaurant", type=int)
    query = "SELECT menu.*, restaurants.name AS restaurant_name FROM menu JOIN restaurants ON restaurants.id = menu.restaurant_id"
    parameters = ()
    if restaurant_id:
        query += " WHERE restaurant_id = ?"
        parameters = (restaurant_id,)
    foods = get_db().execute(query + " ORDER BY menu.name", parameters).fetchall()
    restaurants = get_db().execute("SELECT id, name FROM restaurants ORDER BY name").fetchall()
    return render_template("menu.html", foods=foods, restaurants=restaurants, selected_restaurant=restaurant_id)


@app.route("/menu/<int:food_id>")
def food_detail(food_id):
    food = get_db().execute(
        "SELECT menu.*, restaurants.name AS restaurant_name FROM menu JOIN restaurants ON restaurants.id = menu.restaurant_id WHERE menu.id = ?",
        (food_id,),
    ).fetchone()
    if food is None:
        abort(404)
    return render_template("food_detail.html", food=food)


def _add_to_cart(food_id):
    food = get_db().execute("SELECT id FROM menu WHERE id = ?", (food_id,)).fetchone()
    if food is None:
        abort(404)
    row = get_db().execute(
        "SELECT id, quantity FROM cart WHERE user_id = ? AND food_id = ?",
        (g.user["id"], food_id),
    ).fetchone()
    if row:
        if row["quantity"] >= 99:
            flash("The maximum quantity per item is 99.", "error")
        else:
            get_db().execute("UPDATE cart SET quantity = quantity + 1 WHERE id = ?", (row["id"],))
            get_db().commit()
            flash("Quantity updated in your cart.", "success")
    else:
        get_db().execute("INSERT INTO cart (user_id, food_id, quantity) VALUES (?, ?, 1)", (g.user["id"], food_id))
        get_db().commit()
        flash("Added to your cart.", "success")


@app.post("/cart/add/<int:food_id>")
@login_required
def cart_add(food_id):
    _add_to_cart(food_id)
    return redirect(request.referrer or url_for("menu"))


@app.get("/add/<int:food_id>")
@login_required
def add_legacy(food_id):
    _add_to_cart(food_id)
    return redirect(url_for("cart"))


@app.route("/cart")
@login_required
def cart():
    items = get_db().execute(
        """SELECT cart.id AS cart_id, cart.quantity, menu.id AS food_id, menu.name,
                  menu.price, restaurants.name AS restaurant_name
           FROM cart JOIN menu ON menu.id = cart.food_id
           JOIN restaurants ON restaurants.id = menu.restaurant_id
           WHERE cart.user_id = ? ORDER BY cart.id""",
        (g.user["id"],),
    ).fetchall()
    subtotal = sum(item["price"] * item["quantity"] for item in items)
    return render_template("cart.html", items=items, subtotal=subtotal, total=subtotal)


@app.post("/cart/update/<int:cart_id>")
@login_required
def cart_update(cart_id):
    raw_quantity = request.form.get("quantity", "")
    try:
        quantity = int(raw_quantity)
    except ValueError:
        quantity = 0
    if not 1 <= quantity <= 99:
        flash("Quantity must be between 1 and 99.", "error")
    else:
        cursor = get_db().execute(
            "UPDATE cart SET quantity = ? WHERE id = ? AND user_id = ?",
            (quantity, cart_id, g.user["id"]),
        )
        get_db().commit()
        if not cursor.rowcount:
            abort(404)
        flash("Cart quantity updated.", "success")
    return redirect(url_for("cart"))


@app.post("/cart/remove/<int:cart_id>")
@login_required
def cart_remove(cart_id):
    cursor = get_db().execute("DELETE FROM cart WHERE id = ? AND user_id = ?", (cart_id, g.user["id"]))
    get_db().commit()
    if not cursor.rowcount:
        abort(404)
    flash("Item removed from your cart.", "success")
    return redirect(url_for("cart"))


@app.route("/checkout", methods=["GET", "POST"])
@login_required
def checkout():
    connection = get_db()
    items = connection.execute(
        """SELECT cart.food_id, cart.quantity, menu.name, menu.price
           FROM cart JOIN menu ON menu.id = cart.food_id WHERE cart.user_id = ? ORDER BY cart.id""",
        (g.user["id"],),
    ).fetchall()
    if not items:
        flash("Add at least one item before checkout.", "error")
        return redirect(url_for("cart"))
    total = round(sum(item["price"] * item["quantity"] for item in items), 2)
    if request.method == "POST":
        if not g.user["address"]:
            flash("Add a delivery address to your profile before placing an order.", "error")
            return redirect(url_for("profile"))
        legacy_items = json.dumps(
            [{"name": item["name"], "price": item["price"], "quantity": item["quantity"]} for item in items]
        )
        order_number = f"FOOD-{uuid.uuid4().hex[:10].upper()}"
        try:
            cursor = connection.execute(
                """INSERT INTO orders (order_number, user_id, items, total, status, created_at)
                   VALUES (?, ?, ?, ?, 'Confirmed', CURRENT_TIMESTAMP)""",
                (order_number, g.user["id"], legacy_items, total),
            )
            order_id = cursor.lastrowid
            for item in items:
                connection.execute(
                    """INSERT INTO order_items (order_id, food_id, food_name, unit_price, quantity)
                       VALUES (?, ?, ?, ?, ?)""",
                    (order_id, item["food_id"], item["name"], item["price"], item["quantity"]),
                )
            connection.execute("INSERT INTO payments (order_id, amount) VALUES (?, ?)", (order_id, total))
            connection.execute(
                "INSERT INTO order_tracking (order_id, status) VALUES (?, 'Confirmed')", (order_id,)
            )
            connection.execute("DELETE FROM cart WHERE user_id = ?", (g.user["id"],))
            connection.commit()
            return redirect(url_for("payment", order_id=order_id))
        except sqlite3.DatabaseError:
            connection.rollback()
            raise
    return render_template("checkout.html", items=items, total=total, profile=g.user)


def _owned_order(order_id):
    order = get_db().execute(
        """SELECT orders.*, payments.method, payments.status AS payment_status,
                  payments.amount AS payment_amount, deliveries.delivery_person,
                  deliveries.contact_details, deliveries.delivery_status
           FROM orders LEFT JOIN payments ON payments.order_id = orders.id
           LEFT JOIN deliveries ON deliveries.order_id = orders.id
           WHERE orders.id = ? AND (orders.user_id = ? OR ? = 'admin')""",
        (order_id, g.user["id"], g.user["role"]),
    ).fetchone()
    if order is None:
        abort(404)
    return order


@app.route("/payment/<int:order_id>", methods=["GET", "POST"])
@login_required
def payment(order_id):
    order = _owned_order(order_id)
    if request.method == "POST":
        method = request.form.get("method", "")
        if method not in PAYMENT_METHODS:
            flash("Choose UPI simulation or Cash on Delivery.", "error")
        else:
            status = "Paid" if method == "UPI" else "Pending"
            get_db().execute(
                "UPDATE payments SET method = ?, status = ? WHERE order_id = ?",
                (method, status, order_id),
            )
            get_db().commit()
            return redirect(url_for("confirmation", order_id=order_id))
    return render_template("payment.html", order=order)


@app.route("/order/<int:order_id>")
@login_required
def confirmation(order_id):
    order = _owned_order(order_id)
    items = get_db().execute("SELECT * FROM order_items WHERE order_id = ? ORDER BY id", (order_id,)).fetchall()
    return render_template("confirmation.html", order=order, order_id=order["order_number"], items=items)


@app.route("/orders")
@login_required
def orders():
    rows = get_db().execute(
        """SELECT orders.*, payments.method, payments.status AS payment_status
           FROM orders LEFT JOIN payments ON payments.order_id = orders.id
           WHERE orders.user_id = ? ORDER BY orders.id DESC""",
        (g.user["id"],),
    ).fetchall()
    return render_template("orders.html", orders=rows)


@app.route("/track/<int:order_id>")
@login_required
def track_order(order_id):
    order = _owned_order(order_id)
    history = get_db().execute(
        "SELECT status, updated_at FROM order_tracking WHERE order_id = ? ORDER BY id DESC", (order_id,)
    ).fetchall()
    items = get_db().execute("SELECT * FROM order_items WHERE order_id = ? ORDER BY id", (order_id,)).fetchall()
    return render_template("tracking.html", order=order, history=history, items=items)


@app.route("/admin")
@admin_required
def admin():
    connection = get_db()
    counts = {
        "orders": connection.execute("SELECT COUNT(*) FROM orders").fetchone()[0],
        "customers": connection.execute("SELECT COUNT(*) FROM users WHERE role = 'customer'").fetchone()[0],
        "restaurants": connection.execute("SELECT COUNT(*) FROM restaurants").fetchone()[0],
        "menu_items": connection.execute("SELECT COUNT(*) FROM menu").fetchone()[0],
    }
    recent_orders = connection.execute(
        "SELECT orders.*, users.name AS customer_name FROM orders LEFT JOIN users ON users.id = orders.user_id ORDER BY orders.id DESC LIMIT 8"
    ).fetchall()
    return render_template("admin.html", counts=counts, orders=recent_orders)


@app.route("/admin/restaurants", methods=["GET", "POST"])
@admin_required
def admin_restaurants():
    connection = get_db()
    if request.method == "POST":
        restaurant_id = request.form.get("restaurant_id", type=int)
        name = request.form.get("name", "").strip()
        location = request.form.get("location", "").strip()
        description = request.form.get("description", "").strip()
        if not name:
            flash("Restaurant name is required.", "error")
        else:
            try:
                if restaurant_id:
                    connection.execute(
                        "UPDATE restaurants SET name = ?, location = ?, description = ? WHERE id = ?",
                        (name, location, description, restaurant_id),
                    )
                else:
                    connection.execute(
                        "INSERT INTO restaurants (name, location, description) VALUES (?, ?, ?)",
                        (name, location, description),
                    )
                connection.commit()
                flash("Restaurant saved.", "success")
                return redirect(url_for("admin_restaurants"))
            except sqlite3.IntegrityError:
                connection.rollback()
                flash("A restaurant with that name already exists.", "error")
    rows = connection.execute("SELECT * FROM restaurants ORDER BY name").fetchall()
    return render_template("admin_restaurants.html", restaurants=rows)


@app.route("/admin/menu", methods=["GET", "POST"])
@admin_required
def admin_menu():
    connection = get_db()
    if request.method == "POST":
        food_id = request.form.get("food_id", type=int)
        restaurant_id = request.form.get("restaurant_id", type=int)
        name = request.form.get("name", "").strip()
        description = request.form.get("description", "").strip()
        try:
            price = float(request.form.get("price", ""))
        except ValueError:
            price = -1
        if not name or price < 0 or not restaurant_id:
            flash("Enter a name, restaurant, and non-negative price.", "error")
        else:
            try:
                if food_id:
                    connection.execute(
                        "UPDATE menu SET restaurant_id = ?, name = ?, description = ?, price = ? WHERE id = ?",
                        (restaurant_id, name, description, price, food_id),
                    )
                else:
                    connection.execute(
                        "INSERT INTO menu (restaurant_id, name, description, price) VALUES (?, ?, ?, ?)",
                        (restaurant_id, name, description, price),
                    )
                connection.commit()
                flash("Menu item saved.", "success")
                return redirect(url_for("admin_menu"))
            except sqlite3.IntegrityError:
                connection.rollback()
                flash("Check the restaurant and make sure this item name is not duplicated there.", "error")
    foods = connection.execute(
        "SELECT menu.*, restaurants.name AS restaurant_name FROM menu JOIN restaurants ON restaurants.id = menu.restaurant_id ORDER BY menu.name"
    ).fetchall()
    restaurants = connection.execute("SELECT * FROM restaurants ORDER BY name").fetchall()
    return render_template("admin_menu.html", foods=foods, restaurants=restaurants)


@app.post("/admin/menu/<int:food_id>/delete")
@admin_required
def admin_menu_delete(food_id):
    try:
        cursor = get_db().execute("DELETE FROM menu WHERE id = ?", (food_id,))
        get_db().commit()
        if not cursor.rowcount:
            abort(404)
        flash("Menu item deleted.", "success")
    except sqlite3.IntegrityError:
        get_db().rollback()
        flash("This item is in an order and cannot be deleted.", "error")
    return redirect(url_for("admin_menu"))


@app.route("/admin/orders", methods=["GET", "POST"])
@admin_required
def admin_orders():
    connection = get_db()
    if request.method == "POST":
        order_id = request.form.get("order_id", type=int)
        status = request.form.get("status", "")
        if status not in ORDER_STATUSES:
            flash("Choose a valid order status.", "error")
        else:
            cursor = connection.execute("UPDATE orders SET status = ? WHERE id = ?", (status, order_id))
            if cursor.rowcount:
                connection.execute(
                    "INSERT INTO order_tracking (order_id, status) VALUES (?, ?)", (order_id, status)
                )
                connection.commit()
                flash("Order status updated.", "success")
            else:
                connection.rollback()
                abort(404)
        return redirect(url_for("admin_orders"))
    rows = connection.execute(
        """SELECT orders.*, users.name AS customer_name, payments.status AS payment_status
           FROM orders LEFT JOIN users ON users.id = orders.user_id
           LEFT JOIN payments ON payments.order_id = orders.id ORDER BY orders.id DESC"""
    ).fetchall()
    return render_template("admin_orders.html", orders=rows, statuses=ORDER_STATUSES)


@app.route("/admin/deliveries", methods=["GET", "POST"])
@admin_required
def admin_deliveries():
    connection = get_db()
    if request.method == "POST":
        order_id = request.form.get("order_id", type=int)
        person = request.form.get("delivery_person", "").strip()
        contact = request.form.get("contact_details", "").strip()
        status = request.form.get("delivery_status", "Assigned")
        if status not in DELIVERY_STATUSES or not person or not contact:
            flash("Enter a delivery person, contact details, and valid delivery status.", "error")
        elif not connection.execute("SELECT 1 FROM orders WHERE id = ?", (order_id,)).fetchone():
            abort(404)
        else:
            connection.execute(
                """INSERT INTO deliveries (order_id, delivery_person, contact_details, delivery_status)
                   VALUES (?, ?, ?, ?) ON CONFLICT(order_id) DO UPDATE SET
                   delivery_person = excluded.delivery_person,
                   contact_details = excluded.contact_details,
                   delivery_status = excluded.delivery_status, updated_at = CURRENT_TIMESTAMP""",
                (order_id, person, contact, status),
            )
            mapped_status = {
                "Assigned": None,
                "Picked Up": "Preparing",
                "Out for Delivery": "Out for Delivery",
                "Delivered": "Delivered",
            }[status]
            if mapped_status:
                connection.execute("UPDATE orders SET status = ? WHERE id = ?", (mapped_status, order_id))
                connection.execute(
                    "INSERT INTO order_tracking (order_id, status) VALUES (?, ?)", (order_id, mapped_status)
                )
            connection.commit()
            flash("Delivery assignment saved.", "success")
            return redirect(url_for("admin_deliveries"))
    rows = connection.execute(
        """SELECT orders.id AS order_id, orders.order_number, orders.status,
                  users.name AS customer_name, deliveries.delivery_person,
                  deliveries.contact_details, deliveries.delivery_status
           FROM orders LEFT JOIN users ON users.id = orders.user_id
           LEFT JOIN deliveries ON deliveries.order_id = orders.id ORDER BY orders.id DESC"""
    ).fetchall()
    return render_template(
        "admin_deliveries.html", deliveries=rows, statuses=DELIVERY_STATUSES
    )


@app.errorhandler(403)
def forbidden(_error):
    return render_template("error.html", message="You do not have permission to view this page."), 403


@app.errorhandler(404)
def not_found(_error):
    return render_template("error.html", message="That page or record could not be found."), 404


if __name__ == "__main__":
    try:
        initialize_db()
    except sqlite3.DatabaseError:
        app.logger.exception("Could not initialize the application database")
        raise
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "5000")), debug=os.environ.get("FLASK_DEBUG") == "1")
