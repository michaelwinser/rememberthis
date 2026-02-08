from fastapi.testclient import TestClient

from rememberthis.api import app


class TestTellEndpoint:
    def test_records_message(self, mock_settings, monkeypatch) -> None:
        monkeypatch.setattr("rememberthis.api.settings", mock_settings)
        client = TestClient(app)
        resp = client.post("/api/v1/tell", json={"message": "I put the drill in the garage"})
        assert resp.status_code == 200
        data = resp.json()
        assert data["recorded"] is True
        assert data["message"] == "I put the drill in the garage"

    def test_missing_message(self) -> None:
        client = TestClient(app)
        resp = client.post("/api/v1/tell", json={})
        assert resp.status_code == 422


class TestAskEndpoint:
    def test_query_response(self, mock_ask, mock_settings, monkeypatch) -> None:
        monkeypatch.setattr("rememberthis.api.settings", mock_settings)
        client = TestClient(app)
        resp = client.post("/api/v1/ask", json={"message": "where is my drill?"})
        assert resp.status_code == 200
        data = resp.json()
        assert "garage" in data["response"].lower()

    def test_missing_message(self) -> None:
        client = TestClient(app)
        resp = client.post("/api/v1/ask", json={})
        assert resp.status_code == 422


class TestLogEndpoint:
    def test_empty_log(self, mock_settings, monkeypatch) -> None:
        monkeypatch.setattr("rememberthis.api.settings", mock_settings)
        client = TestClient(app)
        resp = client.get("/api/v1/log")
        assert resp.status_code == 200
        data = resp.json()
        assert data["entries"] == []
        assert data["count"] == 0

    def test_with_entries(self, mock_settings, tmp_log, monkeypatch) -> None:
        monkeypatch.setattr("rememberthis.api.settings", mock_settings)
        tmp_log.write_text("2025-01-01T00:00:00 drill in garage\n2025-01-02T00:00:00 passport in drawer\n")
        client = TestClient(app)
        resp = client.get("/api/v1/log")
        assert resp.status_code == 200
        data = resp.json()
        assert data["count"] == 2
        assert "drill" in data["entries"][0]
        assert "passport" in data["entries"][1]
