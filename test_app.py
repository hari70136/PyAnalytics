
import pytest
from app import create_app
import db


@pytest.fixture
def client(tmp_path):
    test_db = tmp_path / "test_expenses.db"
    app = create_app({
        "TESTING": True,
        "DATABASE": str(test_db),
        "SECRET_KEY": "test-secret",
    })
    with app.test_client() as client:
        yield client


def test_dashboard_loads(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Dashboard" in response.data


def test_add_valid_expense(client):
    response = client.post("/add", data={
        "date": "2026-12-24",
        "category": "Food",
        "description": "Test lunch",
        "amount": "100",
    }, follow_redirects=True)

    assert response.status_code == 200
    assert b"Expense added successfully!" in response.data


def test_reject_negative_amount(client):
    response = client.post("/add", data={
        "date": "2026-12-24",
        "category": "Food",
        "description": "Invalid expense",
        "amount": "-50",
    }, follow_redirects=True)

    assert response.status_code == 200
    assert b"Please enter valid details" in response.data
    assert db.get_all(client.application.config["DATABASE"]) == []


def test_reject_zero_amount(client):
    response = client.post("/add", data={
        "date": "2026-12-24",
        "category": "Food",
        "description": "Zero expense",
        "amount": "0",
    }, follow_redirects=True)

    assert response.status_code == 200
    assert b"Please enter valid details" in response.data
    assert db.get_all(client.application.config["DATABASE"]) == []
