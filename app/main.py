from fastapi import FastAPI, UploadFile, HTTPException, status
from pathlib import Path
from app.chunking import chunk_text

app = FastAPI(title="DocQA")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}

MAX_BYTES = 2 * 1024 * 1024  # 2 MB
@app.post("/documents", status_code=status.HTTP_201_CREATED)
async def upload_document(document: UploadFile):
    extension = Path(document.filename).suffix.lower() if document.filename else ""
    if extension != '.txt':
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid File Uploaded."
        )
    
    raw_bytes = await document.read(MAX_BYTES + 1)
    if len(raw_bytes) > MAX_BYTES:
        raise HTTPException(status.HTTP_413_CONTENT_TOO_LARGE, "File is too large")

    try:
        text = raw_bytes.decode("utf-8")
    except UnicodeDecodeError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="File must be UTF-8 encoded text"
        )
    
    if not text.strip():
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "File is empty")

    chunks = chunk_text(text)

    return {"name": document.filename, "characters": len(text), "chunks" : len(chunks)}