
from flask import Flask, render_template, request, redirect, url_for, session
import os
import sqlite3

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "dev-only-change-me")

# Database connection
def get_db():
    conn = sqlite3.connect("food_ordering.db")
    conn.row_factory = sqlite3.Row
    return conn

# Create database
def initialize_db():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            items TEXT,
            total REAL,
            status TEXT DEFAULT 'Confirmed'
        )
    """)
    conn.commit()
    conn.close()

# Food menu

FOOD_MENU = [
    {"id": 1, "name": "Grilled Chicken Sandwich", "price": 160},
    {"id": 2, "name": "Spicy Chicken Burger", "price": 190},
    {"id": 3, "name": "Chicken Loaded Fries", "price": 180},
    {"id": 4, "name": "BBQ Chicken Pizza", "price": 250},
    {"id": 5, "name": "Chicken Nuggets", "price": 140},
    {"id": 6, "name": "Chicken Popcorn", "price": 130},
    {"id": 7, "name": "Chocolate Muffin (Egg)", "price": 90},
    {"id": 8, "name": "Chocolate Cupcake (Egg)", "price": 100},
    {"id": 9, "name": "Chicken Cheese Wrap", "price": 170},
    {"id": 10, "name": "Crispy Chicken Wings", "price": 220}
]


# Home page
@app.route("/")
def home():
    return render_template("index.html")

# Display menu
@app.route("/menu")
def menu():
    return render_template("menu.html", foods=FOOD_MENU)

# Add food to cart
@app.route("/add/<int:food_id>")
def add_to_cart(food_id):
    food = next((f for f in FOOD_MENU if f["id"] == food_id), None)

    if food:
        cart = session.get("cart", [])
        cart.append(food)
        session["cart"] = cart

    return redirect(url_for("cart"))

# Display cart
@app.route("/cart")
def cart():
    items = session.get("cart", [])
    total = sum(item["price"] for item in items)

    return render_template(
        "cart.html",
        items=items,
        total=total
    )

# Confirm order
@app.route("/confirm", methods=["POST"])
def confirm():
    items = session.get("cart", [])

    if not items:
        return redirect(url_for("menu"))

    total = sum(item["price"] for item in items)

    conn = get_db()
    cursor = conn.execute(
        "INSERT INTO orders (items, total) VALUES (?, ?)",
        (str(items), total)
    )

    order_id = cursor.lastrowid
    conn.commit()
    conn.close()

    session["cart"] = []

    return render_template(
        "confirmation.html",
        order_id=order_id,
        total=total
    )

# Track order
@app.route("/track/<int:order_id>")
def track_order(order_id):
    conn = get_db()

    order = conn.execute(
        "SELECT * FROM orders WHERE id = ?",
        (order_id,)
    ).fetchone()

    conn.close()

    if order is None:
        return "Order not found", 404

    return f"""
        <h1>Order Tracking</h1>
        <h2>Order Number: {order['id']}</h2>
        <p>Status: {order['status']}</p>
        <p>Total: Rs. {order['total']}</p>
        <a href="/">Home</a>
    """

if __name__ == "__main__":
    initialize_db()
    app.run(debug=True)
