from __future__ import annotations

import os
import sqlite3
from functools import wraps
from pathlib import Path
from typing import Any

from flask import (
    Flask,
    flash,
    g,
    redirect,
    render_template,
    request,
    session,
    url_for,
)
from werkzeug.security import check_password_hash, generate_password_hash


BASE_DIR = Path(__file__).resolve().parent


def create_app(test_config: dict[str, Any] | None = None) -> Flask:
    app = Flask(__name__)
    app.config.update(
        SECRET_KEY="kitchen-catalogue-secret-key",
        DATABASE=str(BASE_DIR / "database.db"),
    )

    if test_config:
        app.config.update(test_config)

    @app.teardown_appcontext
    def close_db(_: BaseException | None = None) -> None:
        db = g.pop("db", None)
        if db is not None:
            db.close()

    @app.route("/")
    def home():
        featured_products = query_db(
            "SELECT * FROM products ORDER BY id LIMIT 4",
            one=False,
        )
        categories = [row["category"] for row in query_db(
            "SELECT DISTINCT category FROM products ORDER BY category",
            one=False,
        )]
        return render_template(
            "home.html",
            featured_products=featured_products,
            categories=categories,
        )

    @app.route("/catalogue")
    def catalogue():
        search_term = request.args.get("search", "").strip()
        category = request.args.get("category", "").strip()

        query = "SELECT * FROM products WHERE 1=1"
        params: list[Any] = []

        if search_term:
            query += " AND (name LIKE ? OR category LIKE ?)"
            wildcard = f"%{search_term}%"
            params.extend([wildcard, wildcard])

        if category:
            query += " AND category = ?"
            params.append(category)

        query += " ORDER BY id DESC"

        products = query_db(query, params, one=False)
        categories = query_db(
            "SELECT DISTINCT category FROM products ORDER BY category",
            one=False,
        )
        return render_template(
            "catalogue.html",
            products=products,
            categories=categories,
            search_term=search_term,
            selected_category=category,
        )

    @app.route("/product/<int:product_id>")
    def product_details(product_id: int):
        product = query_db(
            "SELECT * FROM products WHERE id = ?",
            [product_id],
            one=True,
        )
        if product is None:
            flash("The requested product was not found.", "warning")
            return redirect(url_for("catalogue"))
        return render_template("product_details.html", product=product)

    @app.route("/admin/login", methods=["GET", "POST"])
    def admin_login():
        if session.get("admin_logged_in"):
            return redirect(url_for("admin_dashboard"))

        if request.method == "POST":
            username = request.form.get("username", "").strip()
            password = request.form.get("password", "")
            admin = query_db(
                "SELECT * FROM admins WHERE username = ?",
                [username],
                one=True,
            )

            if admin and check_password_hash(admin["password_hash"], password):
                session["admin_logged_in"] = True
                session["admin_username"] = admin["username"]
                flash("Login successful.", "success")
                return redirect(url_for("admin_dashboard"))

            flash("Invalid username or password.", "danger")

        return render_template("admin_login.html")

    @app.route("/register", methods=["GET", "POST"])
    def register():
        if session.get("customer_logged_in"):
            return redirect(url_for("catalogue"))

        if request.method == "POST":
            username = request.form.get("username", "").strip()
            password = request.form.get("password", "")
            confirm_password = request.form.get("confirm_password", "")

            errors: list[str] = []
            if len(username) < 3:
                errors.append("Username must contain at least 3 characters.")
            if len(password) < 4:
                errors.append("Password must contain at least 4 characters.")
            if password != confirm_password:
                errors.append("Password confirmation does not match.")

            existing_user = query_db(
                "SELECT id FROM users WHERE username = ?",
                [username],
                one=True,
            )
            if existing_user:
                errors.append("This username is already registered.")

            if not errors:
                db = get_db()
                db.execute(
                    "INSERT INTO users (username, password_hash) VALUES (?, ?)",
                    (username, generate_password_hash(password)),
                )
                db.commit()
                flash("Registration completed. You can now log in.", "success")
                return redirect(url_for("customer_login"))

            for error in errors:
                flash(error, "danger")

        return render_template("register.html")

    @app.route("/login", methods=["GET", "POST"])
    def customer_login():
        if session.get("customer_logged_in"):
            return redirect(url_for("catalogue"))

        if request.method == "POST":
            username = request.form.get("username", "").strip()
            password = request.form.get("password", "")
            user = query_db(
                "SELECT * FROM users WHERE username = ?",
                [username],
                one=True,
            )

            if user and check_password_hash(user["password_hash"], password):
                session["customer_logged_in"] = True
                session["customer_username"] = username
                flash("Customer login successful.", "success")
                return redirect(url_for("catalogue"))

            flash("Invalid customer username or password.", "danger")

        return render_template("user_login.html")

    @app.route("/logout")
    def customer_logout():
        session.pop("customer_logged_in", None)
        session.pop("customer_username", None)
        flash("Customer account logged out.", "info")
        return redirect(url_for("home"))

    @app.route("/admin/logout")
    def admin_logout():
        session.clear()
        flash("You have been logged out.", "info")
        return redirect(url_for("home"))

    @app.route("/admin/dashboard")
    @admin_required
    def admin_dashboard():
        products = query_db("SELECT * FROM products ORDER BY id DESC", one=False)
        return render_template("admin_dashboard.html", products=products)

    @app.route("/admin/products/add", methods=["GET", "POST"])
    @admin_required
    def add_product():
        if request.method == "POST":
            is_valid, errors, cleaned_data = validate_product_form(request.form)
            if is_valid:
                db = get_db()
                db.execute(
                    """
                    INSERT INTO products (name, category, description, price, image_url, stock_quantity)
                    VALUES (?, ?, ?, ?, ?, ?)
                    """,
                    (
                        cleaned_data["name"],
                        cleaned_data["category"],
                        cleaned_data["description"],
                        cleaned_data["price"],
                        cleaned_data["image_url"],
                        cleaned_data["stock_quantity"],
                    ),
                )
                db.commit()
                flash("Product added successfully.", "success")
                return redirect(url_for("admin_dashboard"))

            for error in errors:
                flash(error, "danger")

        return render_template("add_product.html")

    @app.route("/admin/products/<int:product_id>/edit", methods=["GET", "POST"])
    @admin_required
    def edit_product(product_id: int):
        product = query_db(
            "SELECT * FROM products WHERE id = ?",
            [product_id],
            one=True,
        )
        if product is None:
            flash("Product not found.", "warning")
            return redirect(url_for("admin_dashboard"))

        if request.method == "POST":
            is_valid, errors, cleaned_data = validate_product_form(request.form)
            if is_valid:
                db = get_db()
                db.execute(
                    """
                    UPDATE products
                    SET name = ?, category = ?, description = ?, price = ?, image_url = ?, stock_quantity = ?
                    WHERE id = ?
                    """,
                    (
                        cleaned_data["name"],
                        cleaned_data["category"],
                        cleaned_data["description"],
                        cleaned_data["price"],
                        cleaned_data["image_url"],
                        cleaned_data["stock_quantity"],
                        product_id,
                    ),
                )
                db.commit()
                flash("Product updated successfully.", "success")
                return redirect(url_for("admin_dashboard"))

            for error in errors:
                flash(error, "danger")

        return render_template("edit_product.html", product=product)

    @app.route("/admin/products/<int:product_id>/delete", methods=["POST"])
    @admin_required
    def delete_product(product_id: int):
        db = get_db()
        db.execute("DELETE FROM products WHERE id = ?", [product_id])
        db.commit()
        flash("Product deleted successfully.", "info")
        return redirect(url_for("admin_dashboard"))

    with app.app_context():
        initialize_database()

    return app


def get_db() -> sqlite3.Connection:
    if "db" not in g:
        g.db = sqlite3.connect(current_app().config["DATABASE"])
        g.db.row_factory = sqlite3.Row
    return g.db


def current_app() -> Flask:
    from flask import current_app as flask_current_app

    return flask_current_app


def query_db(query: str, params: list[Any] | tuple[Any, ...] | None = None, one: bool = False):
    params = params or []
    cursor = get_db().execute(query, params)
    rows = cursor.fetchall()
    cursor.close()
    return (rows[0] if rows else None) if one else rows


def admin_required(view_func):
    @wraps(view_func)
    def wrapped_view(*args, **kwargs):
        if not session.get("admin_logged_in"):
            flash("Please log in as admin to continue.", "warning")
            return redirect(url_for("admin_login"))
        return view_func(*args, **kwargs)

    return wrapped_view


def validate_product_form(form_data) -> tuple[bool, list[str], dict[str, Any]]:
    name = form_data.get("name", "").strip()
    category = form_data.get("category", "").strip()
    description = form_data.get("description", "").strip()
    image_url = form_data.get("image_url", "").strip()
    price_raw = form_data.get("price", "").strip()
    stock_raw = form_data.get("stock_quantity", "").strip()

    errors: list[str] = []

    if not name:
        errors.append("Product name is required.")
    if not category:
        errors.append("Category is required.")
    if not description:
        errors.append("Description is required.")

    try:
        price = float(price_raw)
        if price < 0:
            errors.append("Price must be a non-negative number.")
    except ValueError:
        errors.append("Price must be a valid number.")
        price = 0.0

    try:
        stock_quantity = int(stock_raw)
        if stock_quantity < 0:
            errors.append("Stock quantity must be a non-negative integer.")
    except ValueError:
        errors.append("Stock quantity must be a whole number.")
        stock_quantity = 0

    if not image_url:
        image_url = "https://images.unsplash.com/photo-1556911220-bff31c812dba?auto=format&fit=crop&w=900&q=80"

    cleaned_data = {
        "name": name,
        "category": category,
        "description": description,
        "price": round(price, 2),
        "image_url": image_url,
        "stock_quantity": stock_quantity,
    }
    return len(errors) == 0, errors, cleaned_data


def initialize_database() -> None:
    db = get_db()
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            description TEXT NOT NULL,
            price REAL NOT NULL,
            image_url TEXT NOT NULL,
            stock_quantity INTEGER NOT NULL
        )
        """
    )
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS admins (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL
        )
        """
    )
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL
        )
        """
    )
    db.commit()
    seed_admin()
    seed_products()


def seed_admin() -> None:
    existing_admin = query_db("SELECT id FROM admins LIMIT 1", one=True)
    if existing_admin is None:
        db = get_db()
        db.execute(
            "INSERT INTO admins (username, password_hash) VALUES (?, ?)",
            ("admin", generate_password_hash("admin123")),
        )
        db.commit()


def seed_products() -> None:
    existing_product = query_db("SELECT id FROM products LIMIT 1", one=True)
    if existing_product is not None:
        return

    sample_products = [
        (
            "Granite Frying Pan Set",
            "Cookware",
            "Durable non-stick frying pan set suitable for daily family cooking.",
            29.99,
            "https://images.unsplash.com/photo-1584992236310-6edddc08acff?auto=format&fit=crop&w=900&q=80",
            18,
        ),
        (
            "Stainless Steel Knife Set",
            "Kitchen Tools",
            "Multi-purpose knife set with wooden stand for safe storage.",
            42.50,
            "https://images.unsplash.com/photo-1593618998160-e34014e67546?auto=format&fit=crop&w=900&q=80",
            12,
        ),
        (
            "Glass Spice Jar Collection",
            "Storage",
            "Transparent spice jars with labels to organize seasoning neatly.",
            19.75,
            "https://images.unsplash.com/photo-1514986888952-8cd320577b68?auto=format&fit=crop&w=900&q=80",
            25,
        ),
        (
            "Ceramic Dinner Plate Set",
            "Dining",
            "Elegant six-piece plate set designed for home dining and guests.",
            34.00,
            "https://images.unsplash.com/photo-1576020799627-aeac74d58064?auto=format&fit=crop&w=900&q=80",
            14,
        ),
        (
            "Electric Kettle",
            "Appliances",
            "Fast-boiling electric kettle for tea, coffee, and quick kitchen tasks.",
            27.40,
            "https://images.unsplash.com/photo-1517411032315-54ef2cb783bb?auto=format&fit=crop&w=900&q=80",
            10,
        ),
        (
            "Wooden Cutting Board",
            "Kitchen Tools",
            "Large cutting board that works well for vegetables, meat, and bread.",
            15.20,
            "https://images.unsplash.com/photo-1509440159596-0249088772ff?auto=format&fit=crop&w=900&q=80",
            30,
        ),
    ]

    db = get_db()
    db.executemany(
        """
        INSERT INTO products (name, category, description, price, image_url, stock_quantity)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        sample_products,
    )
    db.commit()


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)
