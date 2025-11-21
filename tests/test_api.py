from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["ok"] is True

def test_sentiment_ok():
    r = client.post("/v1/sentiment", json={"text": "I love this!"})
    assert r.status_code == 200
    data = r.json()
    assert "label" in data
    assert "score" in data
    assert "latency_ms" in data

def test_sentiment_empty():
    r = client.post("/v1/sentiment", json={"text": ""})
    assert r.status_code == 422

