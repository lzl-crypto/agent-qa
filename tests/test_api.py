from fastapi.testclient import TestClient

from qa_assistant.app import app


def test_health() -> None:
    client = TestClient(app)
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json()["status"] == "ok"


def test_web_index() -> None:
    client = TestClient(app)
    resp = client.get("/")
    assert resp.status_code == 200
    assert "Intelligent Q&A Command Deck" in resp.text


def test_chat() -> None:
    client = TestClient(app)
    payload = {"session_id": "sess-1", "query": "智能问答助手由什么组成？", "top_k": 2}
    resp = client.post("/v1/chat", json=payload)
    data = resp.json()
    assert resp.status_code == 200
    assert data["session_id"] == "sess-1"
    assert "answer" in data
    assert "sources" in data
