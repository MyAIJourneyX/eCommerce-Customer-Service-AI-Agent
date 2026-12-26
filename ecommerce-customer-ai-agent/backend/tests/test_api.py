from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    assert client.get("/health").json()["status"] == "ok"

def test_chat_returns_reply():
    response = client.post("/chat", json={"message": "What is your returns policy?"})
    assert response.status_code == 200
    assert "30 days" in response.json()["reply"]
