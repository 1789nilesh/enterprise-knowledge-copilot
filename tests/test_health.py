from fastapi.testclient import TestClient

from app.core.config import Settings, get_settings
from app.main import app


def test_health_check_returns_ok(client: TestClient) -> None:
    """GET /health should return 200 OK with expected service metadata."""
    response = client.get("/health")

    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "ok"
    assert payload["app_name"] == "Enterprise Knowledge & Research Copilot"
    assert payload["version"] == "0.1.0"
    assert payload["environment"] == "development"


def test_health_check_respects_settings_override(client: TestClient) -> None:
    """GET /health should reflect injected Settings values."""
    override_settings = Settings(
        app_name="Test Copilot",
        app_version="9.9.9",
        environment="staging",
    )
    app.dependency_overrides[get_settings] = lambda: override_settings
    try:
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json() == {
            "status": "ok",
            "app_name": "Test Copilot",
            "version": "9.9.9",
            "environment": "staging",
        }
    finally:
        app.dependency_overrides.clear()
