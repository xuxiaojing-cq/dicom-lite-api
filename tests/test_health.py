from fastapi.testclient import TestClient

from src.app.main import app

client = TestClient(app, raise_server_exceptions=False)


def test_healthz():
    response = client.get("/healthz")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
    assert response.headers["X-Request-ID"]


def test_error_has_request_id():
    response = client.get("/nope")
    assert response.status_code == 404
    assert response.json()["request_id"] == response.headers["X-Request-ID"]
