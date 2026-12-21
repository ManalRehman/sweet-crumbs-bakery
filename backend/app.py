import os
import time
from decimal import Decimal
from flask import Flask, jsonify, request, render_template
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "127.0.0.1"),
    "port": int(os.getenv("DB_PORT", "3306")),
    "database": os.getenv("DB_NAME", "bakery"),
    "user": os.getenv("DB_USER", "bakery_user"),
    "password": os.getenv("DB_PASSWORD", ""),
}

def get_connection(retries=20, delay=2):
    last_error = None
    for _ in range(retries):
        try:
            return mysql.connector.connect(**DB_CONFIG)
        except Error as exc:
            last_error = exc
            time.sleep(delay)
    raise last_error

def row_to_json(row):
    return {
        "id": row["id"],
        "name": row["name"],
        "price": float(row["price"]),
        "quantity": row["quantity"],
    }

@app.get("/")
def index():
    return render_template("index.html")

@app.get("/health")
def health():
    try:
        conn = get_connection(retries=1, delay=0)
        conn.close()
        return jsonify(status="healthy", database="connected"), 200
    except Exception as exc:
        return jsonify(status="unhealthy", error=str(exc)), 503

@app.get("/api/products")
def list_products():
    conn = get_connection()
    try:
        cur = conn.cursor(dictionary=True)
        cur.execute("SELECT id, name, price, quantity FROM products ORDER BY id")
        rows = cur.fetchall()
        return jsonify([row_to_json(row) for row in rows])
    finally:
        conn.close()

@app.post("/api/products")
def add_product():
    payload = request.get_json(silent=True) or request.form
    name = str(payload.get("name", "")).strip()
    try:
        price = Decimal(str(payload.get("price", "")))
        quantity = int(payload.get("quantity", ""))
    except Exception:
        return jsonify(error="Price must be numeric and quantity must be a whole number."), 400
    if not name or len(name) > 100:
        return jsonify(error="Product name is required (max 100 characters)."), 400
    if price <= 0 or quantity < 0:
        return jsonify(error="Price must be greater than 0 and quantity cannot be negative."), 400
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO products (name, price, quantity) VALUES (%s, %s, %s)",
            (name, price, quantity),
        )
        conn.commit()
        product_id = cur.lastrowid
        return jsonify(id=product_id, name=name, price=float(price), quantity=quantity), 201
    finally:
        conn.close()

@app.delete("/api/products/<int:product_id>")
def delete_product(product_id):
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute("DELETE FROM products WHERE id=%s", (product_id,))
        conn.commit()
        if cur.rowcount == 0:
            return jsonify(error="Product not found"), 404
        return jsonify(message="Product deleted"), 200
    finally:
        conn.close()

@app.get("/api/instance")
def instance_info():
    # Helpful for verifying that the load balancer reaches different backends.
    return jsonify(hostname=os.getenv("HOSTNAME", "unknown"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
