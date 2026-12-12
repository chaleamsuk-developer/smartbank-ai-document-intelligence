from pathlib import Path
from uuid import uuid4
import io
import fitz
from PIL import Image
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from app.core.config import settings
from app.repositories.vector_store import add_chunks

def _ocr(page) -> str:
    import pytesseract
    pix = page.get_pixmap(matrix=fitz.Matrix(2, 2), alpha=False)
    image = Image.open(io.BytesIO(pix.tobytes("png")))
    return pytesseract.image_to_string(image, lang=settings.ocr_language)

def read_pages(path: Path):
    if path.suffix.lower() == ".pdf":
        pdf = fitz.open(path)
        pages, used_ocr = [], False
        for number, page in enumerate(pdf, start=1):
            text = page.get_text("text").strip()
            if len(text) < 20 and settings.ocr_enabled:
                try:
                    scanned_text = _ocr(page).strip()
                    if scanned_text:
                        text, used_ocr = scanned_text, True
                except Exception:
                    pass
            if text:
                pages.append((number, text))
        pdf.close()
        if not pages:
            raise ValueError("No readable PDF text. For scanned PDFs, install Tesseract OCR and language data.")
        return pages, ("pdf_text_and_ocr" if used_ocr else "pdf_text")
    text = path.read_text(encoding="utf-8", errors="ignore").strip()
    if not text:
        raise ValueError("The file contains no readable text.")
    return [(1, text)], "plain_text"

def ingest(path: Path, original_filename: str):
    document_id = str(uuid4())
    pages, method = read_pages(path)
    docs = [
        Document(
            page_content=text,
            metadata={
                "document_id": document_id,
                "filename": original_filename,
                "page": page_no,
                "extraction_method": method,
            },
        )
        for page_no, text in pages
    ]
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=settings.chunk_size,
        chunk_overlap=settings.chunk_overlap,
    )
    chunks = splitter.split_documents(docs)
    if not chunks:
        raise ValueError("No searchable text chunks were created.")
    add_chunks(chunks)
    return {
        "document_id": document_id,
        "filename": original_filename,
        "pages": len(pages),
        "chunks_indexed": len(chunks),
        "extraction_method": method,
    }
