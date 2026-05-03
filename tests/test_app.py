from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app import create_app, query_db, validate_product_form  # noqa: E402


@pytest.fixture()
def app(tmp_path):
    database_path = tmp_path / "test_database.db"
    app = create_app(
        {
            "TESTING": True,
            "DATABASE": str(database_path),
            "SECRET_KEY": "test-secret",
        }
    )
    return app


@pytest.fixture()
def client(app):
    return app.test_client()


def login(client):
    return client.post(
        "/admin/login",
        data={"username": "admin", "password": "admin123"},
        follow_redirects=True,
    )


def test_home_page_loads(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Kitchen Catalogue Management System" in response.data


def test_admin_login_success(client):
    response = login(client)
    assert response.status_code == 200
    assert b"Admin Dashboard" in response.data


def test_customer_register_and_login(client):
    register_response = client.post(
        "/register",
        data={
            "username": "studentuser",
            "password": "1234",
            "confirm_password": "1234",
        },
        follow_redirects=True,
    )
    assert b"Registration completed" in register_response.data

    login_response = client.post(
        "/login",
        data={"username": "studentuser", "password": "1234"},
        follow_redirects=True,
    )
    assert b"Customer login successful." in login_response.data


def test_add_edit_delete_product_flow(app, client):
    login(client)

    add_response = client.post(
        "/admin/products/add",
        data={
            "name": "Test Mixer",
            "category": "Appliances",
            "description": "Compact kitchen mixer for testing.",
            "price": "49.99",
            "image_url": "https://example.com/mixer.jpg",
            "stock_quantity": "8",
        },
        follow_redirects=True,
    )
    assert b"Product added successfully." in add_response.data

    with app.app_context():
        product = query_db("SELECT * FROM products WHERE name = ?", ["Test Mixer"], one=True)
        assert product is not None
        product_id = product["id"]

    edit_response = client.post(
        f"/admin/products/{product_id}/edit",
        data={
            "name": "Updated Mixer",
            "category": "Appliances",
            "description": "Updated product data.",
            "price": "55.00",
            "image_url": "https://example.com/mixer.jpg",
            "stock_quantity": "10",
        },
        follow_redirects=True,
    )
    assert b"Product updated successfully." in edit_response.data

    delete_response = client.post(
        f"/admin/products/{product_id}/delete",
        follow_redirects=True,
    )
    assert b"Product deleted successfully." in delete_response.data


def test_search_filter_and_product_details(client):
    search_response = client.get("/catalogue?search=Knife")
    assert search_response.status_code == 200
    assert b"Knife" in search_response.data

    details_response = client.get("/product/1")
    assert details_response.status_code == 200
    assert b"Product ID" in details_response.data


def test_invalid_product_input_validation():
    is_valid, errors, _ = validate_product_form(
        {
            "name": "",
            "category": "",
            "description": "",
            "price": "-4",
            "stock_quantity": "two",
            "image_url": "",
        }
    )
    assert is_valid is False
    assert "Product name is required." in errors
    assert "Category is required." in errors
    assert "Description is required." in errors
