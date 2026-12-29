from fastapi.testclient import TestClient
from app.main import app, MAX_BYTES

client = TestClient(app)

def test_upload_txt():
    response = client.post(
        "/documents",
        files={"document": ("notes.txt", b"hello", "text/plain")},
    )
    assert response.status_code == 201
    assert response.json() == {"name": "notes.txt", "characters": 5, "chunks": 1}

def test_upload_pdf_is_invalid():
    response = client.post(
        "/documents",
        files={"document": ("notes.pdf", b"hello", "application/pdf")},
    )
    assert response.status_code == 400
    assert response.json() == {"detail": "Invalid File Uploaded."}

def test_upload_empty_file():
    response = client.post(
        "/documents",
        files={"document": ("notes.txt", b"", "text/plain")},
    )
    assert response.status_code == 400
    assert response.json() == {"detail": "File is empty"}

def test_upload_too_large():
    response = client.post(
        "/documents",
        files={"document": ("big.txt", b"a" * (MAX_BYTES + 1), "text/plain")},
    )
    assert response.status_code == 413    