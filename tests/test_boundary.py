from fastapi import FastAPI
from fastapi.testclient import TestClient

from cos.boundary import Boundary


def test_boundary(monkeypatch):
    app = FastAPI()

    @app.post("/run")
    def run():
        return {"ok": True}

    app.add_middleware(Boundary, limit=16)
    monkeypatch.setenv("PORTFOLIO_SERVICE_TOKEN", "secret")
    with TestClient(app) as c:
        assert c.post("/run").status_code == 401
        h = {"Authorization": "Bearer secret", "X-Request-ID": "test-123"}
        assert c.post("/run", headers=h, content=b"x" * 17).status_code == 413
        result = c.post("/run", headers=h, content=b"{}")
        assert (
            result.status_code == 200 and result.headers["x-request-id"] == "test-123"
        )
        assert result.headers["cache-control"] == "no-store"
