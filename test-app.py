import pytest
from app import add, app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0


def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_add_endpoint(client):
    response = client.get("/add/4/6")
    assert response.status_code == 200
    assert response.get_json() == {"result": 10}