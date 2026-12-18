from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)
HEADERS = {"X-Service-Token": "dev-service-token"}


def test_health():
    assert client.get("/healthz").json() == {"status": "ok"}


def test_chat_requires_token():
    r = client.post("/v1/chat/stream", json={"message": "hi"})
    assert r.status_code == 401


def test_chat_rejects_empty_message():
    r = client.post("/v1/chat/stream", json={"message": ""}, headers=HEADERS)
    assert r.status_code == 422


def test_chat_streams_tokens_then_done():
    r = client.post(
        "/v1/chat/stream",
        json={"message": "What is 6th grade math this week?", "grade": 6, "subject": "math"},
        headers=HEADERS,
    )
    assert r.status_code == 200
    body = r.text
    assert "event: token" in body
    assert "event: sources" in body
    assert body.rstrip().endswith("data: {}")
    assert body.index("event: sources") < body.index("event: done")
