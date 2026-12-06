import pytest
from app import app as flask_app


@pytest.fixture
def client():
    flask_app.config["TESTING"] = True
    return flask_app.test_client()


def test_health_returns_healthy(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json()["status"] == "healthy"


def test_home_lists_endpoints(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "ask" in response.get_json()["endpoints"]


def test_ask_requires_query(client):
    response = client.post("/ask", json={})
    assert response.status_code == 400


def test_debug_requires_error_message(client):
    response = client.post("/debug", json={})
    assert response.status_code == 400
