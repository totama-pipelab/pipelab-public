"""HTTP-level tests of the pipelab API, run in-process with FastAPI's TestClient."""

from fastapi.testclient import TestClient

from app.main import APP_NAME, APP_VERSION, app

client = TestClient(app)


def test_health_returns_ok() -> None:
    """GET /health answers 200 with status "ok"."""
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_root_returns_app_identity() -> None:
    """GET / answers 200 with the application name and version."""
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"app": APP_NAME, "version": APP_VERSION}


def test_unknown_route_returns_404() -> None:
    """An undefined route answers 404 instead of an error page or a 500."""
    response = client.get("/does-not-exist")

    assert response.status_code == 404
