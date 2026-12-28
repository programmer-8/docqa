from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_upload_txt():
    response = client.post(
        "/documents",
        files={"document": ("notes.txt", b"hello", "text/plain")},
    )
    assert response.status_code == 201
    assert response.json() == {"name": "notes.txt", "characters": 5}