
from pathlib import Path
from uuid import uuid4
import io

import fitz
from PIL import Image, ImageOps
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.core.config import settings
from app.repositories.vector_store import add_chunks


def _run_ocr(image: Image.Image) -> str:
    """
    Extract text from an image using Tesseract OCR.
    Supports English and Thai according to settings.ocr_language.
    """
    import pytesseract

    # Normalize image mode for OCR.
    if image.mode not in ("RGB", "L"):
        image = image.convert("RGB")

    return pytesseract.image_to_string(
        image,
        lang=settings.ocr_language,
    )


def _ocr(page) -> str:
    """
    Render a PDF page to an image and extract text using Tesseract OCR.
    """
    pix = page.get_pixmap(
        matrix=fitz.Matrix(2, 2),
        alpha=False,
    )

    image = Image.open(
        io.BytesIO(pix.tobytes("png"))
    )

    return _run_ocr(image)


def _ocr_image_file(path: Path) -> str:
    """
    Open a JPG or PNG image using Pillow and extract text using Tesseract.
    PyMuPDF is not required for direct image uploads.
    """
    with Image.open(path) as source:
        # Apply image orientation from EXIF metadata if present.
        image = ImageOps.exif_transpose(source)

        # Load image data before closing the original file.
        image.load()

        return _run_ocr(image)


def read_pages(path: Path):
    """
    Read text from PDF, JPG, PNG, TXT, or Markdown files.

    PDF:
        1. Extract selectable text using PyMuPDF.
        2. Use Tesseract OCR if extracted text is too short.

    JPG / PNG:
        1. Open the image using Pillow.
        2. Extract text using Tesseract OCR.

    TXT / Markdown:
        Read text directly.
    """

    suffix = path.suffix.lower()

    # --------------------------------------------------
    # 1. PDF: Text extraction with OCR fallback
    # --------------------------------------------------
    if suffix == ".pdf":
        pages = []
        used_ocr = False

        # Open PDF and ensure it is closed after processing.
        with fitz.open(path) as pdf:

            for page_index in range(pdf.page_count):
                page = pdf.load_page(page_index)
                page_number = page_index + 1

                # Extract selectable PDF text.
                text_result = page.get_text("text")

                if isinstance(text_result, str):
                    text = text_result.strip()
                else:
                    text = ""

                # OCR fallback for scanned or nearly empty pages.
                if len(text) < 20 and settings.ocr_enabled:
                    try:
                        scanned_text = _ocr(page).strip()

                        if scanned_text:
                            text = scanned_text
                            used_ocr = True

                    except Exception:
                        # Preserve original behavior:
                        # continue processing other pages if OCR fails.
                        pass

                # Keep pages containing readable text.
                if text:
                    pages.append((page_number, text))

        if not pages:
            raise ValueError(
                "No readable PDF text. For scanned PDFs, "
                "install Tesseract OCR and language data."
            )

        extraction_method = (
            "pdf_text_and_ocr" if used_ocr else "pdf_text"
        )

        return pages, extraction_method

    # --------------------------------------------------
    # 2. JPG / PNG: Direct image OCR
    # --------------------------------------------------
    if suffix in {".jpg", ".jpeg", ".png"}:

        if not settings.ocr_enabled:
            raise ValueError(
                "OCR is disabled. Enable OCR_ENABLED to process "
                "JPG and PNG images."
            )

        try:
            text = _ocr_image_file(path).strip()

        except Exception as exc:
            raise RuntimeError(
                "Failed to extract text from image. "
                "Please check Tesseract installation, "
                "language data, and image format."
            ) from exc

        if not text:
            raise ValueError(
                "No readable text found in the image."
            )

        # An image is treated as one page.
        return [(1, text)], "image_ocr"

    # --------------------------------------------------
    # 3. TXT / Markdown: Plain text extraction
    # --------------------------------------------------
    if suffix in {".txt", ".md", ".markdown"}:

        text = path.read_text(
            encoding="utf-8",
            errors="ignore",
        ).strip()

        if not text:
            raise ValueError(
                "The file contains no readable text."
            )

        return [(1, text)], "plain_text"

    # --------------------------------------------------
    # 4. Unsupported file formats
    # --------------------------------------------------
    raise ValueError(
        f"Unsupported file format: {suffix}"
    )


def ingest(path: Path, original_filename: str):
    """
    Process an uploaded document:

        1. Extract text from PDF, image, or text file.
        2. Convert extracted pages into LangChain Documents.
        3. Split documents into chunks.
        4. Generate embeddings and store chunks in ChromaDB.
    """

    document_id = str(uuid4())

    # Extract document text.
    pages, method = read_pages(path)

    # Convert extracted pages into LangChain Documents.
    docs = [
        Document(
            page_content=text,
            metadata={
                "document_id": document_id,
                "filename": original_filename,
                "page": page_number,
                "extraction_method": method,
            },
        )
        for page_number, text in pages
    ]

    # Split documents into overlapping chunks.
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=settings.chunk_size,
        chunk_overlap=settings.chunk_overlap,
    )

    chunks = splitter.split_documents(docs)

    if not chunks:
        raise ValueError(
            "No searchable text chunks were created."
        )

    # Generate embeddings and store chunks in ChromaDB.
    add_chunks(chunks)

    return {
        "document_id": document_id,
        "filename": original_filename,
        "pages": len(pages),
        "chunks_indexed": len(chunks),
        "extraction_method": method,
    }
