from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_root():
    res = client.get("/")
    assert res.status_code == 200
    assert "AI Question Paper Generator" in res.json()["message"]

def test_generate_paper():
    res = client.get("/generate/paper?subject=Math&difficulty=easy&num_questions=5")
    assert res.status_code == 200
