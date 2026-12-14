
from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter, UploadFile, File, HTTPException
from pydantic import BaseModel, Field

from app.core.config import settings
from app.services.document_service import ingest
from app.services.extraction_service import extract_fields
from app.repositories.vector_store import list_documents, delete_document


router = APIRouter(prefix="/documents", tags=["Documents"])

# Supported upload formats
ALLOWED = {
    ".pdf",
    ".txt",
    ".md",
    ".jpg",
    ".jpeg",
    ".png",
}


class ExtractRequest(BaseModel):
    text: str = Field(min_length=1, max_length=12000)


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    filename = Path(file.filename or "upload").name
    suffix = Path(filename).suffix.lower()

    # Validate file format.
    if suffix not in ALLOWED:
        raise HTTPException(
            status_code=400,
            detail="Supported formats: PDF, TXT, MD, JPG, JPEG, PNG."
        )

    # Read uploaded file.
    content = await file.read()

    # Validate file size.
    if len(content) > settings.max_upload_mb * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail=f"File exceeds {settings.max_upload_mb} MB."
        )

    # Save uploaded file.
    destination = Path("data/uploads") / f"{uuid4()}{suffix}"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(content)

    try:
        # Extract text, create chunks, and store in ChromaDB.
        return ingest(destination, filename)

    except ValueError as exc:
        destination.unlink(missing_ok=True)
        raise HTTPException(status_code=422, detail=str(exc))

    except Exception as exc:
        destination.unlink(missing_ok=True)
        raise HTTPException(status_code=503, detail=str(exc))


@router.get("")
def get_documents():
    try:
        return {"items": list_documents()}
    except Exception as exc:
        raise HTTPException(status_code=503, detail=str(exc))


@router.delete("/{document_id}")
def remove_document(document_id: str):
    try:
        delete_document(document_id)
        return {
            "message": "Delete request completed",
            "document_id": document_id
        }
    except Exception as exc:
        raise HTTPException(status_code=503, detail=str(exc))


@router.post("/extract")
def extract_document_fields(request: ExtractRequest):
    try:
        return extract_fields(request.text)
    except Exception as exc:
        raise HTTPException(status_code=503, detail=str(exc))
