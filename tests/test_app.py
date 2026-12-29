from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_home_page_loads():
    res = client.get("/")
    assert res.status_code == 200
    assert "Gaming Cafe" in res.text


def test_health_reports_app_and_database():
    res = client.get("/api/health")
    assert res.status_code in (200, 503)
    body = res.json()
    assert body["app"] == "ok"
    assert body["database"] in ("ok", "unreachable")
