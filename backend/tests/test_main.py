from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_health_ok():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_health_error(monkeypatch):
    class MotorRoto:
        def connect(self):
            raise OSError("Connection refused")

    monkeypatch.setattr("main.engine", MotorRoto())
    response = client.get("/health")
    assert response.status_code == 503
    assert response.json() == {"detail": "Connect call failed"}
