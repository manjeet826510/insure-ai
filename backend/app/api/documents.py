import os
from pathlib import Path

from fastapi import APIRouter, File, HTTPException, UploadFile
from app.services.indexing_service import index_documents
import logging

router = APIRouter()
logger = logging.getLogger(__name__)

DATA_DIR = Path(os.getenv("DATA_DIR", "data"))
UPLOAD_DIR = DATA_DIR / "uploads"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

MAX_FILE_SIZE = 20 * 1024 * 1024  # 20 MB
MAX_FILES_PER_REQUEST = 10
READ_CHUNK_SIZE = 1024 * 1024  # 1 MB



@router.post("/upload")
async def upload_documents(files: list[UploadFile] = File(...)):
    if len(files) > MAX_FILES_PER_REQUEST:
        raise HTTPException(
            status_code=400,
            detail="You can upload a maximum of 10 PDFs at once."
        )

    if not files:
        raise HTTPException(
            status_code=400,
            detail="Please select at least one PDF."
        )

    uploaded_files = []

    for file in files:
        original_filename = file.filename or ""

        if not original_filename.lower().endswith(".pdf"):
            raise HTTPException(
                status_code=400,
                detail="Only PDF files are allowed."
            )

        safe_filename = Path(
            original_filename.replace("\\", "/")
        ).name

        if not safe_filename:
            raise HTTPException(
                status_code=400,
                detail="Invalid filename."
            )

        file_path = UPLOAD_DIR / safe_filename

        if file_path.exists():
            raise HTTPException(
                status_code=409,
                detail="A document with this filename already exists."
            )

        content = bytearray()

        while True:
            chunk = await file.read(READ_CHUNK_SIZE)

            if not chunk:
                break

            content.extend(chunk)

            if len(content) > MAX_FILE_SIZE:
                raise HTTPException(
                    status_code=400,
                    detail="PDF exceeds the 20 MB limit."
                )

        if not content.startswith(b"%PDF-"):
            raise HTTPException(
                status_code=400,
                detail="Invalid PDF file."
            )

        file_path.write_bytes(content)

        uploaded_files.append({
            "filename": safe_filename,
            "size_bytes": len(content),
            "status": "uploaded"
        })

        await file.close()

    return {
        "message": "Documents uploaded successfully",
        "total_files": len(uploaded_files),
        "files": uploaded_files
    }



@router.post("/index")
def index_uploaded_documents():
    try:
        return index_documents()

    except Exception:
        logger.exception("Document indexing failed")

        raise HTTPException(
            status_code=500,
            detail="Document indexing failed. Please try again later."
        )